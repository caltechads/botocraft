

ElastiCache (elasticache)
=========================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.elasticache.CacheCluster
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CacheParameter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CacheParameterGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CacheSecurityGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CacheSubnetGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ElastiCacheUser
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ElastiCacheUserGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ReplicationGroup
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.elasticache.CacheClusterManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.elasticache.CacheParameterGroupManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.elasticache.CacheParameterManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.elasticache.CacheSecurityGroupManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.elasticache.CacheSubnetGroupManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.elasticache.ElastiCacheUserGroupManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.elasticache.ElastiCacheUserManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.elasticache.ReplicationGroupManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.elasticache.CacheNode
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CacheParameterGroupStatus
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CacheSecurityGroupMembership
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CloudWatchLogsDestinationDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.EC2SecurityGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ElastiCacheAuthentication
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ElastiCacheDestinationDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ElastiCacheEndpoint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ElastiCacheGlobalReplicationGroupInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ElastiCacheNotificationConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ElastiCachePendingModifiedValues
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ElastiCacheScaleConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ElastiCacheSlotMigration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ElastiCacheSubnet
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ElastiCacheSubnetOutpost
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.KinesisFirehoseDestinationDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.LogDeliveryConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.NodeGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.NodeGroupMember
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ParameterNameValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.PendingLogDeliveryConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ReplicationGroupPendingModifiedValues
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ReshardingStatus
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.SecurityGroupMembership
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.UserGroupPendingChanges
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.UserGroupsUpdateStatus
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



.. autopydantic_model:: botocraft.services.elasticache.AuthenticationMode
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.AuthorizeCacheSecurityGroupIngressResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CacheClusterMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CacheNodeTypeSpecificParameter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CacheNodeTypeSpecificValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CacheParameterGroupDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CacheParameterGroupNameMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CacheParameterGroupsMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CacheSecurityGroupMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CacheSubnetGroupMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CreateCacheClusterResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CreateCacheParameterGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CreateCacheSecurityGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CreateCacheSubnetGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.CreateReplicationGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.DeleteCacheClusterResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.DeleteReplicationGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.DescribeUserGroupsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.DescribeUsersResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.LogDeliveryConfigurationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ModifyCacheClusterResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ModifyCacheSubnetGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ModifyReplicationGroupResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.NodeGroupConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.ReplicationGroupMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elasticache.RevokeCacheSecurityGroupIngressResult
    :show-inheritance:


