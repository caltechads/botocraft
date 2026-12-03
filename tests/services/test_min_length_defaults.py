"""
Cross-service guard: optional ``min >= 1`` list/map members default to None.

Botocore rejects an empty value for a list or map member whose shape has
``min >= 1``.  For every generated ``Boto3Model`` whose botocore shape is
reachable from an operation input, such members must default to ``None`` so
an unset member is dropped by ``model_dump(exclude_none=True)`` instead of
being sent as ``[]``/``{}``.
"""

from __future__ import annotations

import importlib
import inspect
import warnings
from dataclasses import dataclass, field
from typing import Any

import botocore.model
import pytest

from botocraft.services.abstract import Boto3Model
from botocraft.sync.models import BotocraftInterface
from botocraft.sync.service import ServiceGenerator


def _min(shape: botocore.model.Shape) -> int:
    return int(shape.metadata.get("min", 0) or 0)


def _is_container(shape: botocore.model.Shape) -> bool:
    return isinstance(shape, (botocore.model.ListShape, botocore.model.MapShape))


def _has_none_default(info: Any) -> bool:
    return info.default is None and info.default_factory is None


@dataclass
class GuardResult:
    """Outcome of walking every generated service module."""

    #: Total ``Boto3Model`` classes inspected.
    total: int = 0
    #: ``service.Class`` names that could not be mapped to a botocore shape.
    unresolved: list[str] = field(default_factory=list)
    #: ``service.Class.field`` names on unresolved classes that look like a
    #: ``min >= 1`` member and do not default to None.
    unresolved_min1: list[str] = field(default_factory=list)
    #: ``service.Class.field`` names that violate the rule.
    violations: list[str] = field(default_factory=list)
    #: Number of ``min >= 1`` members checked on resolved classes.
    checked: int = 0
    #: ``service.Class.field`` names exempt from the rule because the field
    #: is required, readonly, or has a ``default``/``python_type`` override in
    #: the botocraft model definition (mirrors the generator's exemptions).
    exempt: list[str] = field(default_factory=list)


def _is_exempt(info: Any, override: Any) -> bool:
    if info.is_required() or info.frozen:
        return True
    return override is not None and (
        override.readonly
        or override.required
        or override.default is not None
        or override.python_type is not None
    )


class MinLengthGuard:
    """
    Walk every generated service module and check each optional ``min >= 1``
    list/map member on an input-reachable shape against its field default.
    """

    def __init__(self) -> None:
        self.interface = BotocraftInterface()
        self.interface.load()
        self.result = GuardResult()

    def run(self) -> GuardResult:
        for service_name, service_def in self.interface.services.items():
            ServiceCheck(service_name, service_def, self.result).run()
        return self.result


class ServiceCheck:
    """Check the generated ``Boto3Model`` classes of one service."""

    def __init__(
        self, service_name: str, service_def: Any, result: GuardResult
    ) -> None:
        self.service_name = service_name
        self.service_def = service_def
        self.result = result
        model_generator = ServiceGenerator(service_def).model_generator
        self.service_model = model_generator.service_model
        self.reachable = model_generator.input_reachable_shape_names()
        self.shape_names = set(self.service_model.shape_names)
        self.alternate = {
            model.alternate_name: name
            for name, model in service_def.models.items()
            if model.alternate_name
        }
        self.min1_member_names = self._min1_member_names()

    def _min1_member_names(self) -> set[str]:
        """Names of optional min>=1 containers on input-reachable structures."""
        names: set[str] = set()
        for name in self.reachable:
            shape = self.service_model.shape_for(name)
            if not isinstance(shape, botocore.model.StructureShape):
                continue
            required = set(shape.required_members)
            names.update(
                member_name
                for member_name, member in shape.members.items()
                if member_name not in required
                and _is_container(member)
                and _min(member) >= 1
            )
        return names

    def _classes(self) -> list[tuple[str, type[Boto3Model]]]:
        module = importlib.import_module(
            f"botocraft.services.{self.service_def.safe_service_name}"
        )
        return [
            (name, cls)
            for name, cls in vars(module).items()
            if inspect.isclass(cls)
            and issubclass(cls, Boto3Model)
            and cls.__module__ == module.__name__
        ]

    def run(self) -> None:
        for class_name, cls in self._classes():
            self.result.total += 1
            shape_name = self.alternate.get(class_name) or (
                class_name if class_name in self.shape_names else None
            )
            if shape_name is None:
                self._check_unresolved(class_name, cls)
            elif shape_name in self.reachable:
                self._check_resolved(class_name, cls, shape_name)

    def _check_unresolved(self, class_name: str, cls: type[Boto3Model]) -> None:
        self.result.unresolved.append(f"{self.service_name}.{class_name}")
        for attr, info in cls.model_fields.items():
            if (info.alias or attr) in self.min1_member_names and not (
                _has_none_default(info)
            ):
                self.result.unresolved_min1.append(
                    f"{self.service_name}.{class_name}.{attr}"
                )

    def _check_resolved(
        self, class_name: str, cls: type[Boto3Model], shape_name: str
    ) -> None:
        shape = self.service_model.shape_for(shape_name)
        if not isinstance(shape, botocore.model.StructureShape):
            return
        required = set(shape.required_members)
        model_def = self.service_def.models.get(shape_name)
        overrides = model_def.fields if model_def is not None else {}
        by_botocore_name = {
            (info.alias or attr): (attr, info)
            for attr, info in cls.model_fields.items()
        }
        for member_name, member in shape.members.items():
            if (
                member_name in required
                or not _is_container(member)
                or _min(member) < 1
                or member_name not in by_botocore_name
            ):
                continue
            attr, info = by_botocore_name[member_name]
            label = f"{self.service_name}.{class_name}.{attr}"
            if _is_exempt(info, overrides.get(member_name)):
                self.result.exempt.append(label)
                continue
            self.result.checked += 1
            if not _has_none_default(info):
                self.result.violations.append(label)


@pytest.fixture(scope="module")
def guard_result() -> GuardResult:
    return MinLengthGuard().run()


def test_no_generated_model_has_empty_default_on_min1_member(
    guard_result: GuardResult,
) -> None:
    warnings.warn(
        f"min-length guard: {guard_result.total} classes, "
        f"{guard_result.checked} min>=1 members checked, "
        f"{len(guard_result.exempt)} exempt {guard_result.exempt}, "
        f"{len(guard_result.unresolved)} unresolved classes: "
        f"{guard_result.unresolved}",
        stacklevel=1,
    )
    assert guard_result.checked > 0
    assert not guard_result.violations, (
        "optional min>=1 list/map members on input-reachable shapes must "
        f"default to None: {guard_result.violations}"
    )


def test_unresolved_classes_have_no_min1_members(guard_result: GuardResult) -> None:
    assert not guard_result.unresolved_min1, (
        f"{len(guard_result.unresolved)} classes could not be resolved to a "
        "botocore shape, and these fields match min>=1 member names without a "
        f"None default: {guard_result.unresolved_min1}"
    )
