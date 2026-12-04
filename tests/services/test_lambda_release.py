"""Offline tests for the Lambda release surface (code, versions, aliases, waiters)."""

import inspect
import json
from collections.abc import Iterator
from typing import Any
from unittest.mock import MagicMock, patch

import boto3
import pytest
from moto import mock_aws

from botocraft.services.abstract import PrimaryBoto3ModelQuerySet
from botocraft.services.lambda_ import (
    FunctionCode,
    LambdaFunction,
    LambdaFunctionManager,
    LambdaImageConfig,
    LambdaImageConfigResponse,
)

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
    fetched = manager(LambdaFunctionManager).get("demo")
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
    fn = mgr.get("demo")
    assert fn.ImageConfig is not None
    assert fn.ImageConfig.Command == ["a.h"]
    assert fn.ImageConfig.EntryPoint == ["/e"]
    assert fn.ImageConfig.WorkingDirectory == "/w"


def test_response_with_only_error_leaves_image_config_none() -> None:
    error = {"ErrorCode": "Failed", "Message": "boom"}
    mgr, _ = image_manager(ImageConfigResponse={"Error": error})
    assert mgr.get("demo").ImageConfig is None


def test_update_sends_only_set_image_members() -> None:
    mgr, client = image_manager()
    fn = mgr.get("demo")
    fn.ImageConfig = LambdaImageConfig(Command=["b.h"])
    mgr.update(fn)
    sent = client.update_function_configuration.call_args.kwargs
    assert sent["ImageConfig"] == {"Command": ["b.h"]}
    assert "ImageConfigResponse" not in sent


def test_update_round_trips_read_image_config() -> None:
    mgr, client = image_manager(ImageConfigResponse={"ImageConfig": IMAGE_CONFIG})
    mgr.update(mgr.get("demo"))
    sent = client.update_function_configuration.call_args.kwargs
    assert sent["ImageConfig"] == IMAGE_CONFIG
    assert "ImageConfigResponse" not in sent


def test_empty_command_is_sent_and_none_is_not() -> None:
    mgr, client = image_manager()
    fn = mgr.get("demo")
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
    fn = mgr.get("demo")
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
    fetched = mgr.get("img")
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
