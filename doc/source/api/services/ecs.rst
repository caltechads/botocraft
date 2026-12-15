

ECS (ecs)
=========


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.ecs.CapacityProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.Cluster
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ContainerInstance
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.Daemon
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DaemonDeployment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DaemonRevision
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DaemonTaskDefinition
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ExpressGatewayService
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.Service
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceDeployment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceRevision
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.Task
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.TaskDefinition
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.TaskSet
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.ecs.CapacityProviderManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ecs.ClusterManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ecs.ContainerInstanceManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ecs.DaemonDeploymentManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ecs.DaemonManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ecs.DaemonRevisionManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ecs.DaemonTaskDefinitionManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ecs.ExpressGatewayServiceManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ecs.ServiceDeploymentManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ecs.ServiceManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ecs.ServiceRevisionManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ecs.TaskDefinitionManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ecs.TaskManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ecs.TaskSetManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.ecs.AdvancedConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.Attribute
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.AutoRepairConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.AutoScalingGroupProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.AwsVpcConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.CanaryConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.CapacityProviderStrategyItem
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.CapacityReservationRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ClusterConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ClusterServiceConnectDefaults
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ClusterSetting
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.Container
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ContainerDefinition
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ContainerDependency
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ContainerImage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ContainerInstanceHealthStatus
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ContainerInstanceResource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ContainerOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ContainerRestartPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DaemonCapacityProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DaemonContainerDefinition
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DaemonContainerImage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DaemonLinuxParameters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DaemonRevisionDetail
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DaemonVolume
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.Deployment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeploymentAlarms
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeploymentCircuitBreaker
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeploymentConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeploymentController
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeploymentEarlySuccessCriteria
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeploymentEphemeralStorage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeploymentLifecycleHook
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeploymentLifecycleHookDetail
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeploymentLifecycleHookTimeoutConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.Device
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.EBSTagSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSAcceleratorCountRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSAcceleratorTotalMemoryMiBRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSAttachment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSBaselineEbsBandwidthMbpsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSContainerDefinitionSecret
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSInstanceRequirementsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSManagedResources
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSMemoryGiBPerVCpuRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSMemoryMiBRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSNetworkBandwidthGbpsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSNetworkInterfaceCountRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSProxyConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSTag
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSTotalLocalStorageGBRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ECSVCpuCountRangeRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.EnvironmentFile
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.EphemeralStorage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ExecuteCommandConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ExecuteCommandLogConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ExpressGatewayContainer
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ExpressGatewayRepositoryCredentials
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ExpressGatewayScalingTarget
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ExpressGatewayServiceAwsLogsConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ExpressGatewayServiceConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ExpressGatewayServiceNetworkConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ExpressGatewayServiceStatus
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.FirelensConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.GatewayConnection
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.GatewayConnectionAlbResources
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.GatewayConnectionResources
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.GatewayConnector
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.GatewayConnectorDeregistrationDelay
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.GatewayConnectorFilters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.GatewayConnectorHealthCheck
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.GatewayConnectorHealthCheckMatcher
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.GpuDevice
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.HealthCheck
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.HookDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.HostEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.HostVolumeProperties
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.InferenceAccelerator
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.InferenceAcceleratorOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.InfrastructureOptimization
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.IngressPathSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.InstanceHealthCheckResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.InstanceLaunchTemplate
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.KernelCapabilities
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.KeyValuePair
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.LinearConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.LinuxParameters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.LoadBalancerConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.LogConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.LogDriverVolumeConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedAgent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedApplicationAutoScalingPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedAutoScaling
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedCertificate
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedIngressPath
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedInstancesLocalStorageConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedInstancesNetworkConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedInstancesProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedInstancesStorageConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedListener
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedListenerRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedLoadBalancer
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedLogGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedMetricAlarm
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedScalableTarget
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedScaling
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedSecurityGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedStorageConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ManagedTargetGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.MetricConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.MonitoringConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.MountPoint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.NetworkBinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.NetworkConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.NvidiaMpsAllocation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.PlacementConstraint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.PlacementStrategy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.PortMapping
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.RepositoryCredentials
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ResolvedConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ResourceRequirement
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.Rollback
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.RuntimePlatform
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.RuntimePlatformOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.Scale
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceConnectAccessLogConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceConnectClientAlias
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceConnectConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceConnectContainerConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceConnectService
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceConnectServiceResource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceConnectTestTrafficHeaderMatchRules
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceConnectTestTrafficHeaderRules
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceConnectTestTrafficRules
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceConnectTlsCertificateAuthority
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceConnectTlsConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceCurrentRevisionSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceDeploymentAlarms
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceDeploymentCircuitBreaker
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceEvent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceManagedEBSVolumeConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceRegistry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceRevisionLoadBalancer
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceRevisionOverrides
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceRevisionSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceRevisionVpcLatticeConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceVolumeConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.SharingStrategy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.SystemControl
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.TaskDefinitionPlacementConstraint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.TaskEphemeralStorage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.TaskOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ThresholdConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.TimeoutConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.Tmpfs
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.TrustedExecutionConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.TrustedExecutionSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.Ulimit
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.VersionInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.VolumeFrom
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.VpcLatticeAdvancedConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.VpcLatticeConfiguration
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



.. autopydantic_model:: botocraft.services.ecs.AutoScalingGroupProviderUpdate
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ClusterServiceConnectDefaultsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.CreateCapacityProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.CreateClusterResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.CreateExpressGatewayServiceResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.CreateManagedInstancesProviderConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.CreateServiceResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.CreateTaskSetResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.CreatedAt
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeleteCapacityProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeleteClusterResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeleteExpressGatewayServiceResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeleteServiceResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeleteTaskDefinitionsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeleteTaskSetResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DeregisterTaskDefinitionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DescribeCapacityProvidersResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DescribeClustersResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DescribeContainerInstancesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DescribeDaemonResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DescribeDaemonRevisionsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DescribeDaemonTaskDefinitionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DescribeExpressGatewayServiceResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DescribeServiceDeploymentsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DescribeServiceRevisionsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DescribeServicesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DescribeTaskDefinitionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DescribeTaskSetsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.DescribeTasksResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.Failure
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.InstanceLaunchTemplateUpdate
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ListClustersResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ListContainerInstancesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ListServiceDeploymentsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ListServicesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ListTaskDefinitionFamiliesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ListTaskDefinitionsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ListTasksResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.RegisterTaskDefinitionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.RunTaskResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.ServiceDeploymentBrief
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.StopServiceDeploymentResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.StopTaskResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.TaskManagedEBSVolumeConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.TaskManagedEBSVolumeTerminationPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.TaskVolumeConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.UpdateCapacityProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.UpdateClusterResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.UpdateManagedInstancesProviderConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.UpdateServiceResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecs.UpdateTaskSetResponse
    :show-inheritance:


