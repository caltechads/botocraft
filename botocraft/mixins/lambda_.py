# mypy: disable-error-code="attr-defined"
"""Handwritten helpers for the generated AWS Lambda service."""

from __future__ import annotations

from functools import wraps
from typing import Annotated, Any, Callable

from pydantic import BeforeValidator

from botocraft.services.abstract import PrimaryBoto3ModelQuerySet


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
