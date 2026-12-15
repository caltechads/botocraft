

Inspector2 (inspector2)
=======================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.inspector2.CisScanConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CoveredResource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.DelegatedAdminAccount
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Finding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.FindingsReport
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Inspector2Filter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Vulnerability
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.inspector2.CisScanConfigurationManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.inspector2.CoveredResourceManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.inspector2.DelegatedAdminAccountManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.inspector2.FindingManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.inspector2.FindingsReportManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.inspector2.Inspector2FilterManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.inspector2.VulnerabilityManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.inspector2.AtigData
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.AwsEc2InstanceDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.AwsEcrContainerImageDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.AwsLambdaFunctionDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CisTargets
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CisaData
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CodeFilePath
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CodeRepositoryDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CodeRepositoryMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CodeRepositoryOnDemandScan
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CodeVulnerabilityDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ContainerImageMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ContainerRegistryMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ContainerRepositoryMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Cvss2
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Cvss3
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Cvss4
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CvssScore
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CvssScoreAdjustment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CvssScoreDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.DailySchedule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.DateFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Ec2Metadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.EcrContainerImageMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.EcrRepositoryMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Epss
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.EpssDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ExploitObserved
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ExploitabilityDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.FilterCriteria
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Image
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Inspector2Resource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.InspectorScoreDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.LambdaFunctionMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.LambdaVpcConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.MachineImageDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.MachineImageMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.MapFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.MonthlySchedule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.NetworkPath
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.NetworkReachabilityDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.NumberFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.OneTimeSchedule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.PackageFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.PackageVulnerabilityDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.PortRange
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.PortRangeFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ProjectCodeSecurityScanConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ProjectContinuousIntegrationScanConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ProjectPeriodicScanConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.PurlQualifierFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Recommendation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Remediation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ResourceDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ResourceScanMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.RuntimeReachabilityFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.RuntimeReachabilityReasonFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ScanStatus
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Schedule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ServerlessFunction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ServerlessFunctionMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Step
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.StringFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Time
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Vm
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.VmInstanceMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.VulnerablePackage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.WeeklySchedule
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



.. autopydantic_model:: botocraft.services.inspector2.AccountAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.AccountAggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.AggregationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.AggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.AmiAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.AmiAggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.AwsEcrContainerAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.AwsEcrContainerAggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.BatchGetFindingDetailsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CancelFindingsReportResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CisStringFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CodeRepositoryAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CodeRepositoryAggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ContainerImageAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ContainerImageAggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Counts
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CoverageDateFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CoverageFilterCriteria
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CoverageMapFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CoverageNumberFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CoverageStringFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CreateCisScanConfigurationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CreateCisTargets
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CreateFilterResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.CreateFindingsReportResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.DelegatedAdmin
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.DeleteCisScanConfigurationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.DeleteFilterResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Destination
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.DisableDelegatedAdminAccountResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Ec2InstanceAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Ec2InstanceAggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.EnableDelegatedAdminAccountResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.Evidence
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.FindingDetail
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.FindingDetailsError
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.FindingTypeAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.FindingTypeAggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.GetDelegatedAdminAccountResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.GetFindingsReportStatusResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ImageLayerAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ImageLayerAggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.LambdaFunctionAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.LambdaFunctionAggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.LambdaLayerAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.LambdaLayerAggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ListCisScanConfigurationsFilterCriteria
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ListCisScanConfigurationsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ListCoverageResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ListCoverageStatisticsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ListDelegatedAdminAccountsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ListFiltersResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ListFindingAggregationsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ListFindingsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.PackageAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.PackageAggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.RepositoryAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.RepositoryAggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.SearchVulnerabilitiesFilterCriteria
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.SearchVulnerabilitiesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ServerlessFunctionAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.ServerlessFunctionAggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.SeverityCounts
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.SortCriteria
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.TagFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.TitleAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.TitleAggregationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.UpdateCisScanConfigurationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.UpdateCisTargets
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.UpdateFilterResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.VmInstanceAggregation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.inspector2.VmInstanceAggregationResponse
    :show-inheritance:


