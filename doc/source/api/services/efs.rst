

EFS (efs)
=========


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.efs.AccessPoint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.FileSystem
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.MountTarget
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.ReplicationConfiguration
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.efs.AccessPointManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.efs.FileSystemManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.efs.MountTargetManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.efs.ReplicationConfigurationManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.efs.DestinationToCreate
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.EFSBackupPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.EFSCreationInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.EFSDestination
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.EFSPosixUser
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.EFSRootDirectory
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.FileSystemPolicyDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.FileSystemProtectionDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.FileSystemSize
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.LifecycleConfigurationDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.LifecyclePolicy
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



.. autopydantic_model:: botocraft.services.efs.BackupPolicyDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.DescribeAccessPointsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.DescribeFileSystemsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.DescribeMountTargetsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.efs.DescribeReplicationConfigurationsResponse
    :show-inheritance:


