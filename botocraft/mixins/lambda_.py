# mypy: disable-error-code="attr-defined"
"""Handwritten helpers for the generated AWS Lambda service."""

from __future__ import annotations

from functools import wraps
from typing import TYPE_CHECKING, Annotated, Any, Callable

from pydantic import BeforeValidator, model_validator

from botocraft.services.abstract import PrimaryBoto3ModelQuerySet

if TYPE_CHECKING:
    from botocraft.services.lambda_ import LambdaFunction


def _layer_arn(value: Any) -> Any:
    """
    Reduce a ``Layer`` response dict to its ARN string.

    ``GetFunctionConfiguration`` returns layers as ``{"Arn": ..., "CodeSize": ...}``
    but ``CreateFunction``/``UpdateFunctionConfiguration`` accept only ARN strings.

    Args:
        value: Either a layer ARN string or a ``Layer`` response mapping.

    Returns:
        The layer ARN string, or ``value`` unchanged when it is not a mapping.

    """
    return value["Arn"] if isinstance(value, dict) else value


#: A Lambda layer ARN that also accepts a ``Layer`` response mapping on load.
LayerArn = Annotated[str, BeforeValidator(_layer_arn)]


class LambdaTagHelper:
    """
    Translate between Lambda's ``dict[str, str]`` tags and botocraft ``Tag`` lists.

    Args:
        manager: The generated manager whose boto3 client is used for tag calls.

    """

    def __init__(self, manager: Any) -> None:
        """
        Store the manager used for tag API calls.

        Args:
            manager: The generated manager whose ``client`` is used.

        """
        #: The manager whose ``client`` is used for ``list_tags``/``tag_resource``.
        self.manager = manager

    def hydrate(self, model: Any) -> Any:
        """
        Populate ``model.Tags`` from ``ListTags``.

        Side Effects:
            Sets ``Tags`` on ``model`` and calls ``list_tags``.

        Args:
            model: A function or event source mapping model, or ``None``.

        Returns:
            The same model, with ``Tags`` set when it has an ARN.

        """
        from botocraft.services.common import Tag

        if model is None:
            return None
        arn = model.arn
        if arn:
            tags = self.manager.client.list_tags(Resource=arn).get("Tags", {})
            model.Tags = [Tag(Key=k, Value=v) for k, v in tags.items()]
        return model

    def apply(self, model: Any) -> None:
        """
        Push ``model.Tags`` to AWS with ``TagResource``.

        Side Effects:
            Calls ``tag_resource`` when the model has tags.

        Args:
            model: A created function or event source mapping model.

        """
        arn = model.arn
        if arn and model.Tags:
            self.manager.client.tag_resource(
                Resource=arn,
                Tags={tag.Key: tag.Value for tag in model.Tags},
            )


def _hydrate_one(func: Callable[..., Any]) -> Callable[..., Any]:
    """
    Wrap a manager method returning one model so its ``Tags`` are hydrated.

    Args:
        func: Generated manager method returning one model or ``None``.

    Returns:
        The wrapped method.

    """

    @wraps(func)
    def wrapper(self, *args: Any, **kwargs: Any) -> Any:
        return LambdaTagHelper(self).hydrate(func(self, *args, **kwargs))

    return wrapper


def _hydrate_many(func: Callable[..., Any]) -> Callable[..., PrimaryBoto3ModelQuerySet]:
    """
    Wrap a manager method returning many models so each has ``Tags`` hydrated.

    Args:
        func: Generated manager method returning an iterable of models.

    Returns:
        The wrapped method, returning a :py:class:`PrimaryBoto3ModelQuerySet`.

    """

    @wraps(func)
    def wrapper(self, *args: Any, **kwargs: Any) -> PrimaryBoto3ModelQuerySet:
        helper = LambdaTagHelper(self)
        return PrimaryBoto3ModelQuerySet(
            [helper.hydrate(m) for m in func(self, *args, **kwargs)]
        )

    return wrapper


def _create_with_tags(func: Callable[..., Any]) -> Callable[..., Any]:
    """
    Wrap a manager ``create`` so the model's ``Tags`` are applied afterwards.

    Args:
        func: Generated ``create`` method.

    Returns:
        The wrapped method.

    """

    @wraps(func)
    def wrapper(self, model: Any, *args: Any, **kwargs: Any) -> Any:
        created = func(self, model, *args, **kwargs)
        # Lambda accepts tags on create, but the generated call omits the
        # list-of-Tag field, so apply them with a follow-up TagResource call.
        created.Tags = model.Tags
        LambdaTagHelper(self).apply(created)
        return created

    return wrapper


#: Decorator: hydrate ``Tags`` on a single :py:class:`LambdaFunction`.
function_include_tags = _hydrate_one
#: Decorator: hydrate ``Tags`` on each listed :py:class:`LambdaFunction`.
functions_include_tags = _hydrate_many
#: Decorator: apply ``Tags`` after creating a :py:class:`LambdaFunction`.
function_create_with_tags = _create_with_tags
#: Decorator: hydrate ``Tags`` on a :py:class:`LambdaEventSourceMapping`.
event_source_mapping_include_tags = _hydrate_one
#: Decorator: hydrate ``Tags`` on each listed event source mapping.
event_source_mappings_include_tags = _hydrate_many
#: Decorator: apply ``Tags`` after creating an event source mapping.
event_source_mapping_create_with_tags = _create_with_tags


#: ``Version`` values that name the mutable function, not a published version.
UNPUBLISHED_VERSIONS = (None, "$LATEST")


class LambdaFunctionModelMixin:
    """
    Model behavior for :py:class:`botocraft.services.lambda_.LambdaFunction`.

    It fills the writable ``ImageConfig`` field from the read-only
    ``ImageConfigResponse`` and refuses ``save``/``delete`` on a published
    version, which Lambda treats as immutable.
    """

    #: The published version number, or ``$LATEST`` for the mutable function.
    Version: str | None

    @model_validator(mode="before")
    @classmethod
    def _fill_image_config(cls, data: Any) -> Any:
        """
        Copy ``ImageConfigResponse.ImageConfig`` into ``ImageConfig`` on load.

        ``GetFunctionConfiguration`` reports image settings only in the
        read-only ``ImageConfigResponse``; the write operations take
        ``ImageConfig``. An explicit ``ImageConfig`` key, even ``None``, is
        left alone so assignments are never overwritten. An
        ``ImageConfigResponse`` that carries only an ``Error`` fills nothing.

        Args:
            data: The raw input for the model, a mapping on load.

        Returns:
            ``data`` with ``ImageConfig`` added when it was absent and the
            response held image settings.

        """
        if not isinstance(data, dict) or "ImageConfig" in data:
            return data
        response = data.get("ImageConfigResponse")
        if response is None:
            return data
        if isinstance(response, dict):
            image_config = response.get("ImageConfig")
        else:
            image_config = getattr(response, "ImageConfig", None)
        if image_config is None:
            return data
        return {**data, "ImageConfig": image_config}

    def _refuse_published_version(self, action: str) -> None:
        """
        Raise when this model represents a published version.

        Args:
            action: The verb used in the error message.

        Raises:
            ValueError: ``Version`` is a published version number.

        """
        if self.Version not in UNPUBLISHED_VERSIONS:
            msg = (
                f"Cannot {action} a published version ({self.Version}) of a "
                "function; versions are immutable. Use the function manager "
                "with a Qualifier to delete one."
            )
            raise ValueError(msg)

    def save(self, **kwargs: Any) -> Any:
        """
        Save the function, refusing a published version.

        Keyword Args:
            kwargs: Arguments forwarded to the manager ``create`` or ``update``.

        Raises:
            ValueError: ``Version`` is a published version number.

        Returns:
            The manager ``create`` or ``update`` result.

        """
        self._refuse_published_version("save")
        return super().save(**kwargs)  # type: ignore[misc]

    def delete(self) -> Any:
        """
        Delete the function, refusing a published version.

        Raises:
            ValueError: ``Version`` is a published version number.

        Returns:
            The manager ``delete`` result.

        """
        self._refuse_published_version("delete")
        return super().delete()  # type: ignore[misc]


class LambdaAliasFunctionName:
    """
    Keep ``FunctionName`` on :py:class:`~botocraft.services.lambda_.LambdaAlias`.

    Every alias operation needs a ``FunctionName``, but the
    ``AliasConfiguration`` response does not contain one. This helper checks
    the model before a write and copies the name onto each result.
    """

    @staticmethod
    def require(model: Any) -> str:
        """
        Return the model's ``FunctionName``, refusing a model without one.

        Args:
            model: The alias about to be created or updated.

        Raises:
            ValueError: ``model.FunctionName`` is not set.

        Returns:
            The function name.

        """
        if not model.FunctionName:
            msg = "LambdaAlias.FunctionName must be set before calling AWS"
            raise ValueError(msg)
        return model.FunctionName

    @staticmethod
    def stamp(alias: Any, function_name: str) -> Any:
        """
        Set ``FunctionName`` on an alias returned by AWS.

        Side Effects:
            Sets ``FunctionName`` on ``alias``.

        Args:
            alias: The alias model, or ``None``.
            function_name: The function the alias belongs to.

        Returns:
            The same alias (``None`` stays ``None``).

        """
        if alias is not None:
            alias.FunctionName = function_name
        return alias


def _alias_set_function_name(func: Callable[..., Any]) -> Callable[..., Any]:
    """
    Wrap a manager method taking ``FunctionName`` and returning one alias.

    Args:
        func: Generated ``get`` method, called as ``(self, FunctionName, Name)``.

    Returns:
        The wrapped method, whose result has ``FunctionName`` set.

    """

    @wraps(func)
    def wrapper(self, FunctionName: str, *args: Any, **kwargs: Any) -> Any:  # noqa: N803
        return LambdaAliasFunctionName.stamp(
            func(self, FunctionName, *args, **kwargs), FunctionName
        )

    return wrapper


def _alias_set_function_names(
    func: Callable[..., Any],
) -> Callable[..., PrimaryBoto3ModelQuerySet]:
    """
    Wrap a manager method taking ``FunctionName`` and returning many aliases.

    Args:
        func: Generated ``list`` method, called as ``(self, FunctionName)``.

    Returns:
        The wrapped method, returning a queryset whose items have
        ``FunctionName`` set.

    """

    @wraps(func)
    def wrapper(
        self,
        FunctionName: str,  # noqa: N803
        *args: Any,
        **kwargs: Any,
    ) -> PrimaryBoto3ModelQuerySet:
        return PrimaryBoto3ModelQuerySet(
            [
                LambdaAliasFunctionName.stamp(alias, FunctionName)
                for alias in func(self, FunctionName, *args, **kwargs)
            ]
        )

    return wrapper


def _alias_require_function_name(func: Callable[..., Any]) -> Callable[..., Any]:
    """
    Wrap a manager ``create`` or ``update`` that reads ``FunctionName`` from the model.

    Args:
        func: Generated ``create`` or ``update`` method.

    Returns:
        The wrapped method. It raises :py:class:`ValueError` before calling
        boto3 when the model has no ``FunctionName``, and sets it on the result.

    """

    @wraps(func)
    def wrapper(self, model: Any, *args: Any, **kwargs: Any) -> Any:
        function_name = LambdaAliasFunctionName.require(model)
        return LambdaAliasFunctionName.stamp(
            func(self, model, *args, **kwargs), function_name
        )

    return wrapper


#: Decorator: set ``FunctionName`` on the alias returned by ``get``.
alias_set_function_name = _alias_set_function_name
#: Decorator: set ``FunctionName`` on each alias returned by ``list``.
alias_set_function_names = _alias_set_function_names
#: Decorator: require ``FunctionName`` on the model, then set it on the result.
alias_require_function_name = _alias_require_function_name


class LambdaAliasModelMixin:
    """
    Model behavior for :py:class:`botocraft.services.lambda_.LambdaAlias`.

    ``delete`` refuses an alias without a ``FunctionName``, because the
    generated ``pk`` would otherwise send ``None`` to ``delete_alias``.
    """

    #: The function the alias belongs to; not part of the AWS response.
    FunctionName: str | None

    def delete(self) -> Any:
        """
        Delete the alias, refusing one without a ``FunctionName``.

        Raises:
            ValueError: ``FunctionName`` is not set.

        Returns:
            The manager ``delete`` result.

        """
        LambdaAliasFunctionName.require(self)
        return super().delete()  # type: ignore[misc]


class LambdaFunctionManagerMixin:
    """
    A mixin class that extends
    :py:class:`~botocraft.services.lambda_.LambdaFunctionManager` to add
    :py:meth:`versions`.

    The generator only returns a
    :py:class:`~botocraft.services.abstract.PrimaryBoto3ModelQuerySet` from
    ``list`` and ``get_many``, so this method is written by hand to give
    function versions the same return type as ``list``.
    """

    def versions(
        self,
        FunctionName: str,  # noqa: N803
    ) -> PrimaryBoto3ModelQuerySet[LambdaFunction]:
        """
        List ``$LATEST`` and every published version of a function.

        Each item is a :py:class:`~botocraft.services.lambda_.LambdaFunction`
        whose ``Version`` is ``$LATEST`` or a version number. Tags are not
        fetched, so ``Tags`` keeps its default. An empty page does not end the
        listing; the paginator decides when there are no more pages.

        Args:
            FunctionName: The name, ARN or partial ARN of the function.

        Returns:
            A queryset of function versions, empty if there are none.

        """
        from botocraft.services.lambda_ import LambdaFunction

        paginator = self.client.get_paginator("list_versions_by_function")
        results: list[LambdaFunction] = []
        for page in paginator.paginate(FunctionName=self.serialize(FunctionName)):
            results.extend(LambdaFunction(**item) for item in page.get("Versions", []))
        self.sessionize(results)
        return PrimaryBoto3ModelQuerySet(results)
