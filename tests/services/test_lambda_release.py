"""Offline tests for the Lambda release surface (code, versions, aliases, waiters)."""

import json
from collections.abc import Iterator
from typing import Any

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
