

KMS (kms)
=========


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.kms.KMSKey
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.kms.KMSKeyManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.kms.KMSMultiRegionConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kms.MultiRegionKey
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kms.XksKeyConfigurationType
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



.. autopydantic_model:: botocraft.services.kms.CancelKeyDeletionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kms.CreateKeyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kms.DescribeKeyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kms.KeyListEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kms.ListKeysResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kms.ScheduleKeyDeletionResponse
    :show-inheritance:


