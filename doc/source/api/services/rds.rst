

RDS (rds)
=========


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.rds.DBInstance
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.RDSDBSubnetGroup
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.rds.DBInstanceManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.rds.RDSDBSubnetGroupManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.rds.AdditionalStorageVolume
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.AdditionalStorageVolumeOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.DBInstanceAutomatedBackupsReplication
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.DBInstanceRole
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.DBParameterGroupStatus
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.DBSecurityGroupMembership
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.DomainMembership
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.OptionGroupMembership
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.Outpost
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.ProcessorFeature
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.RDSAvailabilityZone
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.RDSCertificateDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.RDSEndpoint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.RDSMasterUserSecret
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.RDSPendingCloudwatchLogsExports
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.RDSPendingModifiedValues
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.RDSPrimaryEndpoint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.RDSSubnet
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



.. autopydantic_model:: botocraft.services.rds.CreateDBInstanceResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.CreateDBSubnetGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.DBInstanceMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.DBSubnetGroupMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.DeleteDBInstanceResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.ModifyAdditionalStorageVolume
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.ModifyDBInstanceResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.ModifyDBSubnetGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.rds.RDSTagSpecification
    :show-inheritance:


