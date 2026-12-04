"""Offline tests for the Lambda release surface (code, versions, aliases, waiters)."""

import json
from collections.abc import Iterator
from typing import Any
from unittest.mock import MagicMock

import boto3
import pytest
from moto import mock_aws

from botocraft.services.lambda_ import (
    FunctionCode,
    LambdaFunction,
    LambdaFunctionManager,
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
        Architectures=["x86_64"],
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


@pytest.mark.xfail(strict=True, reason="version guard added in Task 3")
def test_publish_version_result_cannot_delete(published: LambdaFunction) -> None:
    with pytest.raises(ValueError):  # noqa: PT011
        published.delete()


@pytest.mark.usefixtures("image_function")
def test_update_and_publish_in_moto(manager: Any):
    mgr = manager(LambdaFunctionManager)
    mgr.update_code("demo", IMAGE_URI)
    version = mgr.publish_version("demo")
    assert version.Version == "1"
