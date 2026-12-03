"""
Route53 alias record sets must not send ``ResourceRecords: []``.

``ResourceRecords`` has ``min: 1`` in botocore and is frozen (readonly) on
:py:class:`Route53ResourceRecordSet`, yet it is serialized into a
``ChangeBatch``.  The ``Stubber`` test runs the real botocore parameter
validation; no AWS is contacted and ``serialize`` is not mocked.
"""

from collections.abc import Iterator
from typing import Any
from unittest.mock import MagicMock

import boto3
import pytest
from botocore.stub import Stubber

from botocraft.services.route53 import (
    Change,
    ChangeBatch,
    Route53AliasTarget,
    Route53ResourceRecordSet,
    Route53ResourceRecordSetManager,
)

ZONE_ID = "Z0000000EXAMPLE"


def _alias_record() -> Route53ResourceRecordSet:
    return Route53ResourceRecordSet(
        Name="www.example.com.",
        Type="A",
        AliasTarget=Route53AliasTarget(
            HostedZoneId="Z2FDTNDATAQYW2",
            DNSName="d111111abcdef8.cloudfront.net.",
            EvaluateTargetHealth=False,
        ),
    )


def test_resource_records_defaults_to_none() -> None:
    record = _alias_record()
    assert record.ResourceRecords is None
    assert "ResourceRecords" not in record.model_dump(exclude_none=True)


@pytest.fixture
def stubbed() -> Iterator[tuple[Any, Stubber]]:
    client = boto3.client(
        "route53",
        region_name="us-east-1",
        aws_access_key_id="x",
        aws_secret_access_key="x",  # noqa: S106
    )
    with Stubber(client) as stubber:
        yield client, stubber
    stubber.assert_no_pending_responses()


@pytest.fixture
def manager(stubbed: tuple[Any, Stubber]) -> Route53ResourceRecordSetManager:
    manager = Route53ResourceRecordSetManager.__new__(Route53ResourceRecordSetManager)
    manager.client = stubbed[0]
    manager.session = MagicMock()
    return manager


def test_alias_change_passes_botocore_validation(
    stubbed: tuple[Any, Stubber], manager: Route53ResourceRecordSetManager
) -> None:
    _, stubber = stubbed
    stubber.add_response(
        "change_resource_record_sets",
        {
            "ChangeInfo": {
                "Id": "/change/C0000000EXAMPLE",
                "Status": "PENDING",
                "SubmittedAt": "2026-01-01T00:00:00Z",
            }
        },
        expected_params={
            "HostedZoneId": ZONE_ID,
            "ChangeBatch": {
                "Changes": [
                    {
                        "Action": "UPSERT",
                        "ResourceRecordSet": {
                            "Name": "www.example.com.",
                            "Type": "A",
                            "AliasTarget": {
                                "HostedZoneId": "Z2FDTNDATAQYW2",
                                "DNSName": "d111111abcdef8.cloudfront.net.",
                                "EvaluateTargetHealth": False,
                            },
                        },
                    }
                ]
            },
        },
    )
    info = manager.change(
        HostedZoneId=ZONE_ID,
        ChangeBatch=ChangeBatch(
            Changes=[Change(Action="UPSERT", ResourceRecordSet=_alias_record())]
        ),
    )
    assert info.Status == "PENDING"
