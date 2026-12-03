"""
Inspector2 filter-criteria models omit unset list members.

Botocore rejects an empty list for the ``min: 1`` filter-list members on
``CoverageFilterCriteria`` and ``FilterCriteria``, so unset members must
default to ``None`` and be dropped by ``model_dump(exclude_none=True)``.
The ``Stubber`` tests run the real botocore parameter validation; no AWS is
contacted and ``serialize`` is not mocked.
"""

from __future__ import annotations

import inspect
from typing import TYPE_CHECKING, Any
from unittest.mock import MagicMock

import boto3
import pytest
from botocore.exceptions import ParamValidationError
from botocore.stub import Stubber

from botocraft.services import inspector2
from botocraft.services.abstract import Boto3Model
from botocraft.services.inspector2 import (
    CoverageFilterCriteria,
    CoverageStringFilter,
    CoveredResourceManager,
    FilterCriteria,
    FindingManager,
    ListFindingsResponse,
    StringFilter,
)

if TYPE_CHECKING:
    from collections.abc import Iterator

# ---------------------------------------------------------------------------
# Model dumps
# ---------------------------------------------------------------------------


def test_coverage_filter_criteria_dumps_only_set_fields() -> None:
    criteria = CoverageFilterCriteria(
        ecrRepositoryName=[CoverageStringFilter(comparison="EQUALS", value="x")]
    )
    assert criteria.model_dump(exclude_none=True) == {
        "ecrRepositoryName": [{"comparison": "EQUALS", "value": "x"}]
    }


def test_filter_criteria_dumps_only_set_fields() -> None:
    criteria = FilterCriteria(
        ecrImageHash=[StringFilter(comparison="EQUALS", value="sha256:abc")],
        findingStatus=[StringFilter(comparison="EQUALS", value="ACTIVE")],
    )
    assert criteria.model_dump(exclude_none=True) == {
        "ecrImageHash": [{"comparison": "EQUALS", "value": "sha256:abc"}],
        "findingStatus": [{"comparison": "EQUALS", "value": "ACTIVE"}],
    }


def test_unset_members_are_none() -> None:
    assert FilterCriteria().ecrImageHash is None


def test_parsed_response_dumps_only_present_members() -> None:
    criteria = FilterCriteria.model_validate(
        {"ecrImageHash": [{"comparison": "EQUALS", "value": "x"}]}
    )
    assert criteria.model_dump(exclude_none=True) == {
        "ecrImageHash": [{"comparison": "EQUALS", "value": "x"}]
    }


def test_explicit_empty_list_is_preserved(finding_manager: FindingManager) -> None:
    assert finding_manager.serialize(FilterCriteria(ecrImageHash=[])) == {
        "ecrImageHash": []
    }


def _filter_criteria_classes() -> list[type[Boto3Model]]:
    return sorted(
        (
            obj
            for name, obj in vars(inspector2).items()
            if inspect.isclass(obj)
            and issubclass(obj, Boto3Model)
            and obj.__module__ == inspector2.__name__
            and name.endswith("FilterCriteria")
        ),
        key=lambda cls: cls.__name__,
    )


def _empty_container_paths(value: Any, path: str) -> list[str]:
    if isinstance(value, (list, dict)) and not value:
        return [path]
    found: list[str] = []
    if isinstance(value, dict):
        for key, item in value.items():
            found.extend(_empty_container_paths(item, f"{path}.{key}"))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            found.extend(_empty_container_paths(item, f"{path}[{index}]"))
    return found


FILTER_CRITERIA_CLASSES = _filter_criteria_classes()


def test_filter_criteria_classes_found() -> None:
    names = {cls.__name__ for cls in FILTER_CRITERIA_CLASSES}
    assert {"CoverageFilterCriteria", "FilterCriteria"} <= names


@pytest.mark.parametrize("cls", FILTER_CRITERIA_CLASSES, ids=lambda cls: cls.__name__)
def test_guard_no_empty_containers_in_default_dump(cls: type[Boto3Model]) -> None:
    dumped = cls.model_construct().model_dump(exclude_none=True)
    paths = [
        p
        for key, value in dumped.items()
        for p in _empty_container_paths(value, f"{cls.__name__}.{key}")
    ]
    assert not paths, f"empty containers in default dump: {paths}"


def test_response_models_keep_empty_list_default() -> None:
    # ListFindingsResponse.findings is FindingList (no min), output-only.
    assert ListFindingsResponse().findings == []


# ---------------------------------------------------------------------------
# Botocore validation via Stubber
# ---------------------------------------------------------------------------


@pytest.fixture
def stubbed() -> Iterator[tuple[Any, Stubber]]:
    client = boto3.client(
        "inspector2",
        region_name="us-east-1",
        aws_access_key_id="x",
        aws_secret_access_key="x",  # noqa: S106
    )
    with Stubber(client) as stubber:
        yield client, stubber
    stubber.assert_no_pending_responses()


@pytest.fixture
def coverage_manager(stubbed: tuple[Any, Stubber]) -> CoveredResourceManager:
    manager = CoveredResourceManager.__new__(CoveredResourceManager)
    manager.client = stubbed[0]
    manager.session = MagicMock()
    return manager


@pytest.fixture
def finding_manager(stubbed: tuple[Any, Stubber]) -> FindingManager:
    manager = FindingManager.__new__(FindingManager)
    manager.client = stubbed[0]
    manager.session = MagicMock()
    return manager


def test_coverage_list_passes_botocore_validation(
    stubbed: tuple[Any, Stubber], coverage_manager: CoveredResourceManager
) -> None:
    _, stubber = stubbed
    stubber.add_response(
        "list_coverage",
        {"coveredResources": []},
        expected_params={
            "filterCriteria": {
                "ecrRepositoryName": [{"comparison": "EQUALS", "value": "x"}],
                "resourceType": [
                    {"comparison": "EQUALS", "value": "AWS_ECR_CONTAINER_IMAGE"}
                ],
            }
        },
    )
    results = coverage_manager.list(
        filterCriteria=CoverageFilterCriteria(
            ecrRepositoryName=[CoverageStringFilter(comparison="EQUALS", value="x")],
            resourceType=[
                CoverageStringFilter(
                    comparison="EQUALS", value="AWS_ECR_CONTAINER_IMAGE"
                )
            ],
        )
    )
    assert list(results) == []


def test_finding_list_passes_botocore_validation(
    stubbed: tuple[Any, Stubber], finding_manager: FindingManager
) -> None:
    _, stubber = stubbed
    stubber.add_response(
        "list_findings",
        {"findings": []},
        expected_params={
            "filterCriteria": {
                "ecrImageHash": [{"comparison": "EQUALS", "value": "sha256:abc"}],
                "findingStatus": [{"comparison": "EQUALS", "value": "ACTIVE"}],
            }
        },
    )
    results = finding_manager.list(
        filterCriteria=FilterCriteria(
            ecrImageHash=[StringFilter(comparison="EQUALS", value="sha256:abc")],
            findingStatus=[StringFilter(comparison="EQUALS", value="ACTIVE")],
        )
    )
    assert list(results) == []


def test_harness_rejects_empty_list(stubbed: tuple[Any, Stubber]) -> None:
    client, stubber = stubbed
    stubber.add_response("list_coverage", {"coveredResources": []})
    with pytest.raises(ParamValidationError):
        client.list_coverage(filterCriteria={"ecrRepositoryName": []})
    # Validation fails before the queued response is consumed; drain it so
    # the fixture's pending-response check passes.
    client.list_coverage()


def test_no_filter_criteria_sends_no_key(
    stubbed: tuple[Any, Stubber], coverage_manager: CoveredResourceManager
) -> None:
    _, stubber = stubbed
    stubber.add_response("list_coverage", {"coveredResources": []}, expected_params={})
    assert list(coverage_manager.list(filterCriteria=None)) == []
