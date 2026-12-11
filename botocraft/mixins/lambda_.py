# mypy: disable-error-code="attr-defined"
"""Handwritten helpers for the generated AWS Lambda service."""

from __future__ import annotations

import json
from functools import wraps
from typing import TYPE_CHECKING, Annotated, Any, Callable, Literal

from botocore.exceptions import WaiterError
from pydantic import BeforeValidator, model_validator

from botocraft.services.abstract import PrimaryBoto3ModelQuerySet

if TYPE_CHECKING:
    from botocraft.services.lambda_ import LambdaFunction, LambdaInvocationResponse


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

    #: Colon-separated parts in an unqualified function ARN
    #: (``arn:aws:lambda:<region>:<account>:function:<name>``).
    FUNCTION_ARN_PARTS = 7

    @classmethod
    def _taggable_arn(cls, arn: str) -> str:
        """
        Drop the version or alias qualifier from a function ARN.

        ``ListTags`` rejects qualified ARNs because tags belong to the function,
        not to its versions or aliases.

        Args:
            arn: A function or event source mapping ARN.

        Returns:
            The ARN without a trailing qualifier; other ARNs are unchanged.

        """
        parts = arn.split(":")
        if len(parts) > cls.FUNCTION_ARN_PARTS and parts[5] == "function":
            return ":".join(parts[: cls.FUNCTION_ARN_PARTS])
        return arn

    def hydrate(self, model: Any) -> Any:
        """
        Populate ``model.Tags`` from ``ListTags``.

        A published version or alias carries its function's tags, so the tags
        are listed on the function ARN without the qualifier.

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
            tags = self.manager.client.list_tags(Resource=self._taggable_arn(arn)).get(
                "Tags", {}
            )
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


#: Where each Lambda waiter's failure reason lives in ``last_response``.
#: Each value is ``(path to the parent mapping, reason key, reason code key)``.
WAITER_REASON_PATHS: dict[str, tuple[tuple[str, ...], str, str]] = {
    "function_updated_v2": (
        ("Configuration",),
        "LastUpdateStatusReason",
        "LastUpdateStatusReasonCode",
    ),
    "function_active_v2": (("Configuration",), "StateReason", "StateReasonCode"),
    "published_version_active": ((), "StateReason", "StateReasonCode"),
}


class LambdaFunctionWaiterError(WaiterError):
    """
    A Lambda waiter stopped before the function reached the wanted state.

    It is a :py:class:`botocore.exceptions.WaiterError`, so code that catches
    that class keeps working. ``status_reason`` and ``status_reason_code`` come
    from the last response's reason path, and are ``None`` when that path is
    absent. A timeout while the function is still ``Pending`` can carry a
    reason; a ``ResourceNotFoundException`` has none.

    Args:
        name: The waiter name.
        reason: Why botocore stopped the waiter.
        last_response: The last response the waiter saw.

    Keyword Args:
        status_reason: Lambda's reason for the failure, if reported.
        status_reason_code: Lambda's reason code for the failure, if reported.

    """

    def __init__(
        self,
        name: str,
        reason: str,
        last_response: Any,
        status_reason: str | None = None,
        status_reason_code: str | None = None,
    ) -> None:
        """
        Build the error and add the Lambda failure details to its message.

        Args:
            name: The waiter name.
            reason: Why botocore stopped the waiter.
            last_response: The last response the waiter saw.
            status_reason: Lambda's reason for the failure, if reported.
            status_reason_code: Lambda's reason code for the failure, if reported.

        """
        details = [d for d in (status_reason_code, status_reason) if d]
        if details:
            reason = f"{reason} ({': '.join(details)})"
        super().__init__(name, reason, last_response)
        #: Lambda's ``...StatusReason``/``StateReason``, or ``None``.
        self.status_reason = status_reason
        #: Lambda's ``...ReasonCode``, or ``None``.
        self.status_reason_code = status_reason_code


class LambdaFunctionWaiter:
    """
    Run a botocore waiter for a Lambda function and report failures clearly.

    Args:
        manager: The generated manager whose ``get_waiter`` supplies waiters.

    """

    def __init__(self, manager: Any) -> None:
        """
        Store the manager that supplies waiters.

        Args:
            manager: The generated manager with a ``get_waiter`` method.

        """
        #: The manager whose ``get_waiter`` builds the botocore waiter.
        self.manager = manager

    def wait(
        self,
        waiter_name: str,
        *,
        max_attempts: int | None = None,
        delay: int | None = None,
        **wait_kwargs: Any,
    ) -> None:
        """
        Wait until the named waiter succeeds.

        Side Effects:
            Polls AWS until the waiter reaches a terminal state.

        Args:
            waiter_name: A botocore Lambda waiter name.

        Keyword Args:
            max_attempts: Polls before giving up; botocore's default if ``None``.
            delay: Seconds between polls; botocore's default if ``None``.
            wait_kwargs: Arguments for the waiter's operation.

        Raises:
            LambdaFunctionWaiterError: The waiter failed, timed out, or the
                function was not found.

        """
        config = {
            key: value
            for key, value in (("MaxAttempts", max_attempts), ("Delay", delay))
            if value is not None
        }
        if config:
            wait_kwargs["WaiterConfig"] = config
        waiter = self.manager.get_waiter(waiter_name)
        try:
            waiter.wait(**wait_kwargs)
        except WaiterError as exc:
            last_response = exc.last_response
            reason, code = self._status(waiter_name, last_response)
            raise LambdaFunctionWaiterError(
                exc.kwargs["name"],
                exc.kwargs["reason"],
                last_response,
                status_reason=reason,
                status_reason_code=code,
            ) from exc

    @staticmethod
    def _status(waiter_name: str, last_response: Any) -> tuple[str | None, str | None]:
        """
        Read Lambda's failure reason and code from a waiter's last response.

        Args:
            waiter_name: The waiter that stopped.
            last_response: The last response the waiter saw.

        Returns:
            The ``(reason, reason code)`` pair, each ``None`` when absent.

        """
        parents, reason_key, code_key = WAITER_REASON_PATHS.get(
            waiter_name, ((), "", "")
        )
        node = last_response
        for key in parents:
            node = node.get(key) if isinstance(node, dict) else None
        if not isinstance(node, dict):
            return None, None
        return node.get(reason_key), node.get(code_key)


class LambdaFunctionModelMixin:
    """
    Model behavior for :py:class:`botocraft.services.lambda_.LambdaFunction`.

    It fills the writable ``ImageConfig`` field from the read-only
    ``ImageConfigResponse`` and refuses ``save``/``delete`` on a published
    version, which Lambda treats as immutable. It also offers waiters for
    function updates and activation.

    ``update`` sends only members that are not ``None``, so assigning
    ``ImageConfig = None`` sends nothing and cannot clear the image config.
    Assign ``LambdaImageConfig(Command=[])`` to send an empty list instead.
    """

    #: The published version number, or ``$LATEST`` for the mutable function.
    Version: str | None
    #: The function name; also the waiters' ``FunctionName``.
    FunctionName: str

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
        Empty ``EntryPoint``, ``Command`` and ``WorkingDirectory`` members are
        dropped, because AWS rejects empty values for them on update.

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
        if not isinstance(image_config, dict):
            image_config = image_config.model_dump(exclude_none=True)
        # Lambda rejects empty members on write, and some responses (moto)
        # report ``[]`` for settings that were never set, so drop them.
        image_config = {key: value for key, value in image_config.items() if value}
        if not image_config:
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

        Side Effects:
            Creates or updates the function in AWS.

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

        Side Effects:
            Deletes the function in AWS.

        Raises:
            ValueError: ``Version`` is a published version number.

        Returns:
            The manager ``delete`` result.

        """
        self._refuse_published_version("delete")
        return super().delete()  # type: ignore[misc]

    def invoke(
        self,
        Payload: bytes | str | Any = None,  # noqa: N803
        *,
        Qualifier: str | None = None,  # noqa: N803
        InvocationType: Literal[  # noqa: N803
            "RequestResponse", "Event", "DryRun"
        ] = "RequestResponse",
        LogType: Literal["None", "Tail"] = "None",  # noqa: N803
        ClientContext: str | None = None,  # noqa: N803
    ) -> LambdaInvocationResponse:
        """
        Invoke this function; see the manager's ``invoke`` for the contract.

        This runs the function's code and may have side effects. The caller
        reads and closes ``Payload`` on the response.

        Side Effects:
            Executes the function in AWS.

        Args:
            Payload: The event; ``bytes`` and ``str`` pass through, anything
                else is JSON-serialized, ``None`` sends none.

        Keyword Args:
            Qualifier: The version or alias; defaults to ``self.Version`` when
                that is a published version number, else ``$LATEST``.
            InvocationType: ``RequestResponse``, ``Event`` or ``DryRun``.
            LogType: ``Tail`` returns the log tail in ``LogResult``.
            ClientContext: Base64-encoded client context.

        Returns:
            The invocation response; ``Payload`` is an unread stream.

        """
        if Qualifier is None and str(self.Version).isdigit():
            Qualifier = self.Version  # noqa: N806
        return self.objects.using(self.session).invoke(  # type: ignore[attr-defined]
            self.FunctionName,
            Qualifier=Qualifier,
            Payload=Payload,
            InvocationType=InvocationType,
            LogType=LogType,
            ClientContext=ClientContext,
        )

    def wait_until_updated(
        self,
        *,
        max_attempts: int | None = None,
        delay: int | None = None,
    ) -> None:
        """
        Wait until the last update of ``$LATEST`` is ``Successful``.

        Only ``FunctionName`` is sent, so this checks ``$LATEST`` even when
        this model is a published version.

        Keyword Args:
            max_attempts: Polls before giving up; botocore's default if ``None``.
            delay: Seconds between polls; botocore's default if ``None``.

        Raises:
            LambdaFunctionWaiterError: The update failed, timed out, or the
                function was not found.

        """
        self._waiter().wait(
            "function_updated_v2",
            max_attempts=max_attempts,
            delay=delay,
            FunctionName=self.FunctionName,
        )

    def wait_until_active(
        self,
        *,
        max_attempts: int | None = None,
        delay: int | None = None,
    ) -> None:
        """
        Wait until ``$LATEST`` is ``Active``.

        Only ``FunctionName`` is sent, so this checks ``$LATEST`` even when
        this model is a published version.

        Keyword Args:
            max_attempts: Polls before giving up; botocore's default if ``None``.
            delay: Seconds between polls; botocore's default if ``None``.

        Raises:
            LambdaFunctionWaiterError: The function failed, timed out, or was
                not found.

        """
        self._waiter().wait(
            "function_active_v2",
            max_attempts=max_attempts,
            delay=delay,
            FunctionName=self.FunctionName,
        )

    def wait_until_version_active(
        self,
        Qualifier: str | None = None,  # noqa: N803
        *,
        max_attempts: int | None = None,
        delay: int | None = None,
    ) -> None:
        """
        Wait until a published version is ``Active``.

        Args:
            Qualifier: The version to check; ``self.Version`` if ``None``.

        Keyword Args:
            max_attempts: Polls before giving up; botocore's default if ``None``.
            delay: Seconds between polls; botocore's default if ``None``.

        Raises:
            ValueError: No version is given and ``Version`` is not set.
            LambdaFunctionWaiterError: The version failed, timed out, or was
                not found.

        """
        qualifier = Qualifier if Qualifier is not None else self.Version
        if qualifier is None:
            msg = (
                "wait_until_version_active needs a Qualifier or a model with "
                "Version set"
            )
            raise ValueError(msg)
        self._waiter().wait(
            "published_version_active",
            max_attempts=max_attempts,
            delay=delay,
            FunctionName=self.FunctionName,
            Qualifier=qualifier,
        )

    def _waiter(self) -> LambdaFunctionWaiter:
        """
        Build a waiter delegate bound to this model's manager.

        Returns:
            A :py:class:`LambdaFunctionWaiter`.

        """
        return LambdaFunctionWaiter(self.objects.using(self.session))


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

    ``save`` creates an alias that has no ``AliasArn`` yet and updates one that
    does, because the generated ``pk`` is never empty. ``delete`` refuses an
    alias without a ``FunctionName`` or ``Name``, because the generated ``pk``
    would otherwise send ``None`` to ``delete_alias``.
    """

    #: The function the alias belongs to; not part of the AWS response.
    FunctionName: str | None
    #: The alias name.
    Name: str | None
    #: The alias ARN; ``None`` until AWS has created the alias.
    AliasArn: str | None

    def save(self, **kwargs: Any) -> Any:
        """
        Create the alias if it has no ``AliasArn``, otherwise update it.

        Side Effects:
            Creates or updates the alias in AWS.

        Keyword Args:
            kwargs: Arguments forwarded to the manager ``create`` or ``update``.

        Returns:
            The manager ``create`` or ``update`` result.

        """
        manager = self.objects.using(self.session)  # type: ignore[attr-defined]
        if self.AliasArn is None:
            return manager.create(self, **kwargs)
        return manager.update(self, **kwargs)

    def delete(self) -> Any:
        """
        Delete the alias, refusing one without a ``FunctionName`` or ``Name``.

        Raises:
            ValueError: ``FunctionName`` or ``Name`` is not set.

        Returns:
            The manager ``delete`` result.

        """
        LambdaAliasFunctionName.require(self)
        if not self.Name:
            msg = "LambdaAlias.Name must be set before calling AWS"
            raise ValueError(msg)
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

    def invoke(  # noqa: PLR0913
        self,
        FunctionName: str,  # noqa: N803
        *,
        Qualifier: str | None = None,  # noqa: N803
        Payload: bytes | str | Any = None,  # noqa: N803
        InvocationType: Literal[  # noqa: N803
            "RequestResponse", "Event", "DryRun"
        ] = "RequestResponse",
        LogType: Literal["None", "Tail"] = "None",  # noqa: N803
        ClientContext: str | None = None,  # noqa: N803
    ) -> LambdaInvocationResponse:
        """
        Invoke a function and return the response with an unread payload.

        This runs the function's code and may have side effects. botocraft
        does not read, decode or close ``Payload``: the caller reads and closes
        the stream. ``LogResult`` is returned as AWS sends it (base64). A
        function error is HTTP 200 with ``FunctionError`` set, so it is
        reported on the response, not raised.

        Side Effects:
            Executes the function in AWS.

        Args:
            FunctionName: The name, ARN or partial ARN of the function.

        Keyword Args:
            Qualifier: The version or alias to invoke; ``$LATEST`` if ``None``.
            Payload: The event. ``bytes`` and ``str`` are sent unchanged; any
                other value is serialized with ``json.dumps``; ``None`` sends
                no payload.
            InvocationType: ``RequestResponse``, ``Event`` or ``DryRun``.
            LogType: ``Tail`` returns the last 4 KB of the log in ``LogResult``.
            ClientContext: Base64-encoded client context to pass to the function.

        Raises:
            botocore.exceptions.ClientError: The call itself failed.

        Returns:
            The invocation response; ``Payload`` is an unread stream.

        """
        from botocraft.services.lambda_ import LambdaInvocationResponse

        if Payload is not None and not isinstance(Payload, (bytes, str)):
            Payload = json.dumps(Payload).encode()  # noqa: N806
        members = {
            "Qualifier": Qualifier,
            "Payload": Payload,
            "InvocationType": InvocationType,
            "LogType": LogType,
            "ClientContext": ClientContext,
        }
        response = self.client.invoke(
            FunctionName=self.serialize(FunctionName),
            **{key: value for key, value in members.items() if value is not None},
        )
        response.pop("ResponseMetadata", None)
        return LambdaInvocationResponse(**response)
