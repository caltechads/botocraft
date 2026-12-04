"""Tests for the generated ``botocraft.services.ecr`` models."""

import pytest

from botocraft.services import ecr


def test_image_tag_mutability_exclusion_filters_defaults_to_none() -> None:
    field = ecr.Repository.model_fields["imageTagMutabilityExclusionFilters"]
    assert field.default_factory is None
    assert field.get_default() is None


@pytest.mark.parametrize(
    "name",
    [
        "EcrAwsEcrContainerImageDetails",
        "EcrCvssScore",
        "EcrCvssScoreAdjustment",
        "EcrCvssScoreDetails",
        "EcrPackageVulnerabilityDetails",
        "EcrRecommendation",
        "EcrRemediation",
        "EcrResourceDetails",
        "EcrVulnerablePackage",
    ],
)
def test_finding_models_are_defined_in_ecr(name: str) -> None:
    cls = getattr(ecr, name)
    assert cls.__module__ == "botocraft.services.ecr"


def test_finding_fields_use_ecr_models() -> None:
    finding = ecr.EnhancedImageScanFinding(
        remediation={"recommendation": {"text": "upgrade"}},
    )
    assert isinstance(finding.remediation, ecr.EcrRemediation)
    assert finding.remediation.recommendation.text == "upgrade"
