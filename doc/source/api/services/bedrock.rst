

Bedrock (bedrock)
=================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyAnnotations
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildWorkflow
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildWorkflowResultAssets
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyNextScenario
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyTestCase
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyTestResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CustomModel
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.EnforcedGuardrailsConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.EvaluationJob
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.FoundationModel
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.FoundationModelAgreement
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.Guardrail
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ImportedModel
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.InferenceProfile
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.MarketplaceModelEndpoint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ModelCopyJob
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ModelCustomizationJob
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ModelInvocationJob
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ModelInvocationLoggingConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.PromptRouter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ProvisionedModelThroughput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ResourcePolicy
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.bedrock.AutomatedReasoningPolicyAnnotationsManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildWorkflowManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildWorkflowResultAssetsManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.AutomatedReasoningPolicyManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.AutomatedReasoningPolicyNextScenarioManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.AutomatedReasoningPolicyTestCaseManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.AutomatedReasoningPolicyTestResultManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.CustomModelManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.EnforcedGuardrailsConfigurationManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.EvaluationJobManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.FoundationModelAgreementManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.FoundationModelManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.GuardrailManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.ImportedModelManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.InferenceProfileManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.MarketplaceModelEndpointManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.ModelCopyJobManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.ModelCustomizationJobManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.ModelInvocationJobManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.ModelInvocationLoggingConfigurationManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.PromptRouterManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.ProvisionedModelThroughputManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock.ResourcePolicyManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningCheckFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningCheckImpossibleFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningCheckInputTextReference
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningCheckInvalidFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningCheckLogicWarning
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningCheckNoTranslationsFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningCheckRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningCheckSatisfiableFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningCheckScenario
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningCheckTooComplexFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningCheckTranslation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningCheckTranslationAmbiguousFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningCheckTranslationOption
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningCheckValidFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningLogicStatement
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyAddRuleAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyAddRuleFromNaturalLanguageAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyAddRuleMutation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyAddTypeAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyAddTypeMutation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyAddTypeValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyAddVariableAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyAddVariableMutation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyAnnotatedChunk
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyAnnotatedContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyAnnotatedLine
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyAtomicStatement
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildLog
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildLogEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildResultAssetManifest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildResultAssetManifestEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildResultAssets
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildStep
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildStepContext
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildStepMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildWorkflowDocument
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildWorkflowRepairContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildWorkflowSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDefinition
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDefinitionElement
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDefinitionQualityReport
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDefinitionRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDefinitionType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDefinitionTypeValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDefinitionTypeValuePair
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDefinitionVariable
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDeleteRuleAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDeleteRuleMutation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDeleteTypeAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDeleteTypeMutation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDeleteTypeValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDeleteVariableAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDeleteVariableMutation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyDisjointRuleSet
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyFidelityReport
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyGenerateFidelityReportContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyGeneratedTestCase
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyGeneratedTestCases
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyIngestContentAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyIterativeRefinementContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyMutation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyPlanning
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyReportSourceDocument
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyRuleReport
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyScenario
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyScenarios
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicySourceDocument
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyStatementLocation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyStatementReference
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyTypeValueAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyUpdateFromRuleFeedbackAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyUpdateFromScenarioFeedbackAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyUpdateRuleAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyUpdateRuleMutation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyUpdateTypeAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyUpdateTypeMutation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyUpdateTypeValue
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyUpdateVariableAnnotation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyUpdateVariableMutation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyVariableReport
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyWorkflowTypeContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.BedrockVpcConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CustomizationConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DataProcessingDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DistillationConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.EndpointConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.FoundationModelLifecycle
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GraderConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailAutomatedReasoningPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailContentFiltersTier
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailContentPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailContextualGroundingPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailContextualGroundingTier
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailCrossRegionDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailManagedWords
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailPiiEntity
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailRegex
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailSensitiveInformationPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailTopicPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailTopicsTier
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailWord
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailWordPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.InferenceProfileModel
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.InvocationLogSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.InvocationLogsConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.LambdaGraderConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ModelEnforcement
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ModelInvocationJobInputDataConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ModelInvocationJobOutputDataConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ModelInvocationJobS3InputDataConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ModelInvocationJobS3OutputDataConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.OutputDataConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.PromptRouterTargetModel
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.RFTConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.RFTHyperParameters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.RequestMetadataBaseFilters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.RequestMetadataFilters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.RoutingCriteria
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.SageMakerEndpoint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.SelectiveContentGuarding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.StatusDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.TeacherModelConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.TrainingDataConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.TrainingDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.TrainingMetrics
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ValidationDataConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ValidationDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.Validator
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ValidatorMetric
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



