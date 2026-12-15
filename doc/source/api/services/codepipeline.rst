

CodePipeline (codepipeline)
===========================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.codepipeline.ActionType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.Pipeline
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.PipelineExecution
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.codepipeline.ActionTypeManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codepipeline.PipelineExecutionManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codepipeline.PipelineManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.codepipeline.ActionConfigurationProperty
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ActionDeclaration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ActionTypeId
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ActionTypeSettings
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ArtifactDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ArtifactRevision
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ArtifactStore
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.BeforeEntryConditions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.BlockerDeclaration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.EncryptionKey
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ExecutionTrigger
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.FailureConditions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.GitBranchFilterCriteria
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.GitConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.GitFilePathFilterCriteria
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.GitPullRequestFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.GitPushFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.GitTagFilterCriteria
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.InputArtifact
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.OutputArtifact
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.PipelineRollbackMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.PipelineTriggerDeclaration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.PipelineVariable
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.PipelineVariableDeclaration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ResolvedPipelineVariable
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.RetryConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.SourceRevisionOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.StageDeclaration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.SuccessConditions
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



.. autopydantic_model:: botocraft.services.codepipeline.ActionTypeArtifactDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ActionTypeDeclaration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ActionTypeExecutor
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ActionTypeIdentifier
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ActionTypePermissions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ActionTypeProperty
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ActionTypeUrls
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.CreateCustomActionTypeOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.CreatePipelineOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ExecutorConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.GetActionTypeOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.GetPipelineExecutionOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.GetPipelineOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.JobWorkerExecutorConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.LambdaExecutorConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ListActionTypesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ListPipelineExecutionsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.ListPipelinesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.PipelineExecutionFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.PipelineExecutionSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.PipelineMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.PipelineSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.SourceRevision
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.StartPipelineExecutionOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.StopExecutionTrigger
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.StopPipelineExecutionOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.SucceededInStageFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codepipeline.UpdatePipelineOutput
    :show-inheritance:


