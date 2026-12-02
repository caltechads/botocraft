from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from unittest.mock import MagicMock

from botocraft.services.inspector2 import (
    CoverageFilterCriteria,
    CoverageStringFilter,
    CoveredResource,
    CoveredResourceManager,
)


class FakePaginator:
    def __init__(self, pages: list[dict[str, Any]]) -> None:
        self.pages = pages
        self.calls: list[dict[str, Any]] = []

    def paginate(self, **kwargs: Any) -> list[dict[str, Any]]:
        self.calls.append(kwargs)
        return self.pages


def make_manager(pages: list[dict[str, Any]]) -> tuple[CoveredResourceManager, Any]:
    paginator = FakePaginator(pages)
    client = MagicMock()
    client.get_paginator.return_value = paginator
    manager = CoveredResourceManager.__new__(CoveredResourceManager)
    manager.client = client
    manager.session = MagicMock()
    return manager, paginator


def image_entry(
    image_id: str, *, code: str, reason: str | None = None
) -> dict[str, Any]:
    return {
        "resourceType": "AWS_ECR_CONTAINER_IMAGE",
        "resourceId": image_id,
        "accountId": "123456789012",
        "scanType": "PACKAGE",
        "scanStatus": {"statusCode": code, "reason": reason},
        "resourceMetadata": {
            "ecrImage": {
                "tags": ["v1"],
                "imagePulledAt": datetime(2026, 1, 1, tzinfo=timezone.utc),
            }
        },
    }


def test_list_paginates_and_flattens() -> None:
    repo = {
        "resourceType": "AWS_ECR_REPOSITORY",
        "resourceId": "myrepo",
        "accountId": "123456789012",
        "scanType": "PACKAGE",
        "scanStatus": {"statusCode": "ACTIVE", "reason": "SUCCESSFUL"},
        "resourceMetadata": {
            "ecrRepository": {"name": "myrepo", "scanFrequency": "CONTINUOUS_SCAN"}
        },
    }
    manager, paginator = make_manager(
        [
            {"coveredResources": [repo], "ResponseMetadata": {}},
            {
                "coveredResources": [
                    image_entry("sha256:a", code="ACTIVE", reason="SUCCESSFUL")
                ],
                "ResponseMetadata": {},
            },
        ]
    )
    results = list(manager.list())
    assert [r.resourceType for r in results] == [
        "AWS_ECR_REPOSITORY",
        "AWS_ECR_CONTAINER_IMAGE",
    ]
    meta = results[0].resourceMetadata
    assert meta is not None
    assert meta.ecrRepository is not None
    assert meta.ecrRepository.name == "myrepo"
    assert paginator.calls == [{}]


def test_inactive_image_with_reason_and_filters() -> None:
    manager, paginator = make_manager(
        [
            {
                "coveredResources": [
                    image_entry(
                        "sha256:b", code="INACTIVE", reason="IMAGE_SIZE_EXCEEDED"
                    )
                ],
                "ResponseMetadata": {},
            }
        ]
    )
    criteria = CoverageFilterCriteria(
        ecrRepositoryName=[CoverageStringFilter(comparison="EQUALS", value="myrepo")],
        ecrImageTags=[CoverageStringFilter(comparison="EQUALS", value="v1")],
    )
    (entry,) = list(manager.list(filterCriteria=criteria))
    assert isinstance(entry, CoveredResource)
    assert entry.scanStatus is not None
    assert entry.scanStatus.statusCode == "INACTIVE"
    assert entry.scanStatus.reason == "IMAGE_SIZE_EXCEEDED"
    assert entry.resourceMetadata is not None
    assert entry.resourceMetadata.ecrImage is not None
    assert entry.resourceMetadata.ecrImage.Tags == ["v1"]
    sent = paginator.calls[0]["filterCriteria"]
    assert sent["ecrRepositoryName"] == [{"comparison": "EQUALS", "value": "myrepo"}]
    assert sent["ecrImageTags"] == [{"comparison": "EQUALS", "value": "v1"}]


def test_list_statistics_autopages_groups() -> None:
    manager, paginator = make_manager(
        [
            {
                "totalCounts": 3,
                "countsByGroup": [{"count": 2, "groupKey": "SCAN_STATUS_CODE"}],
                "ResponseMetadata": {},
            },
            {
                "totalCounts": 3,
                "countsByGroup": [{"count": 1, "groupKey": "SCAN_STATUS_CODE"}],
                "ResponseMetadata": {},
            },
        ]
    )
    criteria = CoverageFilterCriteria(
        ecrRepositoryName=[CoverageStringFilter(comparison="EQUALS", value="myrepo")]
    )
    result = manager.list_statistics(
        filterCriteria=criteria, groupBy="SCAN_STATUS_CODE"
    )
    assert [c.count for c in result] == [2, 1]
    assert paginator.calls[0]["groupBy"] == "SCAN_STATUS_CODE"
    assert paginator.calls[0]["filterCriteria"]["ecrRepositoryName"] == [
        {"comparison": "EQUALS", "value": "myrepo"}
    ]


def test_total_count_without_grouping() -> None:
    manager, _ = make_manager([])
    manager.client.list_coverage_statistics.return_value = {"totalCounts": 7}
    assert manager.total_count() == 7
    manager.client.list_coverage_statistics.assert_called_once_with()
