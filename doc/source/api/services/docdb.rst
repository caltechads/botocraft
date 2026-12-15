

DocDB (docdb)
=============


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.docdb.DocDBCluster
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBClusterParameterGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBInstance
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBSubnetGroup
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.docdb.DocDBClusterManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.docdb.DocDBClusterParameterGroupManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.docdb.DocDBInstanceManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.docdb.DocDBSubnetGroupManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.docdb.ClusterMasterUserSecret
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DBClusterMember
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DBClusterRole
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DBInstanceStatusInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBCertificateDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBEndpoint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBPendingCloudwatchLogsExports
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBPendingModifiedValues
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.ServerlessV2ScalingConfigurationInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.VpcSecurityGroupMembership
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



.. autopydantic_model:: botocraft.services.docdb.CloudwatchLogsExportConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.CreateDBClusterResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DeleteDBClusterResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBClusterMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBClusterParameterGroupNameMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBClusterParameterGroupsMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBCopyDBClusterParameterGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBCreateDBClusterParameterGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBCreateDBInstanceResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBCreateDBSubnetGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBDeleteDBInstanceResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBInstanceMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBModifyDBInstanceResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBModifyDBSubnetGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBParameter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.DocDBSubnetGroupMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.FailoverDBClusterResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.ModifyDBClusterResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.RebootDBInstanceResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.RestoreDBClusterToPointInTimeResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.ServerlessV2ScalingConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.StartDBClusterResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.docdb.StopDBClusterResult
    :show-inheritance:


