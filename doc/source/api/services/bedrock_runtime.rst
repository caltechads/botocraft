

Bedrock Runtime (bedrock-runtime)
=================================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.bedrock_runtime.Conversation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailApplication
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.bedrock_runtime.ConversationManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_runtime.GuardrailApplicationManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.bedrock_runtime.AppliedGuardrailDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.AudioBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.AudioSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.BedrockMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.BedrockS3Location
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.CacheDetail
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.CachePointBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.Citation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.CitationGeneratedContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.CitationLocation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.CitationSourceContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.CitationSourceContentDelta
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.CitationsConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.CitationsContentBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.CitationsDelta
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ContentBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ContentBlockDelta
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ContentBlockDeltaEvent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ContentBlockStart
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ContentBlockStartEvent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ContentBlockStopEvent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ConverseMetrics
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ConverseOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ConverseStreamMetadataEvent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ConverseStreamMetrics
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ConverseStreamOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ConverseStreamTrace
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ConverseTrace
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.Document
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.DocumentBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.DocumentCharLocation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.DocumentChunkLocation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.DocumentContentBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.DocumentPageLocation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.DocumentSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ErrorBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAssessment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningImpossibleFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningInputTextReference
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningInvalidFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningLogicWarning
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningNoTranslationsFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningPolicyAssessment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningSatisfiableFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningScenario
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningStatement
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningTooComplexFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningTranslation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningTranslationAmbiguousFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningTranslationOption
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailAutomatedReasoningValidFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailContentFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailContentPolicyAssessment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailContextualGroundingFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailContextualGroundingPolicyAssessment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailConverseContentBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailConverseImageBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailConverseImageSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailConverseTextBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailCoverage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailCustomWord
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailImageCoverage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailInvocationMetrics
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailManagedWord
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailOutputContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailPiiEntityFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailRegexFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailSensitiveInformationPolicyAssessment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailTextCharactersCoverage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailTopic
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailTopicPolicyAssessment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailTraceAssessment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailUsage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailWordPolicyAssessment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ImageBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ImageBlockDelta
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ImageBlockStart
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ImageSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.InternalServerException
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.MessageStartEvent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.MessageStopEvent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ModelStreamErrorException
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ModelTimeoutException
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.PayloadPart
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.PerformanceConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.PromptRouterTrace
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ReasoningContentBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ReasoningContentBlockDelta
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ReasoningTextBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ResponseStream
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.SearchResultBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.SearchResultContentBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.SearchResultLocation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ServiceTier
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ServiceUnavailableException
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ThrottlingException
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.TokenUsage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ToolAdditionBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ToolReference
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ToolRemovalBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ToolResultBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ToolResultBlockDelta
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ToolResultBlockStart
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ToolResultContentBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ToolUseBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ToolUseBlockDelta
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ToolUseBlockStart
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ValidationException
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.VideoBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.VideoSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.WebLocation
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



.. autopydantic_model:: botocraft.services.bedrock_runtime.AnyToolChoice
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.AsyncInvokeOutputDataConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.AsyncInvokeS3OutputDataConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.AsyncInvokeSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.AutoToolChoice
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ConverseStreamResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ConverseTokensRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.CountTokensInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GetAsyncInvokeResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailContentBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailImageBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailImageSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailStreamConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.GuardrailTextBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.InferenceConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.InvokeModelResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.InvokeModelTokensRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.InvokeModelWithResponseStreamResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.JsonSchemaDefinition
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ListAsyncInvokesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ModelInputPayload
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.OutputConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.OutputFormat
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.OutputFormatStructure
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.PromptVariableValues
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.SpecificToolChoice
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.StartAsyncInvokeResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.SystemContentBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.SystemTool
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.TokenCount
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.Tool
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ToolChoice
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ToolConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ToolInputSchema
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_runtime.ToolSpecification
    :show-inheritance:


