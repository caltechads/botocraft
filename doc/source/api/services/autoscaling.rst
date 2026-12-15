

Auto Scaling (autoscaling)
==========================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.LaunchConfiguration
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.autoscaling.AutoScalingGroupManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.autoscaling.LaunchConfigurationManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingAcceleratorCountRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingAcceleratorTotalMemoryMiBRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingAvailabilityZoneDistribution
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingAvailabilityZoneImpairmentPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingBaselineEbsBandwidthMbsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingBaselinePerformanceFactorsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingBlockDeviceMapping
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingCapacityReservationSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingCapacityReservationTarget
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingCpuPerformanceFactorRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingInstanceLifecyclePolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingInstanceMaintenancePolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingInstanceMonitoring
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingInstanceReference
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingInstanceRequirements
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingInstanceReusePolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingInstancesDistribution
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingLaunchTemplate
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingLaunchTemplateSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingMemoryMiBRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingMixedInstancesPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingNetworkInterfaceCountRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingOperator
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingPerformanceFactorReferenceRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingRetentionTriggers
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingTagDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingTotalLocalStorageGBRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingWarmPoolConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.DistributionSegment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.EbsMapping
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.EnabledMetric
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.InstanceMetadataOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.LaunchTemplateOverrides
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.MemoryGiBPerVCpuRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.NetworkBandwidthGbpsRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.SuspendedProcess
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.TrafficSourceIdentifier
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.VCpuCountRequest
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



.. autopydantic_model:: botocraft.services.autoscaling.ActivityType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingActivity
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingGroupsType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingInstanceDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.AutoScalingInstancesType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.LaunchConfigurationsType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.autoscaling.LifecycleHookSpecification
    :show-inheritance:


