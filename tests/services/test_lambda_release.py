"""Offline tests for the Lambda release surface (code, versions, aliases, waiters)."""

import inspect
import io
import json
from collections.abc import Iterator
from typing import Any
from unittest.mock import MagicMock, patch

import boto3
import pytest
from botocore.exceptions import ClientError, WaiterError
from botocore.response import StreamingBody
from botocore.stub import Stubber
from moto import mock_aws

from botocraft.services.abstract import PrimaryBoto3ModelQuerySet
from botocraft.services.lambda_ import (
    FunctionCode,
    LambdaAlias,
    LambdaAliasManager,
    LambdaAliasRoutingConfig,
    LambdaFunction,
    LambdaFunctionManager,
    LambdaImageConfig,
    LambdaImageConfigResponse,
)

# isort: split
# The generated service module must load before the mixin module it imports.
from botocraft.mixins.lambda_ import LambdaFunctionWaiter, LambdaFunctionWaiterError

ACCOUNT = "123456789012"
IMAGE_URI = f"{ACCOUNT}.dkr.ecr.us-east-1.amazonaws.com/demo:1"


@pytest.fixture
def aws_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """Point boto3 at a fake region with fake credentials."""
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "testing")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "testing")
    monkeypatch.setenv("AWS_SESSION_TOKEN", "testing")


@pytest.fixture
def lambda_client(aws_env: None) -> Iterator[Any]:  # noqa: ARG001
    """Return a boto3 Lambda client inside ``mock_aws``."""
    with mock_aws():
        yield boto3.client("lambda")


@pytest.fixture
def role_arn(lambda_client: Any) -> str:  # noqa: ARG001
    """Create a Lambda execution role in moto and return its ARN."""
    trust = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Principal": {"Service": "lambda.amazonaws.com"},
                "Action": "sts:AssumeRole",
            }
        ],
    }
    role = boto3.client("iam").create_role(
        RoleName="lambda-role", AssumeRolePolicyDocument=json.dumps(trust)
    )
    return role["Role"]["Arn"]


@pytest.fixture
def manager(lambda_client: Any) -> Any:
    """Return a factory binding a botocraft manager class to ``lambda_client``."""

    def _make(cls: type) -> Any:
        mgr = cls()
        mgr.client = lambda_client
        return mgr

    return _make


@pytest.fixture
def image_function(manager: Any, role_arn: str) -> LambdaFunction:
    """Create a container-image function in moto and return it."""
    model = LambdaFunction(
        FunctionName="demo",
        Role=role_arn,
        PackageType="Image",
    )
    return manager(LambdaFunctionManager).create(
        model, Code=FunctionCode(ImageUri=IMAGE_URI)
    )


def test_moto_creates_image_function(manager: Any, image_function: LambdaFunction):
    assert image_function.FunctionName == "demo"
    fetched = manager(LambdaFunctionManager).get_function_configuration("demo")
    assert fetched is not None
    assert fetched.PackageType == "Image"


def make_manager(cls: Any, client: MagicMock) -> Any:
    """Build a manager around a mock client, with no session."""
    mgr = cls.__new__(cls)
    mgr.client = client
    mgr.session = None
    return mgr


def function_payload(**extra: Any) -> dict[str, Any]:
    """Return a minimal ``FunctionConfiguration`` response."""
    return {
        "FunctionName": "demo",
        "FunctionArn": f"arn:aws:lambda:us-east-1:{ACCOUNT}:function:demo",
        "PackageType": "Image",
        **extra,
    }


def test_update_code_sends_only_image_members() -> None:
    client = MagicMock()
    client.update_function_code.return_value = function_payload()
    fn = make_manager(LambdaFunctionManager, client).update_code(
        "demo", "x/y:2", Publish=True, RevisionId="r1"
    )
    client.update_function_code.assert_called_once_with(
        FunctionName="demo", ImageUri="x/y:2", Publish=True, RevisionId="r1"
    )
    assert isinstance(fn, LambdaFunction)
    # Tags default to an empty list and are not hydrated (no list_tags call).
    assert fn.Tags == []
    client.list_tags.assert_not_called()


def test_update_code_requires_image_uri() -> None:
    mgr = make_manager(LambdaFunctionManager, MagicMock())
    with pytest.raises(TypeError):
        mgr.update_code("demo")  # type: ignore[call-arg]


@pytest.fixture
def published() -> LambdaFunction:
    client = MagicMock()
    client.publish_version.return_value = function_payload(Version="3")
    fn = make_manager(LambdaFunctionManager, client).publish_version("demo")
    client.publish_version.assert_called_once_with(FunctionName="demo")
    return fn


def test_publish_version_returns_numbered_function(published: LambdaFunction) -> None:
    assert published.Version == "3"


def test_publish_version_result_cannot_delete(published: LambdaFunction) -> None:
    with pytest.raises(ValueError):  # noqa: PT011
        published.delete()


@pytest.mark.usefixtures("image_function")
def test_update_and_publish_in_moto(manager: Any):
    mgr = manager(LambdaFunctionManager)
    mgr.update_code("demo", IMAGE_URI)
    version = mgr.publish_version("demo")
    assert version.Version == "1"


ROLE = f"arn:aws:iam::{ACCOUNT}:role/demo"
IMAGE_CONFIG = {
    "Command": ["a.h"],
    "EntryPoint": ["/e"],
    "WorkingDirectory": "/w",
}


def image_manager(**extra: Any) -> tuple[Any, MagicMock]:
    """Return a manager whose mock client serves an image function."""
    client = MagicMock()
    payload = function_payload(**extra)
    client.get_function_configuration.return_value = payload
    client.list_tags.return_value = {"Tags": {}}
    client.update_function_configuration.return_value = payload
    client.create_function.return_value = payload
    return make_manager(LambdaFunctionManager, client), client


def test_create_with_default_architectures_sends_none() -> None:
    mgr, client = image_manager()
    model = LambdaFunction(FunctionName="d", Role=ROLE, PackageType="Image")
    mgr.create(model, Code=FunctionCode(ImageUri=IMAGE_URI))
    assert "Architectures" not in client.create_function.call_args.kwargs


def test_get_fills_image_config_from_response() -> None:
    mgr, _ = image_manager(ImageConfigResponse={"ImageConfig": IMAGE_CONFIG})
    fn = mgr.get_function_configuration("demo")
    assert fn.ImageConfig is not None
    assert fn.ImageConfig.Command == ["a.h"]
    assert fn.ImageConfig.EntryPoint == ["/e"]
    assert fn.ImageConfig.WorkingDirectory == "/w"


def test_response_with_only_error_leaves_image_config_none() -> None:
    error = {"ErrorCode": "Failed", "Message": "boom"}
    mgr, _ = image_manager(ImageConfigResponse={"Error": error})
    assert mgr.get_function_configuration("demo").ImageConfig is None


def test_update_sends_only_set_image_members() -> None:
    mgr, client = image_manager()
    fn = mgr.get_function_configuration("demo")
    fn.ImageConfig = LambdaImageConfig(Command=["b.h"])
    mgr.update(fn)
    sent = client.update_function_configuration.call_args.kwargs
    assert sent["ImageConfig"] == {"Command": ["b.h"]}
    assert "ImageConfigResponse" not in sent


def test_update_round_trips_read_image_config() -> None:
    mgr, client = image_manager(ImageConfigResponse={"ImageConfig": IMAGE_CONFIG})
    mgr.update(mgr.get_function_configuration("demo"))
    sent = client.update_function_configuration.call_args.kwargs
    assert sent["ImageConfig"] == IMAGE_CONFIG
    assert "ImageConfigResponse" not in sent


def test_empty_command_is_sent_and_none_is_not() -> None:
    mgr, client = image_manager()
    fn = mgr.get_function_configuration("demo")
    fn.ImageConfig = LambdaImageConfig(Command=[])
    mgr.update(fn)
    sent = client.update_function_configuration.call_args.kwargs
    assert sent["ImageConfig"] == {"Command": []}
    fn.ImageConfig = LambdaImageConfig(Command=None, WorkingDirectory="/w")
    mgr.update(fn)
    sent = client.update_function_configuration.call_args.kwargs
    assert sent["ImageConfig"] == {"WorkingDirectory": "/w"}


def test_assignment_is_not_clobbered() -> None:
    mgr, _ = image_manager(ImageConfigResponse={"ImageConfig": IMAGE_CONFIG})
    fn = mgr.get_function_configuration("demo")
    assert fn.ImageConfig is not None
    fn.ImageConfig = None
    assert fn.ImageConfig is None
    new = LambdaImageConfig(Command=["n"])
    fn.ImageConfig = new
    assert fn.ImageConfig == new
    # A model-instance ImageConfigResponse must not break the before-validator,
    # on construction or when another field is assigned (re-validation).
    response = LambdaImageConfigResponse(ImageConfig=LambdaImageConfig(Command=["m"]))
    other = LambdaFunction(FunctionName="d", ImageConfigResponse=response)
    assert other.ImageConfig is not None
    assert other.ImageConfig.Command == ["m"]
    assert LambdaFunction.model_config.get("validate_assignment")
    other.ImageConfig = None
    other.Timeout = 5
    assert other.ImageConfig is None


def test_create_signature_has_no_image_config() -> None:
    for name in ("create", "update"):
        sig = inspect.signature(getattr(LambdaFunctionManager, name))
        assert "ImageConfig" not in sig.parameters
    fn = LambdaFunction(FunctionName="d", Role=ROLE, PackageType="Image")
    assert "ImageConfig" in fn.model_dump()


@pytest.mark.usefixtures("role_arn")
def test_create_sends_image_config_in_moto(manager: Any, role_arn: str) -> None:
    mgr = manager(LambdaFunctionManager)
    model = LambdaFunction(
        FunctionName="img",
        Role=role_arn,
        PackageType="Image",
        ImageConfig=LambdaImageConfig(**IMAGE_CONFIG),
    )
    mgr.create(model, Code=FunctionCode(ImageUri=IMAGE_URI))
    fetched = mgr.get_function_configuration("img")
    assert fetched is not None
    assert fetched.ImageConfig is not None
    assert fetched.ImageConfig.model_dump(exclude_none=True) == IMAGE_CONFIG


def test_version_function_refuses_save_and_delete() -> None:
    client = MagicMock()
    mgr = make_manager(LambdaFunctionManager, client)
    fn = LambdaFunction(FunctionName="demo", Role=ROLE, Version="2")
    with patch.object(LambdaFunction, "objects") as objects:
        objects.using.return_value = mgr
        with pytest.raises(ValueError, match="version"):
            fn.save()
        with pytest.raises(ValueError, match="version"):
            fn.delete()
    assert client.mock_calls == []
    latest = LambdaFunction(FunctionName="demo", Role=ROLE, Version="$LATEST")
    with patch.object(LambdaFunction, "objects") as objects:
        objects.using.return_value = mgr
        latest.delete()
    client.delete_function.assert_called_once_with(FunctionName="demo")


@pytest.mark.parametrize("method", ["save", "delete"])
def test_empty_version_refuses_save_and_delete(method: str) -> None:
    client = MagicMock()
    fn = LambdaFunction(FunctionName="demo", Role=ROLE, Version="")
    with patch.object(LambdaFunction, "objects") as objects:
        objects.using.return_value = make_manager(LambdaFunctionManager, client)
        with pytest.raises(ValueError, match="version"):
            getattr(fn, method)()
    assert client.mock_calls == []


def test_manager_delete_version_passes_qualifier() -> None:
    client = MagicMock()
    make_manager(LambdaFunctionManager, client).delete("demo", Qualifier="2")
    client.delete_function.assert_called_once_with(FunctionName="demo", Qualifier="2")


def versions_manager(*pages: list[dict[str, Any]]) -> tuple[Any, MagicMock]:
    """Build a manager whose ``list_versions_by_function`` paginator yields ``pages``."""
    client = MagicMock()
    paginator = MagicMock()
    paginator.paginate.return_value = [{"Versions": page} for page in pages]
    client.get_paginator.return_value = paginator
    return make_manager(LambdaFunctionManager, client), client


def test_versions_paginates_all_pages() -> None:
    mgr, client = versions_manager(
        [function_payload(Version="$LATEST"), function_payload(Version="1")],
        [function_payload(Version="2")],
    )
    result = mgr.versions("demo")
    assert [fn.Version for fn in result] == ["$LATEST", "1", "2"]
    client.get_paginator.assert_called_once_with("list_versions_by_function")
    client.get_paginator.return_value.paginate.assert_called_once_with(
        FunctionName="demo"
    )


def test_versions_empty_page_with_marker_continues() -> None:
    mgr, _ = versions_manager([], [function_payload(Version="1")])
    assert [fn.Version for fn in mgr.versions("demo")] == ["1"]


def test_versions_empty_returns_queryset() -> None:
    mgr, _ = versions_manager()
    result = mgr.versions("demo")
    assert isinstance(result, PrimaryBoto3ModelQuerySet)
    assert len(result) == 0


def test_versions_items_have_no_tag_calls() -> None:
    mgr, client = versions_manager([function_payload(Version="1")])
    (item,) = mgr.versions("demo")
    client.list_tags.assert_not_called()
    assert item.Tags == []
    with pytest.raises(ValueError, match="version"):
        item.delete()


@pytest.mark.usefixtures("image_function")
def test_versions_in_moto(manager: Any) -> None:
    mgr = manager(LambdaFunctionManager)
    mgr.publish_version("demo")
    # Lambda reuses the last version when nothing changed, so change something.
    mgr.client.update_function_configuration(FunctionName="demo", Description="v2")
    mgr.publish_version("demo")
    assert [fn.Version for fn in mgr.versions("demo")] == ["$LATEST", "1", "2"]


ALIAS_ARN = f"arn:aws:lambda:us-east-1:{ACCOUNT}:function:f:live"


def alias_payload(**extra: Any) -> dict[str, Any]:
    """Return a minimal ``AliasConfiguration`` response (no ``FunctionName``)."""
    return {
        "AliasArn": ALIAS_ARN,
        "Name": "live",
        "FunctionVersion": "1",
        "RevisionId": "r1",
        **extra,
    }


def test_routing_config_default_is_empty_dict() -> None:
    assert LambdaAliasRoutingConfig().AdditionalVersionWeights == {}


def test_alias_create_sends_routing_dict() -> None:
    client = MagicMock()
    client.create_alias.return_value = alias_payload()
    model = LambdaAlias(
        FunctionName="f",
        Name="live",
        FunctionVersion="1",
        RoutingConfig=LambdaAliasRoutingConfig(AdditionalVersionWeights={"2": 0.1}),
    )
    result = make_manager(LambdaAliasManager, client).create(model)
    client.create_alias.assert_called_once_with(
        FunctionName="f",
        Name="live",
        FunctionVersion="1",
        RoutingConfig={"AdditionalVersionWeights": {"2": 0.1}},
    )
    assert result.FunctionName == "f"


def test_alias_create_and_update_require_function_name() -> None:
    client = MagicMock()
    mgr = make_manager(LambdaAliasManager, client)
    model = LambdaAlias(Name="live", FunctionVersion="1")
    with pytest.raises(ValueError, match="FunctionName"):
        mgr.create(model)
    with pytest.raises(ValueError, match="FunctionName"):
        mgr.update(model)
    client.create_alias.assert_not_called()
    client.update_alias.assert_not_called()


def test_alias_update_empty_map_vs_none() -> None:
    client = MagicMock()
    client.update_alias.return_value = alias_payload()
    mgr = make_manager(LambdaAliasManager, client)
    mgr.update(
        LambdaAlias(
            FunctionName="f",
            Name="live",
            FunctionVersion="2",
            RoutingConfig=LambdaAliasRoutingConfig(AdditionalVersionWeights={}),
        )
    )
    assert client.update_alias.call_args.kwargs["RoutingConfig"] == {
        "AdditionalVersionWeights": {}
    }
    client.update_alias.reset_mock()
    mgr.update(
        LambdaAlias(
            FunctionName="f", Name="live", FunctionVersion="2", RoutingConfig=None
        )
    )
    assert "RoutingConfig" not in client.update_alias.call_args.kwargs


def test_alias_update_sends_revision_id_and_sets_function_name() -> None:
    client = MagicMock()
    client.update_alias.return_value = alias_payload(RevisionId="r2")
    model = LambdaAlias(
        FunctionName="f", Name="live", FunctionVersion="2", RevisionId="r1"
    )
    result = make_manager(LambdaAliasManager, client).update(model)
    kwargs = client.update_alias.call_args.kwargs
    assert kwargs["RevisionId"] == "r1"
    assert kwargs["FunctionName"] == "f"
    assert result.FunctionName == "f"
    assert result.RevisionId == "r2"


def test_alias_get_and_list_set_function_name() -> None:
    client = MagicMock()
    client.get_alias.return_value = alias_payload()
    paginator = client.get_paginator.return_value
    paginator.paginate.return_value = [
        {"Aliases": [alias_payload(), alias_payload(Name="beta")]}
    ]
    mgr = make_manager(LambdaAliasManager, client)
    got = mgr.get("f", "live")
    assert got is not None
    assert got.FunctionName == "f"
    client.get_alias.assert_called_once_with(FunctionName="f", Name="live")
    listed = mgr.list("f", FunctionVersion="1")
    client.get_paginator.assert_called_once_with("list_aliases")
    paginator.paginate.assert_called_once_with(FunctionName="f", FunctionVersion="1")
    assert isinstance(listed, PrimaryBoto3ModelQuerySet)
    assert [a.FunctionName for a in listed] == ["f", "f"]


def test_alias_model_delete_uses_pk() -> None:
    client = MagicMock()
    mgr = make_manager(LambdaAliasManager, client)
    alias = LambdaAlias(FunctionName="f", Name="live", AliasArn=ALIAS_ARN)
    assert dict(alias.pk) == {"FunctionName": "f", "Name": "live"}
    with patch.object(LambdaAlias, "objects") as objects:
        objects.using.return_value = mgr
        alias.delete()
    client.delete_alias.assert_called_once_with(FunctionName="f", Name="live")


def test_alias_model_delete_without_function_name_raises() -> None:
    client = MagicMock()
    mgr = make_manager(LambdaAliasManager, client)
    with patch.object(LambdaAlias, "objects") as objects:
        objects.using.return_value = mgr
        with pytest.raises(ValueError, match="FunctionName"):
            LambdaAlias(Name="live").delete()
    client.delete_alias.assert_not_called()


@pytest.mark.usefixtures("image_function")
def test_alias_weights_in_moto(manager: Any) -> None:
    fn_mgr = manager(LambdaFunctionManager)
    fn_mgr.publish_version("demo")
    fn_mgr.client.update_function_configuration(FunctionName="demo", Description="v2")
    fn_mgr.publish_version("demo")
    mgr = manager(LambdaAliasManager)
    mgr.client = MagicMock(wraps=mgr.client)
    created = mgr.create(
        LambdaAlias(
            FunctionName="demo",
            Name="live",
            FunctionVersion="1",
            RoutingConfig=LambdaAliasRoutingConfig(AdditionalVersionWeights={"2": 0.1}),
        )
    )
    assert created.FunctionName == "demo"
    got = mgr.get("demo", "live")
    assert got is not None
    assert got.RoutingConfig is not None
    assert got.RoutingConfig.AdditionalVersionWeights == {"2": 0.1}
    got.FunctionVersion = "2"
    got.RoutingConfig = LambdaAliasRoutingConfig(AdditionalVersionWeights={})
    updated = mgr.update(got)
    assert mgr.client.update_alias.call_args.kwargs["RoutingConfig"] == {
        "AdditionalVersionWeights": {}
    }
    assert updated.FunctionVersion == "2"
    after = mgr.get("demo", "live")
    assert after is not None
    assert not (after.RoutingConfig and after.RoutingConfig.AdditionalVersionWeights)


def waiting_model(manager: Any, **extra: Any) -> tuple[LambdaFunction, Stubber, Any]:
    """Return a function model whose ``objects`` use a stubbed client."""
    mgr = manager(LambdaFunctionManager)
    stubber = Stubber(mgr.client)
    model = LambdaFunction(FunctionName="demo", **extra)
    return model, stubber, mgr


def run_wait(model: LambdaFunction, mgr: Any, method: str, **kwargs: Any) -> Any:
    """Call a model wait method with ``objects`` patched to ``mgr``."""
    with patch.object(LambdaFunction, "objects") as objects:
        objects.using.return_value = mgr
        return getattr(model, method)(**kwargs)


def test_wait_until_updated_polls_then_succeeds(manager: Any) -> None:
    model, stubber, mgr = waiting_model(manager)
    for status in ("InProgress", "Successful"):
        stubber.add_response(
            "get_function",
            {"Configuration": {"LastUpdateStatus": status}},
            {"FunctionName": "demo"},
        )
    with stubber:
        assert run_wait(model, mgr, "wait_until_updated", delay=0) is None
        stubber.assert_no_pending_responses()


def test_wait_until_updated_failure_surfaces_reason(manager: Any) -> None:
    model, stubber, mgr = waiting_model(manager)
    stubber.add_response(
        "get_function",
        {
            "Configuration": {
                "LastUpdateStatus": "Failed",
                "LastUpdateStatusReason": "image deleted",
                "LastUpdateStatusReasonCode": "ImageDeleted",
            }
        },
        {"FunctionName": "demo"},
    )
    with stubber, pytest.raises(LambdaFunctionWaiterError) as info:
        run_wait(model, mgr, "wait_until_updated", delay=0)
    exc = info.value
    assert isinstance(exc, WaiterError)
    assert exc.status_reason == "image deleted"
    assert exc.status_reason_code == "ImageDeleted"
    assert "image deleted" in str(exc)
    assert "ImageDeleted" in str(exc)


def test_wait_until_active_failure_reads_state_reason(manager: Any) -> None:
    model, stubber, mgr = waiting_model(manager)
    stubber.add_response(
        "get_function",
        {
            "Configuration": {
                "State": "Failed",
                "StateReason": "no eni",
                "StateReasonCode": "EniLimitExceeded",
            }
        },
        {"FunctionName": "demo"},
    )
    with stubber, pytest.raises(LambdaFunctionWaiterError) as info:
        run_wait(model, mgr, "wait_until_active", delay=0)
    assert info.value.status_reason == "no eni"
    assert info.value.status_reason_code == "EniLimitExceeded"


def test_wait_until_version_active_flat_response(manager: Any) -> None:
    model, stubber, mgr = waiting_model(manager, Version="3")
    stubber.add_response(
        "get_function_configuration",
        {"State": "Pending"},
        {"FunctionName": "demo", "Qualifier": "3"},
    )
    stubber.add_response(
        "get_function_configuration",
        {"State": "Active"},
        {"FunctionName": "demo", "Qualifier": "3"},
    )
    with stubber:
        assert run_wait(model, mgr, "wait_until_version_active", delay=0) is None
        stubber.assert_no_pending_responses()

    failing, stubber, mgr = waiting_model(manager, Version="3")
    stubber.add_response(
        "get_function_configuration",
        {"State": "Failed", "StateReason": "boom", "StateReasonCode": "InternalError"},
        {"FunctionName": "demo", "Qualifier": "4"},
    )
    with stubber, pytest.raises(LambdaFunctionWaiterError) as info:
        run_wait(failing, mgr, "wait_until_version_active", Qualifier="4", delay=0)
    assert info.value.status_reason == "boom"
    assert info.value.status_reason_code == "InternalError"


def test_waiter_config_only_non_none_keys(manager: Any) -> None:
    model, _, mgr = waiting_model(manager)
    waiter = MagicMock()
    mgr.get_waiter = MagicMock(return_value=waiter)
    run_wait(model, mgr, "wait_until_updated")
    mgr.get_waiter.assert_called_once_with("function_updated_v2")
    waiter.wait.assert_called_once_with(FunctionName="demo")
    waiter.wait.reset_mock()
    run_wait(model, mgr, "wait_until_updated", delay=0)
    waiter.wait.assert_called_once_with(FunctionName="demo", WaiterConfig={"Delay": 0})


def test_wait_timeout_has_no_reason(manager: Any) -> None:
    model, stubber, mgr = waiting_model(manager)
    for _ in range(2):
        stubber.add_response(
            "get_function",
            {"Configuration": {"LastUpdateStatus": "InProgress"}},
            {"FunctionName": "demo"},
        )
    with stubber, pytest.raises(LambdaFunctionWaiterError) as info:
        run_wait(model, mgr, "wait_until_updated", max_attempts=2, delay=0)
    exc = info.value
    assert exc.status_reason is None
    assert exc.status_reason_code is None
    assert "FunctionUpdatedV2" in str(exc)
    assert "Max attempts exceeded" in str(exc)


def test_unknown_waiter_name_still_raises_original_error() -> None:
    error = WaiterError("mystery", "boom", {"Configuration": {}})
    manager = MagicMock()
    manager.get_waiter.return_value.wait.side_effect = error
    with pytest.raises(LambdaFunctionWaiterError) as info:
        LambdaFunctionWaiter(manager).wait("mystery")
    assert isinstance(info.value, WaiterError)
    assert info.value.__cause__ is error
    assert info.value.status_reason is None
    assert info.value.status_reason_code is None
    assert "boom" in str(info.value)


def test_wait_not_found_has_no_reason(manager: Any) -> None:
    model, stubber, mgr = waiting_model(manager)
    stubber.add_client_error("get_function", "ResourceNotFoundException")
    with stubber, pytest.raises(LambdaFunctionWaiterError) as info:
        run_wait(model, mgr, "wait_until_active", delay=0)
    exc = info.value
    assert exc.status_reason is None
    assert exc.status_reason_code is None
    assert "ResourceNotFoundException" in str(exc)
    assert "FunctionActiveV2" in str(exc)


@pytest.mark.usefixtures("image_function")
def test_waiters_pass_in_moto(manager: Any) -> None:
    mgr = manager(LambdaFunctionManager)
    model = mgr.get_function_configuration("demo")
    assert model is not None
    assert run_wait(model, mgr, "wait_until_updated", delay=0) is None
    assert run_wait(model, mgr, "wait_until_active", delay=0) is None
    assert (
        run_wait(model, mgr, "wait_until_version_active", Qualifier="$LATEST", delay=0)
        is None
    )


def invoke_client(status: int = 200, **extra: Any) -> MagicMock:
    """Return a mock client whose ``invoke`` returns an unread stream."""
    client = MagicMock()
    client.invoke.return_value = {
        "StatusCode": status,
        "Payload": StreamingBody(io.BytesIO(b'{"ok": true}'), 12),
        "ResponseMetadata": {"HTTPStatusCode": status},
        **extra,
    }
    return client


@pytest.mark.parametrize(
    ("payload", "sent"),
    [
        ({"a": 1}, b'{"a": 1}'),
        ("raw", "raw"),
        (b"raw", b"raw"),
        (0, b"0"),
        (False, b"false"),
        ("", ""),
        (b"", b""),
    ],
)
def test_invoke_serializes_payload(payload: Any, sent: Any) -> None:
    client = invoke_client()
    make_manager(LambdaFunctionManager, client).invoke("demo", Payload=payload)
    assert client.invoke.call_args.kwargs["Payload"] == sent


def test_invoke_without_payload_sends_no_payload_key() -> None:
    client = invoke_client()
    make_manager(LambdaFunctionManager, client).invoke("demo")
    assert "Payload" not in client.invoke.call_args.kwargs


def test_invoke_returns_unread_stream() -> None:
    client = invoke_client()
    response = make_manager(LambdaFunctionManager, client).invoke("demo")
    assert response.StatusCode == 200
    assert response.Payload.read() == b'{"ok": true}'


def test_invoke_function_error_is_a_response() -> None:
    client = invoke_client(FunctionError="Unhandled")
    response = make_manager(LambdaFunctionManager, client).invoke("demo")
    assert response.FunctionError == "Unhandled"
    assert response.StatusCode == 200


def test_invoke_log_result_is_not_decoded() -> None:
    client = invoke_client(LogResult="aGVsbG8=")
    response = make_manager(LambdaFunctionManager, client).invoke(
        "demo", LogType="Tail"
    )
    assert response.LogResult == "aGVsbG8="


def test_invoke_kwargs_only_set_members() -> None:
    client = invoke_client()
    mgr = make_manager(LambdaFunctionManager, client)
    mgr.invoke("demo", Qualifier="2", ClientContext="ctx", LogType="Tail")
    assert client.invoke.call_args.kwargs == {
        "FunctionName": "demo",
        "Qualifier": "2",
        "ClientContext": "ctx",
        "InvocationType": "RequestResponse",
        "LogType": "Tail",
    }
    client.invoke.reset_mock()
    mgr.invoke("demo")
    assert client.invoke.call_args.kwargs == {
        "FunctionName": "demo",
        "InvocationType": "RequestResponse",
        "LogType": "None",
    }


def test_invoke_event_type() -> None:
    client = invoke_client(status=202)
    response = make_manager(LambdaFunctionManager, client).invoke(
        "demo", InvocationType="Event"
    )
    assert response.StatusCode == 202
    assert client.invoke.call_args.kwargs["InvocationType"] == "Event"


@pytest.mark.parametrize(
    ("version", "explicit", "expected"),
    [
        ("3", None, "3"),
        ("$LATEST", None, None),
        ("3", "7", "7"),
        ("", None, None),
    ],
)
def test_model_invoke_uses_numeric_version_as_qualifier(
    version: str, explicit: str | None, expected: str | None
) -> None:
    client = invoke_client()
    function = LambdaFunction(**function_payload(Version=version))
    with patch.object(LambdaFunction, "objects") as objects:
        objects.using.return_value = make_manager(LambdaFunctionManager, client)
        function.invoke({"a": 1}, Qualifier=explicit)
    objects.using.assert_called_once_with(function.session)
    assert client.invoke.call_args.kwargs.get("Qualifier") == expected


def test_client_error_propagates() -> None:
    client = MagicMock()
    error = ClientError({"Error": {"Code": "ResourceNotFoundException"}}, "Invoke")
    client.invoke.side_effect = error
    with pytest.raises(ClientError) as raised:
        make_manager(LambdaFunctionManager, client).invoke("demo")
    assert raised.value is error


def test_full_release_cycle_in_moto(  # noqa: PLR0915
    manager: Any, role_arn: str
) -> None:
    fn_mgr = manager(LambdaFunctionManager)
    fn_mgr.client = MagicMock(wraps=fn_mgr.client)
    alias_mgr = manager(LambdaAliasManager)
    alias_mgr.client = MagicMock(wraps=alias_mgr.client)

    def wait(model: LambdaFunction, method: str, **kwargs: Any) -> None:
        assert run_wait(model, fn_mgr, method, delay=0, **kwargs) is None

    def fresh() -> LambdaFunction:
        model = fn_mgr.get_function_configuration("demo")
        assert model is not None
        return model

    def deployed_image() -> str:
        # The function model carries no Code member, so read it from the client.
        code = fn_mgr.client.get_function(FunctionName="demo")["Code"]
        return str(code["ImageUri"])

    # Create with all three ImageConfig members.
    fn_mgr.create(
        LambdaFunction(
            FunctionName="demo",
            Role=role_arn,
            PackageType="Image",
            ImageConfig=LambdaImageConfig(**IMAGE_CONFIG),
        ),
        Code=FunctionCode(ImageUri=IMAGE_URI),
    )

    # Update the code to :2 and wait.
    image_2 = f"{ACCOUNT}.dkr.ecr.us-east-1.amazonaws.com/demo:2"
    updated_code = fn_mgr.update_code("demo", image_2)
    assert updated_code.Version == "$LATEST"
    wait(updated_code, "wait_until_updated")
    current = fresh()
    assert deployed_image() == image_2

    # Change MemorySize and ImageConfig.Command, then update.
    assert current.ImageConfig is not None
    current.MemorySize = 256
    current.ImageConfig = LambdaImageConfig(
        Command=["b.h"],
        EntryPoint=current.ImageConfig.EntryPoint,
        WorkingDirectory=current.ImageConfig.WorkingDirectory,
    )
    fn_mgr.update(current)
    sent = fn_mgr.client.update_function_configuration.call_args.kwargs
    assert sent["MemorySize"] == 256
    # moto limitation: moto ignores a changed ImageConfig.Command, so assert the
    # kwargs sent rather than the value read back.
    assert sent["ImageConfig"] == {
        "Command": ["b.h"],
        "EntryPoint": ["/e"],
        "WorkingDirectory": "/w",
    }
    wait(current, "wait_until_updated")
    current = fresh()
    assert current.MemorySize == 256

    # Publish v1 and wait for it.
    v1 = fn_mgr.publish_version("demo")
    assert v1.Version == "1"
    wait(v1, "wait_until_version_active")

    # Alias 'live' on v1.
    alias_mgr.create(LambdaAlias(FunctionName="demo", Name="live", FunctionVersion="1"))
    alias = alias_mgr.get("demo", "live")
    assert alias is not None
    assert alias.FunctionVersion == "1"

    # Second code update, wait, re-read, publish v2.
    image_3 = f"{ACCOUNT}.dkr.ecr.us-east-1.amazonaws.com/demo:3"
    wait(fn_mgr.update_code("demo", image_3), "wait_until_updated")
    fresh()
    assert deployed_image() == image_3
    v2 = fn_mgr.publish_version("demo")
    assert v2.Version == "2"
    wait(v2, "wait_until_version_active")

    # Shift traffic gradually: 0.1 then 0.5 to version 2.
    for weight in (0.1, 0.5):
        alias = alias_mgr.get("demo", "live")
        assert alias is not None
        read_revision = alias.RevisionId
        alias.RoutingConfig = LambdaAliasRoutingConfig(
            AdditionalVersionWeights={"2": weight}
        )
        alias_mgr.update(alias)
        # moto limitation: moto never changes RevisionId and accepts stale ids, so
        # assert only that the id we read is the one sent.
        sent_alias = alias_mgr.client.update_alias.call_args.kwargs
        assert sent_alias["RevisionId"] == read_revision
        assert sent_alias["RoutingConfig"] == {
            "AdditionalVersionWeights": {"2": weight}
        }
        shifted = alias_mgr.get("demo", "live")
        assert shifted is not None
        assert shifted.FunctionVersion == "1"
        assert shifted.RoutingConfig is not None
        assert shifted.RoutingConfig.AdditionalVersionWeights == {"2": weight}

    # Move fully to version 2 with an empty weight map.
    alias = alias_mgr.get("demo", "live")
    assert alias is not None
    alias.FunctionVersion = "2"
    alias.RoutingConfig = LambdaAliasRoutingConfig(AdditionalVersionWeights={})
    alias_mgr.update(alias)
    assert alias_mgr.client.update_alias.call_args.kwargs["RoutingConfig"] == {
        "AdditionalVersionWeights": {}
    }
    moved = alias_mgr.get("demo", "live")
    assert moved is not None
    assert moved.FunctionVersion == "2"
    assert not (moved.RoutingConfig and moved.RoutingConfig.AdditionalVersionWeights)

    # All versions are listed.
    assert [f.Version for f in fn_mgr.versions("demo")] == ["$LATEST", "1", "2"]

    # Demote the alias to v1, then delete it.
    moved.FunctionVersion = "1"
    alias_mgr.update(moved)
    assert alias_mgr.client.update_alias.call_args.kwargs["FunctionVersion"] == "1"
    demoted = alias_mgr.get("demo", "live")
    assert demoted is not None
    assert demoted.FunctionVersion == "1"
    alias_mgr.delete("demo", "live")
    with pytest.raises(ClientError) as alias_gone:
        alias_mgr.get("demo", "live")
    assert alias_gone.value.response["Error"]["Code"] == "ResourceNotFoundException"

    # Delete the function; a later get raises (get does not swallow the error).
    fn_mgr.delete("demo")
    with pytest.raises(ClientError) as fn_gone:
        fn_mgr.get("demo")
    assert fn_gone.value.response["Error"]["Code"] == "ResourceNotFoundException"


def test_alias_save_creates_when_no_arn() -> None:
    client = MagicMock()
    client.create_alias.return_value = alias_payload()
    mgr = make_manager(LambdaAliasManager, client)
    alias = LambdaAlias(FunctionName="f", Name="live", FunctionVersion="1")
    with patch.object(LambdaAlias, "objects") as objects:
        objects.using.return_value = mgr
        alias.save()
    client.create_alias.assert_called_once()
    client.update_alias.assert_not_called()


def test_alias_save_updates_when_arn_set() -> None:
    client = MagicMock()
    client.update_alias.return_value = alias_payload()
    mgr = make_manager(LambdaAliasManager, client)
    alias = LambdaAlias(
        FunctionName="f", Name="live", FunctionVersion="1", AliasArn=ALIAS_ARN
    )
    with patch.object(LambdaAlias, "objects") as objects:
        objects.using.return_value = mgr
        alias.save()
    client.update_alias.assert_called_once()
    client.create_alias.assert_not_called()


@pytest.mark.usefixtures("image_function")
def test_alias_save_in_moto(manager: Any) -> None:
    fn_mgr = manager(LambdaFunctionManager)
    fn_mgr.publish_version("demo")
    fn_mgr.client.update_function_configuration(FunctionName="demo", Description="v2")
    fn_mgr.publish_version("demo")
    mgr = manager(LambdaAliasManager)
    with patch.object(LambdaAlias, "objects") as objects:
        objects.using.return_value = mgr
        LambdaAlias(
            FunctionName="demo",
            Name="live",
            FunctionVersion="1",
            RoutingConfig=LambdaAliasRoutingConfig(AdditionalVersionWeights={"2": 0.1}),
        ).save()
        got = mgr.get("demo", "live")
        assert got is not None
        assert got.RoutingConfig is not None
        assert got.RoutingConfig.AdditionalVersionWeights == {"2": 0.1}
        got.FunctionVersion = "2"
        got.RoutingConfig = LambdaAliasRoutingConfig(AdditionalVersionWeights={})
        got.save()
    after = mgr.get("demo", "live")
    assert after is not None
    assert after.FunctionVersion == "2"
    assert not (after.RoutingConfig and after.RoutingConfig.AdditionalVersionWeights)


def test_alias_delete_without_name_raises() -> None:
    client = MagicMock()
    mgr = make_manager(LambdaAliasManager, client)
    with patch.object(LambdaAlias, "objects") as objects:
        objects.using.return_value = mgr
        with pytest.raises(ValueError, match="Name"):
            LambdaAlias(FunctionName="f").delete()
    client.delete_alias.assert_not_called()


def test_wait_until_version_active_requires_version(manager: Any) -> None:
    model, _, mgr = waiting_model(manager)
    with pytest.raises(ValueError, match="Version"):
        run_wait(model, mgr, "wait_until_version_active", delay=0)


def test_layers_default_is_none() -> None:
    assert LambdaFunction(FunctionName="d").Layers is None


def test_create_without_layers_sends_no_layers_key() -> None:
    mgr, client = image_manager()
    model = LambdaFunction(FunctionName="d", Role=ROLE, PackageType="Image")
    mgr.create(model, Code=FunctionCode(ImageUri=IMAGE_URI))
    assert "Layers" not in client.create_function.call_args.kwargs


def test_update_without_layers_sends_no_layers_key() -> None:
    mgr, client = image_manager()
    fn = LambdaFunction(FunctionName="demo", Role=ROLE, PackageType="Image")
    mgr.update(fn)
    assert "Layers" not in client.update_function_configuration.call_args.kwargs


def test_layers_read_back_round_trip_through_update() -> None:
    layer = f"arn:aws:lambda:us-east-1:{ACCOUNT}:layer:l:1"
    mgr, client = image_manager(Layers=[{"Arn": layer}])
    fn = mgr.get_function_configuration("demo")
    mgr.update(fn)
    sent = client.update_function_configuration.call_args.kwargs
    assert sent["Layers"] == [layer]


EMPTY_IMAGE_CONFIG = {"EntryPoint": [], "Command": []}


def test_read_with_empty_image_config_response_leaves_image_config_unset() -> None:
    # moto reports ``{"EntryPoint": [], "Command": []}`` for every function.
    mgr, client = image_manager(ImageConfigResponse={"ImageConfig": EMPTY_IMAGE_CONFIG})
    fn = mgr.get_function_configuration("demo")
    assert fn.ImageConfig is None
    mgr.update(fn)
    assert "ImageConfig" not in client.update_function_configuration.call_args.kwargs


def test_read_drops_only_empty_image_config_members() -> None:
    config = {"EntryPoint": [], "Command": ["a.h"], "WorkingDirectory": ""}
    mgr, client = image_manager(ImageConfigResponse={"ImageConfig": config})
    fn = mgr.get_function_configuration("demo")
    mgr.update(fn)
    sent = client.update_function_configuration.call_args.kwargs
    assert sent["ImageConfig"] == {"Command": ["a.h"]}


def test_versions_items_round_trip_without_empty_image_members() -> None:
    mgr, _ = versions_manager(
        [
            function_payload(
                Version="1", ImageConfigResponse={"ImageConfig": EMPTY_IMAGE_CONFIG}
            )
        ]
    )
    (item,) = mgr.versions("demo")
    assert item.ImageConfig is None


@pytest.mark.usefixtures("image_function")
def test_moto_versions_and_get_do_not_expose_empty_image_members(manager: Any) -> None:
    mgr = manager(LambdaFunctionManager)
    mgr.publish_version("demo")
    for fn in [mgr.get_function_configuration("demo"), *mgr.versions("demo")]:
        assert fn.ImageConfig is None
    latest = mgr.get_function_configuration("demo")
    mgr.client = MagicMock(wraps=mgr.client)
    mgr.update(latest)
    assert (
        "ImageConfig" not in mgr.client.update_function_configuration.call_args.kwargs
    )
