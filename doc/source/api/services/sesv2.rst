

SESv2 (sesv2)
=============


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.sesv2.ConfigurationSet
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.ContactList
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.DedicatedIp
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.DedicatedIpPool
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.DeliverabilityTestReport
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.EmailIdentity
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.EmailTemplate
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.MultiRegionEndpoint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SuppressedDestination
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.Tenant
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.sesv2.ConfigurationSetManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.sesv2.ContactListManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.sesv2.DedicatedIpManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.sesv2.DedicatedIpPoolManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.sesv2.DeliverabilityTestReportManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.sesv2.EmailIdentityManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.sesv2.EmailTemplateManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.sesv2.MultiRegionEndpointManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.sesv2.SuppressedDestinationManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.sesv2.TenantManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.sesv2.Attachment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.BulkEmailEntryResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.ConfigurationOverrides
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.DefaultSigningScheme
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.EmailTemplateContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.MessageHeader
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.RawMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2ArchivingOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2Body
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2BulkEmailContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2BulkEmailEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2Content
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2DashboardOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2DeliveryOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2Destination
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2DkimAttributes
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2EmailContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2GuardianOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2IspPlacement
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2ListManagementOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2MailFromAttributes
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2Message
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2MessageSecurityOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2MessageTag
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2MessageThreading
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2PlacementStatistics
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2ReplacementEmailContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2ReplacementTemplate
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2ReputationOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2SOARecord
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2SendingOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2SigningScheme
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2SuppressionConditionThreshold
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2SuppressionConfidenceThreshold
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2SuppressionOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2SuppressionValidationOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2Tag
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2Template
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2Topic
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2TrackingOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2VdmOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2VerificationInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SmimeSigningScheme
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SuppressedDestinationAttributes
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.TenantSuppressionAttributes
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.TrackingConfigurationOverrides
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



.. autopydantic_model:: botocraft.services.sesv2.CreateTenantResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.DeleteConfigurationSetResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.DeleteContactListResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.DeleteDedicatedIpPoolResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.DeleteEmailTemplateResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.DeleteMultiRegionEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.DeleteSuppressedDestinationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.DeleteTenantResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.Details
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.EmailTemplateMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.GetDedicatedIpPoolResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.GetDedicatedIpResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.GetDedicatedIpsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.GetMultiRegionEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.GetSuppressedDestinationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.GetTenantResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.ListConfigurationSetsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.ListContactListsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.ListDedicatedIpPoolsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.ListDeliverabilityTestReportsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.ListEmailTemplatesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.ListMultiRegionEndpointsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.ListSuppressedDestinationsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.ListTenantsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.RouteDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SESV2MultiRegionEndpointRoute
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SendBulkEmailResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SendEmailResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.SuppressedDestinationSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.sesv2.TenantInfo
    :show-inheritance:


