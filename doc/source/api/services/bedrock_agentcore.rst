

Bedrock AgentCore (bedrock-agentcore)
=====================================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.bedrock_agentcore.AgentCoreAgentCard
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.AgentCoreEvent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.AgentCoreExtractionJob
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.AgentCoreMemoryRecord
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.AgentCorePaymentInstrument
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.AgentCorePaymentSession
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.bedrock_agentcore.AgentCoreAgentCardManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore.AgentCoreEventManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore.AgentCoreExtractionJobManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore.AgentCoreMemoryRecordManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore.AgentCorePaymentInstrumentManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore.AgentCorePaymentSessionManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.bedrock_agentcore.Amount
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.AvailableLimits
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.Branch
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.Conversational
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.EmbeddedCryptoWallet
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.ExtractionJobMessages
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.LinkedAccount
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.LinkedAccountDeveloperJwt
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.LinkedAccountEmail
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.LinkedAccountOAuth2
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.LinkedAccountSms
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.MemoryContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.MemoryDocument
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.MemoryJsonData
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.MemoryJsonDataContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.MemoryRecordMetadataValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.MessageMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.MetadataValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.OAuth2Authentication
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.PayloadType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.PaymentInstrumentDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.SessionLimits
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



.. autopydantic_model:: botocraft.services.bedrock_agentcore.BatchCreateMemoryRecordsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.BatchUpdateMemoryRecordsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.BranchFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.CreateEventOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.CreatePaymentInstrumentResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.CreatePaymentSessionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.DeleteEventOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.DeleteMemoryRecordOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.DeletePaymentInstrumentResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.DeletePaymentSessionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.EventMetadataFilterExpression
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.ExtractionJob
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.ExtractionJobFilterInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.FilterInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.GetAgentCardResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.GetEventOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.GetMemoryRecordOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.GetPaymentInstrumentResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.GetPaymentSessionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.LeftExpression
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.ListEventsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.ListMemoryExtractionJobsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.ListMemoryRecordsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.ListPaymentInstrumentsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.ListPaymentSessionsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.MemoryMetadataFilterExpression
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.MemoryRecordCreateInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.MemoryRecordLeftExpression
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.MemoryRecordOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.MemoryRecordRightExpression
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.MemoryRecordSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.MemoryRecordUpdateInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.PaymentInstrumentSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.PaymentSessionSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.RightExpression
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore.StartMemoryExtractionJobOutput
    :show-inheritance:


