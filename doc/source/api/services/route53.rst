

Route 53 (route53)
==================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.route53.CidrBlockSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.HostedZone
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.Route53CidrCollection
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.Route53QueryLoggingConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.Route53ResourceRecordSet
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.Route53VPC
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.route53.CidrBlockSummaryManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.route53.HostedZoneManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.route53.Route53CidrCollectionManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.route53.Route53QueryLoggingConfigManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.route53.Route53ResourceRecordSetManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.route53.Route53VPCManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.route53.AZAffinity
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ChangeGuardrail
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ChangeHistoryFeature
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.HostedZoneConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.HostedZoneFailureReasons
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.HostedZoneFeatures
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ResourceRecord
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.Route53AliasTarget
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.Route53CidrRoutingConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.Route53Coordinates
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.Route53GeoLocation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.Route53GeoProximityLocation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.Route53LinkedService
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



.. autopydantic_model:: botocraft.services.route53.AssociateVPCWithHostedZoneResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.Change
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ChangeBatch
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ChangeCidrCollectionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ChangeInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ChangeResourceRecordSetsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.CidrCollectionChange
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.CollectionSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.CreateCidrCollectionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.CreateHostedZoneResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.CreateQueryLoggingConfigResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.CreateVPCAssociationAuthorizationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.DeleteCidrCollectionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.DeleteHostedZoneResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.DeleteQueryLoggingConfigResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.DeleteVPCAssociationAuthorizationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.DisassociateVPCFromHostedZoneResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.GetHostedZoneCountResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.GetHostedZoneLimitResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.GetHostedZoneResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.GetQueryLoggingConfigResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.HostedZoneLimit
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.HostedZoneOwner
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.HostedZoneSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ListCidrBlocksResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ListCidrCollectionsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ListHostedZonesByNameResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ListHostedZonesByVPCResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ListHostedZonesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ListQueryLoggingConfigsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ListResourceRecordSetsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.ListVPCAssociationAuthorizationsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.Route53DelegationSet
    :show-inheritance:


.. autopydantic_model:: botocraft.services.route53.UpdateHostedZoneCommentResponse
    :show-inheritance:


