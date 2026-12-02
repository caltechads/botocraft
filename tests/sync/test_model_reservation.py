import pytest

from botocraft.sync.models import BotocraftInterface
from botocraft.sync.service import ModelGenerator, ServiceGenerator

# Orders captured from the generator before models were reserved on entry.
# ``SECRETSMANAGER_ORDER`` is the order after the model and the manager phase.
EC2_INSTANCE_REQUIREMENTS_ORDER = [
    "VCpuCountRange",
    "InstanceMemoryMiB",
    "InstanceMemoryGiBPerVCpu",
    "InstanceNetworkInterfaceCount",
    "InstanceTotalLocalStorageGB",
    "InstanceBaselineEbsBandwidthMbps",
    "InstanceAcceleratorCount",
    "InstanceAcceleratorTotalMemoryMiB",
    "InstanceNetworkBandwidthGbps",
    "PerformanceFactorReference",
    "CpuPerformanceFactor",
    "EC2BaselinePerformanceFactors",
    "LaunchTemplateInstanceRequirements",
]
SECRETSMANAGER_ORDER = [
    "RotationRulesType",
    "ExternalSecretRotationMetadataItem",
    "Secret",
    "SecretVersion",
    "ReplicaRegionType",
    "ReplicationStatusType",
    "CreateSecretResponse",
    "UpdateSecretResponse",
    "CrossAccountPrimaryType",
    "CrossAccountReplicaEntry",
    "DescribeSecretResponse",
    "SecretsFilter",
    "ListSecretsResponse",
    "DeleteSecretResponse",
    "PutSecretValueResponse",
    "GetSecretValueResponse",
    "PutResourcePolicyResponse",
    "GetResourcePolicyResponse",
    "DeleteResourcePolicyResponse",
    "RotateSecretResponse",
    "CancelRotateSecretResponse",
    "RestoreSecretResponse",
    "GetRandomPasswordResponse",
    "UpdateSecretVersionStageResponse",
    "ListSecretVersionIdsResponse",
]


def load_interface() -> BotocraftInterface:
    interface = BotocraftInterface()
    interface.load()
    return interface


def build_model_generator(service_name: str) -> ModelGenerator:
    return ServiceGenerator(load_interface().services[service_name]).model_generator


def assert_no_reservations(generator: ModelGenerator) -> None:
    assert ModelGenerator.RESERVED not in generator.classes.values()


def test_self_referential_shape_terminates() -> None:
    generator = build_model_generator("bedrock-agentcore-control")

    name = generator.generate_single_model("PolicyInformationProviderParameterType")

    assert name == "PolicyInformationProviderParameterType"
    assert "class PolicyInformationProviderParameterType(" in generator.classes[name]
    assert_no_reservations(generator)


def test_cycle_entered_from_outside_terminates() -> None:
    generator = build_model_generator("bedrock-agentcore-control")

    generator.generate_single_model("PolicyEngine")

    order = list(generator.classes)
    assert order.index("PolicyInformationProviderParameterType") < order.index(
        "PolicyEngine"
    )
    assert_no_reservations(generator)


def test_mutual_cycle_starter_is_inserted_last() -> None:
    generator = build_model_generator("logs")

    generator.generate_single_model("LogFieldType")

    assert list(generator.classes) == ["LogFieldsListItem", "LogFieldType"]
    assert_no_reservations(generator)


def test_acyclic_model_keeps_position() -> None:
    generator = build_model_generator("ec2")

    generator.generate_single_model("InstanceRequirements")

    assert list(generator.classes) == EC2_INSTANCE_REQUIREMENTS_ORDER
    assert list(generator.classes)[-1] == "LaunchTemplateInstanceRequirements"
    assert_no_reservations(generator)


def test_alternate_name_model_reached_twice_keeps_position() -> None:
    # Alternate-named models such as ``Secret`` are reached again from the
    # manager phase, which asks for them by their botocore name.
    service_generator = ServiceGenerator(load_interface().services["secretsmanager"])
    generator = service_generator.model_generator

    generator.generate_all_service_models()
    service_generator.manager_generator.generate_all_manager_models()

    assert list(generator.classes) == SECRETSMANAGER_ORDER
    assert_no_reservations(generator)


def test_cycle_through_alternate_name_terminates(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    generator = build_model_generator("bedrock-agentcore-control")
    original = generator.get_model_def

    def get_model_def(model_name: str):
        model_def = original(model_name)
        if model_name == "PolicyInformationProviderParameterType":
            return model_def.model_copy(
                update={"alternate_name": "PolicyInfoParamType"}
            )
        return model_def

    monkeypatch.setattr(generator, "get_model_def", get_model_def)

    generator.generate_single_model("PolicyInformationProviderParameterType")

    assert "PolicyInfoParamType" in generator.classes
    assert "PolicyInformationProviderParameterType" not in generator.classes
    assert_no_reservations(generator)


def test_assert_no_reservations_names_leaked_model() -> None:
    generator = build_model_generator("ecs")
    generator.classes["Leaky"] = ModelGenerator.RESERVED

    with pytest.raises(RuntimeError, match="Leaky"):
        generator.assert_no_reservations()


def test_assert_no_reservations_passes_on_clean_classes() -> None:
    generator = build_model_generator("ec2")
    generator.generate_single_model("InstanceRequirements")

    generator.assert_no_reservations()
