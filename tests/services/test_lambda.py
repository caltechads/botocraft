from __future__ import annotations

from typing import Any
from unittest.mock import MagicMock

from botocore.exceptions import ClientError

from botocraft.services.abstract import PrimaryBoto3ModelQuerySet
from botocraft.services.common import Tag
from botocraft.services.lambda_ import (
    FunctionCode,
    LambdaEventSourceMapping,
    LambdaEventSourceMappingManager,
    LambdaFunction,
    LambdaFunctionManager,
    LambdaGetFunctionResponse,
)

FUNCTION_ARN = "arn:aws:lambda:us-east-1:123456789012:function:demo"
ESM_ARN = "arn:aws:lambda:us-east-1:123456789012:event-source-mapping:abc"


def make_manager(cls: type, client: MagicMock) -> Any:
    manager = cls.__new__(cls)
    manager.client = client
    manager.session = None
    return manager


def function_payload() -> dict[str, Any]:
    """A ``GetFunctionConfiguration`` response including response-only members."""
    return {
        "FunctionName": "demo",
        "FunctionArn": FUNCTION_ARN,
        "Runtime": "python3.13",
        "Role": "arn:aws:iam::123456789012:role/demo",
        "Handler": "app.handler",
        "VpcConfig": {
            "SubnetIds": ["subnet-1"],
            "SecurityGroupIds": ["sg-1"],
            "VpcId": "vpc-1",
        },
        "Environment": {"Variables": {"A": "b"}, "Error": None},
        "Layers": [{"Arn": "arn:aws:lambda:us-east-1:1:layer:x:1", "CodeSize": 10}],
        "SnapStart": {"ApplyOn": "None", "OptimizationStatus": "Off"},
    }


IMAGE_URI = "123456789012.dkr.ecr.us-east-1.amazonaws.com/demo:latest"
RESOLVED_IMAGE_URI = "123456789012.dkr.ecr.us-east-1.amazonaws.com/demo@sha256:abc"


def get_function_payload() -> dict[str, Any]:
    """A ``GetFunction`` response: the whole body, not just the configuration."""
    return {
        "Configuration": function_payload(),
        "Code": {
            "RepositoryType": "ECR",
            "ImageUri": IMAGE_URI,
            "ResolvedImageUri": RESOLVED_IMAGE_URI,
            "Location": "https://example.invalid/presigned.zip",
        },
        "Tags": {"team": "ads"},
        "Concurrency": {"ReservedConcurrentExecutions": 5},
        "ResponseMetadata": {"HTTPStatusCode": 200},
    }


def test_get_calls_get_function_and_passes_qualifier() -> None:
    client = MagicMock()
    client.get_function.return_value = get_function_payload()
    make_manager(LambdaFunctionManager, client).get("demo", Qualifier="1")
    client.get_function.assert_called_once_with(FunctionName="demo", Qualifier="1")
    client.get_function_configuration.assert_not_called()


def test_get_omits_qualifier_when_unset() -> None:
    client = MagicMock()
    client.get_function.return_value = get_function_payload()
    make_manager(LambdaFunctionManager, client).get("demo")
    client.get_function.assert_called_once_with(FunctionName="demo")


def test_get_returns_whole_body_with_configuration_as_lambda_function() -> None:
    client = MagicMock()
    client.get_function.return_value = get_function_payload()
    session = object()
    manager = make_manager(LambdaFunctionManager, client)
    manager.session = session
    got = manager.get("demo")
    assert isinstance(got, LambdaGetFunctionResponse)
    assert isinstance(got.Configuration, LambdaFunction)
    assert got.Configuration.FunctionName == "demo"
    assert got.Configuration.FunctionArn == FUNCTION_ARN
    assert got.Configuration.Runtime == "python3.13"
    assert got.Configuration.Handler == "app.handler"
    # Sessionized, so the waiters on the model can reach AWS.
    assert got.Configuration.session is session
    assert got.Concurrency is not None
    assert got.Concurrency.ReservedConcurrentExecutions == 5


def test_get_returns_code_image_uris() -> None:
    client = MagicMock()
    client.get_function.return_value = get_function_payload()
    got = make_manager(LambdaFunctionManager, client).get("demo")
    assert got.Code is not None
    assert got.Code.ImageUri == IMAGE_URI
    assert got.Code.ResolvedImageUri == RESOLVED_IMAGE_URI
    assert got.Code.RepositoryType == "ECR"


def test_get_keeps_api_tag_map_and_does_not_list_or_copy_tags() -> None:
    client = MagicMock()
    client.get_function.return_value = get_function_payload()
    got = make_manager(LambdaFunctionManager, client).get("demo")
    assert got.Tags == {"team": "ads"}
    client.list_tags.assert_not_called()
    # Configuration.Tags is the list[Tag] field, filled only by
    # get_function_configuration; it is not a copy of the API's map.
    assert not got.Configuration.Tags


def test_get_tolerates_tags_error() -> None:
    # Without lambda:ListTags the API still returns the rest of the body.
    body = get_function_payload()
    del body["Tags"]
    body["TagsError"] = {"ErrorCode": "AccessDeniedException", "Message": "denied"}
    client = MagicMock()
    client.get_function.return_value = body
    got = make_manager(LambdaFunctionManager, client).get("demo")
    assert got.TagsError is not None
    assert got.TagsError.ErrorCode == "AccessDeniedException"
    assert got.Configuration.FunctionName == "demo"
    assert got.Code.ImageUri == IMAGE_URI


def test_get_function_configuration_calls_get_function_configuration() -> None:
    client = MagicMock()
    client.get_function_configuration.return_value = function_payload()
    client.list_tags.return_value = {"Tags": {}}
    fn = make_manager(LambdaFunctionManager, client).get_function_configuration(
        "demo", Qualifier="1"
    )
    client.get_function_configuration.assert_called_once_with(
        FunctionName="demo", Qualifier="1"
    )
    client.get_function.assert_not_called()
    assert isinstance(fn, LambdaFunction)


def test_get_function_configuration_hydrates_tags() -> None:
    client = MagicMock()
    client.get_function_configuration.return_value = function_payload()
    client.list_tags.return_value = {"Tags": {"team": "ads"}}
    fn = make_manager(LambdaFunctionManager, client).get_function_configuration("demo")
    client.list_tags.assert_called_once_with(Resource=FUNCTION_ARN)
    assert fn is not None
    assert fn.Tags == [Tag(Key="team", Value="ads")]


class QualifiedArnRejectingClient:
    """A Lambda client whose ``list_tags`` rejects qualified function ARNs like AWS."""

    def __init__(self, function_arn: str) -> None:
        self.function_arn = function_arn
        self.list_tags_resources: list[str] = []

    def get_function_configuration(self, **kwargs: Any) -> dict[str, Any]:
        return {
            **function_payload(),
            "FunctionArn": self.function_arn,
            "Version": kwargs.get("Qualifier", "$LATEST"),
        }

    def list_tags(self, Resource: str) -> dict[str, Any]:  # noqa: N803
        self.list_tags_resources.append(Resource)
        if len(Resource.split(":")) > len(FUNCTION_ARN.split(":")):
            raise ClientError(
                {
                    "Error": {
                        "Code": "InvalidParameterValueException",
                        "Message": (
                            "Tags on function aliases and versions are not "
                            "supported. Please specify a function ARN"
                        ),
                    }
                },
                "ListTags",
            )
        return {"Tags": {"team": "ads"}}


def test_get_function_configuration_with_qualifier_hydrates_tags_from_unqualified_arn() -> (
    None
):
    client = QualifiedArnRejectingClient(f"{FUNCTION_ARN}:1")
    fn = make_manager(LambdaFunctionManager, client).get_function_configuration(
        "demo", Qualifier="1"
    )
    assert fn is not None
    assert fn.FunctionArn == f"{FUNCTION_ARN}:1"
    assert client.list_tags_resources == [FUNCTION_ARN]
    assert fn.Tags == [Tag(Key="team", Value="ads")]


def test_update_sends_only_request_shaped_members() -> None:
    client = MagicMock()
    client.get_function_configuration.return_value = function_payload()
    client.list_tags.return_value = {"Tags": {}}
    client.update_function_configuration.return_value = function_payload()
    manager = make_manager(LambdaFunctionManager, client)
    fn = manager.get_function_configuration("demo")
    fn.Timeout = 30
    manager.update(fn)
    sent = client.update_function_configuration.call_args.kwargs
    assert sent["Timeout"] == 30
    assert sent["Layers"] == ["arn:aws:lambda:us-east-1:1:layer:x:1"]
    assert "VpcId" not in sent["VpcConfig"]
    assert "Error" not in sent["Environment"]
    assert "OptimizationStatus" not in sent["SnapStart"]


def test_create_applies_tags_with_tag_resource() -> None:
    client = MagicMock()
    client.create_function.return_value = function_payload()
    manager = make_manager(LambdaFunctionManager, client)
    model = LambdaFunction(
        FunctionName="demo",
        Role="arn:aws:iam::123456789012:role/demo",
        Tags=[Tag(Key="team", Value="ads")],
    )
    manager.create(model, Code=FunctionCode(ZipFile=b"x"))
    assert "Tags" not in client.create_function.call_args.kwargs
    client.tag_resource.assert_called_once_with(
        Resource=FUNCTION_ARN, Tags={"team": "ads"}
    )


def test_create_without_tags_skips_tag_resource() -> None:
    client = MagicMock()
    client.create_function.return_value = function_payload()
    manager = make_manager(LambdaFunctionManager, client)
    model = LambdaFunction(FunctionName="demo", Role="arn:aws:iam::1:role/demo")
    manager.create(model, Code=FunctionCode(ZipFile=b"x"))
    client.tag_resource.assert_not_called()


def test_list_hydrates_tags_per_function() -> None:
    client = MagicMock()
    paginator = MagicMock()
    paginator.paginate.return_value = [{"Functions": [function_payload()]}]
    client.get_paginator.return_value = paginator
    client.list_tags.return_value = {"Tags": {"k": "v"}}
    result = make_manager(LambdaFunctionManager, client).list()
    assert isinstance(result, PrimaryBoto3ModelQuerySet)
    assert result[0].Tags == [Tag(Key="k", Value="v")]


def test_event_source_mapping_get_and_delete() -> None:
    client = MagicMock()
    payload = {
        "UUID": "abc",
        "EventSourceMappingArn": ESM_ARN,
        "FunctionArn": FUNCTION_ARN,
        "BatchSize": 10,
    }
    client.get_event_source_mapping.return_value = payload
    client.list_tags.return_value = {"Tags": {"k": "v"}}
    manager = make_manager(LambdaEventSourceMappingManager, client)
    mapping = manager.get("abc")
    assert isinstance(mapping, LambdaEventSourceMapping)
    assert mapping.Tags == [Tag(Key="k", Value="v")]
    client.list_tags.assert_called_once_with(Resource=ESM_ARN)
    manager.delete("abc")
    client.delete_event_source_mapping.assert_called_once_with(UUID="abc")


def test_function_parses_reason_codes_missing_from_botocore() -> None:
    """
    AWS returns enum values botocore's model does not list.

    ``update_function_configuration`` during a VPC update returns
    ``LastUpdateStatusReasonCode='Creating'``, which botocore only lists under
    ``StateReasonCode``.
    """
    payload = {
        **function_payload(),
        "State": "Pending",
        "StateReasonCode": "SomeFutureReasonCode",
        "LastUpdateStatus": "InProgress",
        "LastUpdateStatusReasonCode": "Creating",
        "Runtime": "python9.99",
    }
    function = LambdaFunction(**payload)
    assert function.LastUpdateStatusReasonCode == "Creating"
    assert function.State == "Pending"
    assert function.StateReasonCode == "SomeFutureReasonCode"
    assert function.Runtime == "python9.99"
