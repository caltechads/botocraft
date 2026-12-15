

CodeBuild (codebuild)
=====================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.codebuild.Build
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BuildBatch
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.CodeBuildEnvironmentPlatform
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.CodeBuildTestCase
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.CodeCoverage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.CommandExecution
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.Fleet
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.Project
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.Report
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ReportGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.Sandbox
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.SourceCredentials
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.Webhook
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.codebuild.BuildBatchManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codebuild.BuildManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codebuild.CodeBuildEnvironmentPlatformManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codebuild.CodeBuildTestCaseManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codebuild.CodeCoverageManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codebuild.CommandExecutionManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codebuild.FleetManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codebuild.ProjectManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codebuild.ReportGroupManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codebuild.ReportManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codebuild.SandboxManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codebuild.SourceCredentialsManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codebuild.WebhookManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.codebuild.AutoRetryConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BatchRestrictions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BuildArtifacts
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BuildBatchPhase
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BuildGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BuildPhase
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BuildStatusConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BuildSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.CloudWatchLogsConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.CodeCoverageReportSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ComputeConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.DebugSession
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.DockerServer
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.DockerServerStatus
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.EnvironmentImage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.EnvironmentLanguage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.EnvironmentVariable
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ExportedEnvironmentVariable
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.FleetProxyRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.FleetStatus
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.GitSubmodulesConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.LogsConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.LogsLocation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.PhaseContext
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ProjectArtifacts
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ProjectBadge
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ProjectBuildBatchConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ProjectCache
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ProjectEnvironment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ProjectFileSystemLocation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ProjectFleet
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ProjectSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ProjectSourceVersion
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ProxyConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.PullRequestBuildPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.RegistryCredential
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ReportExportConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ResolvedArtifact
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.S3LogsConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.S3ReportExportConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.SandboxSession
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.SandboxSessionPhase
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ScalingConfigurationOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ScopeConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.SourceAuth
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.TargetTrackingScalingConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.TestReportSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.VpcConfig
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



.. autopydantic_model:: botocraft.services.codebuild.BatchDeleteBuildsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BatchGetBuildBatchesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BatchGetBuildsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BatchGetCommandExecutionsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BatchGetFleetsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BatchGetProjectsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BatchGetReportGroupsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BatchGetReportsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BatchGetSandboxesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BuildBatchFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.BuildNotDeleted
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.CreateFleetOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.CreateProjectOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.CreateReportGroupOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.CreateWebhookOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.DeleteBuildBatchOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.DeleteFleetOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.DeleteProjectOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.DeleteReportGroupOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.DeleteReportOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.DeleteResourcePolicyOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.DeleteSourceCredentialsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.DeleteWebhookOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.DescribeCodeCoveragesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.DescribeTestCasesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.GetReportGroupTrendOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.GetResourcePolicyOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ImportSourceCredentialsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.InvalidateProjectCacheOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListBuildBatchesForProjectOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListBuildBatchesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListBuildsForProjectOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListBuildsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListCommandExecutionsForSandboxOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListCuratedEnvironmentImagesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListFleetsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListProjectsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListReportGroupsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListReportsForReportGroupOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListReportsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListSandboxesForProjectOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListSandboxesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListSharedProjectsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListSharedReportGroupsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ListSourceCredentialsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.PutResourcePolicyOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ReportFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ReportGroupTrendStats
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ReportWithRawData
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.RetryBuildBatchOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.RetryBuildOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.SSMSession
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.ScalingConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.StartBuildBatchOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.StartBuildOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.StartCommandExecutionOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.StartSandboxConnectionOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.StartSandboxOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.StopBuildBatchOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.StopBuildOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.StopSandboxOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.TestCaseFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.UpdateFleetOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.UpdateProjectOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.UpdateProjectVisibilityOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.UpdateReportGroupOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.UpdateWebhookOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codebuild.WebhookFilter
    :show-inheritance:


