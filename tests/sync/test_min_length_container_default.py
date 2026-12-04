from types import SimpleNamespace
from typing import Any

import botocore.model

from botocraft.sync.docstring import DocumentationFormatter
from botocraft.sync.models import ModelAttributeDefinition
from botocraft.sync.service import BotocoreFieldsFormatter, ModelGenerator


def _service_model(shapes: dict[str, Any]) -> botocore.model.ServiceModel:
    """
    Build a tiny botocore service model with one input operation
    (``PutThing`` taking ``PutThingRequest``) and one output-only shape.
    """
    base_shapes: dict[str, Any] = {
        "PutThingRequest": {
            "type": "structure",
            "members": {"criteria": {"shape": "Criteria"}},
        },
        "PutThingResponse": {
            "type": "structure",
            "members": {"report": {"shape": "Report"}},
        },
        "Criteria": {
            "type": "structure",
            "required": ["mandatory"],
            "members": {
                "names": {"shape": "NameList"},
                "tags": {"shape": "TagMap"},
                "loose": {"shape": "LooseList"},
                "mandatory": {"shape": "NameList"},
            },
        },
        "Report": {
            "type": "structure",
            "members": {"names": {"shape": "NameList"}},
        },
        "NameList": {"type": "list", "member": {"shape": "Str"}, "min": 1},
        "LooseList": {"type": "list", "member": {"shape": "Str"}},
        "TagMap": {
            "type": "map",
            "key": {"shape": "Str"},
            "value": {"shape": "Str"},
            "min": 1,
        },
        "Str": {"type": "string"},
    }
    base_shapes.update(shapes)
    return botocore.model.ServiceModel(
        {
            "metadata": {
                "protocol": "json",
                "serviceId": "Thing",
                "endpointPrefix": "thing",
            },
            "operations": {
                "PutThing": {
                    "name": "PutThing",
                    "http": {"method": "POST", "requestUri": "/"},
                    "input": {"shape": "PutThingRequest"},
                    "output": {"shape": "PutThingResponse"},
                }
            },
            "shapes": base_shapes,
        },
        service_name="thing",
    )


def _model_generator(service_model: botocore.model.ServiceModel) -> ModelGenerator:
    """
    Return a :py:class:`ModelGenerator` wired to ``service_model`` without
    loading the botocraft interface or a real botocore service.
    """
    generator = ModelGenerator.__new__(ModelGenerator)
    generator.service_model = service_model
    generator.docformatter = DocumentationFormatter()
    generator.forward_ref_aliases = {}
    generator._input_reachable_shape_names = None  # noqa: SLF001
    return generator


class _FakeModelGenerator:
    """Stands in for ModelGenerator: fixed python types, real reachability."""

    def __init__(
        self,
        service_model: botocore.model.ServiceModel,
        input_shapes: list[str] | None = None,
    ) -> None:
        self.real = _model_generator(service_model)
        self.docformatter = DocumentationFormatter()
        self.input_shapes = input_shapes

    def get_model_def(self, _model_name: str) -> Any:
        return SimpleNamespace(input_shapes=self.input_shapes)

    def get_shape(self, name: str) -> botocore.model.Shape:
        return self.real.service_model.shape_for(name)

    def input_reachable_shape_names(self) -> frozenset[str]:
        return self.real.input_reachable_shape_names()

    def get_python_type_for_field(
        self, _model_name: str, _field_name: str, **kwargs: Any
    ) -> str:
        shape = kwargs["field_shape"]
        if shape.type_name == "map":
            return '"dict[str, str]"'
        return '"builtins.list[str]"'

    def register_forward_ref_alias(self, model_name: str, alias_line: str) -> None:
        pass


def _render(
    shape_name: str,
    field_name: str,
    field_def: ModelAttributeDefinition | None = None,
    input_shapes: list[str] | None = None,
) -> str:
    service_model = _service_model({})
    model_shape = service_model.shape_for(shape_name)
    assert isinstance(model_shape, botocore.model.StructureShape)
    field_def = field_def or ModelAttributeDefinition()
    field_def.botocore_shape = model_shape.members[field_name]
    formatter = BotocoreFieldsFormatter(
        _FakeModelGenerator(service_model, input_shapes)
    )  # type: ignore[arg-type]
    lines = formatter._format_field(  # noqa: SLF001
        shape_name, field_name, field_def, model_shape
    )
    return lines[0]


def test_min1_list_on_input_shape_defaults_none() -> None:
    line = _render("Criteria", "names")
    assert line == '    names: "builtins.list[str] | None" = Field(default=None)'
    assert "default_factory" not in line


def test_min1_map_on_input_shape_defaults_none() -> None:
    line = _render("Criteria", "tags")
    assert line == '    tags: "dict[str, str] | None" = Field(default=None)'
    assert "default_factory" not in line


def test_list_without_min_keeps_default_factory() -> None:
    line = _render("Criteria", "loose")
    assert "default_factory=list" in line


def test_min1_list_on_output_only_shape_keeps_default_factory() -> None:
    line = _render("Report", "names")
    assert "default_factory=list" in line


def test_min1_list_on_output_shape_merged_with_input_shape_defaults_none() -> None:
    """A primary model built from an output shape sends its merged members."""
    line = _render("Report", "names", input_shapes=["Criteria"])
    assert line == '    names: "builtins.list[str] | None" = Field(default=None)'


def test_merged_input_shape_does_not_affect_members_it_lacks() -> None:
    """Only members present on a merged input shape count as input-reachable."""
    line = _render("Report", "names", input_shapes=["PutThingResponse"])
    assert "default_factory=list" in line


def test_required_min1_list_stays_required() -> None:
    line = _render("Criteria", "mandatory", ModelAttributeDefinition(required=True))
    assert line == '    mandatory: "builtins.list[str]"'


def test_readonly_min1_list_defaults_none() -> None:
    line = _render("Criteria", "names", ModelAttributeDefinition(readonly=True))
    assert line == (
        '    names: "builtins.list[str] | None" = Field(default=None, frozen=True)'
    )
    assert "default_factory" not in line


def test_readonly_min1_list_on_output_only_shape_keeps_default_factory() -> None:
    line = _render("Report", "names", ModelAttributeDefinition(readonly=True))
    assert line == (
        '    names: "builtins.list[str]" = Field(default_factory=list, frozen=True)'
    )


def test_renamed_min1_list_defaults_none_with_optional_type() -> None:
    line = _render("Criteria", "names", ModelAttributeDefinition(rename="Names"))
    assert line.startswith('    Names: "builtins.list[str] | None" = Field(')
    assert "default=None" in line
    assert "default_factory" not in line
    assert 'alias="names"' in line


def test_min1_renamed_list_keeps_alias() -> None:
    line = _render("Criteria", "tags", ModelAttributeDefinition(rename="Tags"))
    assert line == (
        '    Tags: "dict[str, str] | None" = Field(default=None, alias="tags")'
    )


def test_explicit_default_is_not_overridden() -> None:
    line = _render("Criteria", "names", ModelAttributeDefinition(default='["x"]'))
    assert line == '    names: "builtins.list[str] | None" = ["x"]'


def test_input_reachable_shape_names() -> None:
    generator = _model_generator(_service_model({}))
    names = generator.input_reachable_shape_names()
    assert {"PutThingRequest", "Criteria", "NameList", "TagMap"} <= names
    assert "Report" not in names
    assert "PutThingResponse" not in names
    assert generator.input_reachable_shape_names() is names


def test_input_reachable_terminates_on_cyclic_shapes() -> None:
    generator = _model_generator(
        _service_model(
            {
                "PutThingRequest": {
                    "type": "structure",
                    "members": {
                        "criteria": {"shape": "Criteria"},
                        "node": {"shape": "Node"},
                    },
                },
                "Node": {
                    "type": "structure",
                    "members": {
                        "child": {"shape": "Node"},
                        "children": {"shape": "NodeList"},
                    },
                },
                "NodeList": {"type": "list", "member": {"shape": "Node"}},
            }
        )
    )
    names = generator.input_reachable_shape_names()
    assert {"Node", "NodeList", "Criteria"} <= names