.. autopydantic_model:: botocraft.services.bedrock.AccountEnforcedGuardrailInferenceInputConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AgreementAvailability
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.AutomatedReasoningPolicyBuildWorkflowSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.BatchDeleteEvaluationJobError
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.BatchDeleteEvaluationJobItem
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.BatchDeleteEvaluationJobResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.BedrockDeleteResourcePolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.BedrockPutResourcePolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CancelAutomatedReasoningPolicyBuildWorkflowResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreateAutomatedReasoningPolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreateAutomatedReasoningPolicyTestCaseResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreateAutomatedReasoningPolicyVersionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreateCustomModelResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreateEvaluationJobResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreateFoundationModelAgreementResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreateGuardrailResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreateGuardrailVersionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreateInferenceProfileResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreateMarketplaceModelEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreateModelCopyJobResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreateModelCustomizationJobResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreateModelInvocationJobResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreatePromptRouterResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CreateProvisionedModelThroughputResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CustomModelDataSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.CustomModelUnits
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DeleteAutomatedReasoningPolicyBuildWorkflowResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DeleteAutomatedReasoningPolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DeleteAutomatedReasoningPolicyTestCaseResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DeleteCustomModelResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DeleteEnforcedGuardrailConfigurationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DeleteFoundationModelAgreementResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DeleteGuardrailResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DeleteImportedModelResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DeleteInferenceProfileResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DeleteMarketplaceModelEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DeleteModelInvocationLoggingConfigurationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DeletePromptRouterResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DeleteProvisionedModelThroughputResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DeregisterMarketplaceModelEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.DimensionalPriceRate
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.EvaluationInferenceConfigSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.EvaluationModelConfigSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.EvaluationRagConfigSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.EvaluationSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ExportAutomatedReasoningPolicyVersionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.FoundationModelDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GetAutomatedReasoningPolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GetAutomatedReasoningPolicyTestCaseResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GetAutomatedReasoningPolicyTestResultResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GetCustomModelResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GetFoundationModelAvailabilityResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GetFoundationModelResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GetImportedModelResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GetInferenceProfileResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GetMarketplaceModelEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GetModelCopyJobResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GetModelInvocationJobResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GetModelInvocationLoggingConfigurationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GetPromptRouterResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GetProvisionedModelThroughputResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailAutomatedReasoningPolicyConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailContentFilterConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailContentFiltersTierConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailContentPolicyConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailContextualGroundingFilterConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailContextualGroundingPolicyConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailContextualGroundingTierConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailCrossRegionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailManagedWordsConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailPiiEntityConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailRegexConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailSensitiveInformationPolicyConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailTopicConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailTopicPolicyConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailTopicsTierConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailWordConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.GuardrailWordPolicyConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.InferenceProfileModelSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.LegalTerm
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListAutomatedReasoningPoliciesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListAutomatedReasoningPolicyBuildWorkflowsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListAutomatedReasoningPolicyTestCasesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListAutomatedReasoningPolicyTestResultsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListCustomModelsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListEnforcedGuardrailsConfigurationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListEvaluationJobsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListFoundationModelAgreementOffersResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListFoundationModelsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListGuardrailsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListImportedModelsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListInferenceProfilesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListMarketplaceModelEndpointsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListModelCopyJobsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListModelCustomizationJobsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListModelInvocationJobsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListPromptRoutersResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ListProvisionedModelThroughputsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.MarketplaceModelEndpointSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ModelCustomizationJobSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ModelDataSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ModelPackageArnDataSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.Offer
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.PricingTerm
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.PutEnforcedGuardrailConfigurationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.PutModelInvocationLoggingConfigurationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.RegisterMarketplaceModelEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.S3DataSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.StartAutomatedReasoningPolicyBuildWorkflowResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.StartAutomatedReasoningPolicyTestWorkflowResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.StopEvaluationJobResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.StopModelCustomizationJobResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.StopModelInvocationJobResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.SupportTerm
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.TermDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.UpdateAutomatedReasoningPolicyAnnotationsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.UpdateAutomatedReasoningPolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.UpdateAutomatedReasoningPolicyTestCaseResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.UpdateGuardrailResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.UpdateMarketplaceModelEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock.ValidityTerm
    :show-inheritance:


