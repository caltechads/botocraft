"""Tests for ``ServiceDefinition.safe_service_name``."""

from __future__ import annotations

import pytest

from botocraft.sync.models import ServiceDefinition


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("ec2", "ec2"),
        ("application-autoscaling", "application_autoscaling"),
        ("lambda", "lambda_"),
    ],
)
def test_safe_service_name(name: str, expected: str) -> None:
    service = ServiceDefinition.model_construct(name=name)
    assert service.safe_service_name == expected
