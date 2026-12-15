

Secrets Manager (secretsmanager)
================================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.secretsmanager.Secret
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.SecretVersion
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.secretsmanager.SecretManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.secretsmanager.SecretVersionManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.secretsmanager.ExternalSecretRotationMetadataItem
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.RotationRulesType
    :show-inheritance:



Request/Response Models
-----------------------

Request/response models are models that are used to describe the structure of
the data that is sent to and received from the AWS service. They are used by
the managers to send requests to the service and to parse the responses that
are received.

You will not often use them directly -- typically they are used by the managers
internally to send requests and parse responses -- but they are included here
for completeness, and because occasionally we return them directly to you
because they have some useful additional information.



.. autopydantic_model:: botocraft.services.secretsmanager.CancelRotateSecretResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.CreateSecretResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.CrossAccountPrimaryType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.CrossAccountReplicaEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.DeleteResourcePolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.DeleteSecretResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.DescribeSecretResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.GetRandomPasswordResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.GetResourcePolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.GetSecretValueResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.ListSecretVersionIdsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.ListSecretsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.PutResourcePolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.PutSecretValueResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.ReplicaRegionType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.ReplicationStatusType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.RestoreSecretResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.RotateSecretResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.SecretsFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.UpdateSecretResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.secretsmanager.UpdateSecretVersionStageResponse
    :show-inheritance:


