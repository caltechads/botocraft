import sys
import types
import uuid
from collections.abc import Iterator
from contextlib import contextmanager

from botocraft.sync.models import BotocraftInterface
from botocraft.sync.service import ServiceGenerator


@contextmanager
def generated_module(service_name: str, model_name: str) -> Iterator[types.ModuleType]:
    """
    Generate ``model_name`` and its dependencies for a service and execute the
    resulting source as a module inside ``botocraft.services``.

    The generated code uses relative imports, and pydantic resolves quoted
    names through the module, so the module must be registered in
    ``sys.modules`` under its dotted name before the source runs.
    """
    interface = BotocraftInterface()
    interface.load()
    service_generator = ServiceGenerator(interface.services[service_name])
    service_generator.model_generator.generate_single_model(model_name)
    service_generator.model_classes = dict(service_generator.model_generator.classes)
    service_generator.imports.update(service_generator.model_generator.imports)

    module_name = f"botocraft.services.cyclic_{uuid.uuid4().hex}"
    module = types.ModuleType(module_name)
    module.__package__ = "botocraft.services"
    sys.modules[module_name] = module
    try:
        exec(service_generator.code, module.__dict__)  # noqa: S102
        yield module
    finally:
        del sys.modules[module_name]


def test_self_cycle_imports_and_validates() -> None:
    with generated_module(
        "bedrock-agentcore-control", "PolicyInformationProviderParameterType"
    ) as module:
        parameter_type = module.PolicyInformationProviderParameterType

        value = parameter_type.model_validate(
            {
                "parameterType": "string",
                "items": {
                    "parameterType": "string",
                    "items": {"parameterType": "integer"},
                },
            }
        )

        assert value.items is not None
        assert value.items.items is not None
        assert value.items.items.parameterType == "integer"


def test_mutual_cycle_imports_and_validates() -> None:
    with generated_module("logs", "LogFieldType") as module:
        value = module.LogFieldType.model_validate(
            {"type": "x", "element": {"type": "y", "element": {"type": "z"}}}
        )

        assert value.element is not None
        assert value.element.element is not None
        assert value.element.element.type == "z"
