

Application Auto Scaling (application-autoscaling)
==================================================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.application_autoscaling.ScalableTarget
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.ScalingPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.ScheduledAction
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.application_autoscaling.ScalableTargetManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.application_autoscaling.ScalingPolicyManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.application_autoscaling.ScheduledActionManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.application_autoscaling.Alarm
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.ApplicationAutoscalingCustomizedMetricSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.ApplicationAutoscalingPredefinedMetricSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.ApplicationAutoscalingPredictiveScalingPolicyConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.ApplicationAutoscalingScalableTargetAction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.ApplicationAutoscalingStepScalingPolicyConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.ApplicationAutoscalingSuspendedState
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.ApplicationAutoscalingTargetTrackingScalingPolicyConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.MetricDimension
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.PredictiveScalingCustomizedMetricSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.PredictiveScalingMetric
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.PredictiveScalingMetricDataQuery
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.PredictiveScalingMetricDimension
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.PredictiveScalingMetricSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.PredictiveScalingMetricStat
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.PredictiveScalingPredefinedLoadMetricSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.PredictiveScalingPredefinedMetricPairSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.PredictiveScalingPredefinedScalingMetricSpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.StepAdjustment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.TargetTrackingMetric
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.TargetTrackingMetricDataQuery
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.TargetTrackingMetricDimension
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.TargetTrackingMetricStat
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



.. autopydantic_model:: botocraft.services.application_autoscaling.DeleteScalingPolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.DeleteScheduledActionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.DeregisterScalableTargetResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.DescribeScalableTargetsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.DescribeScalingPoliciesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.DescribeScheduledActionsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.PutScalingPolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.application_autoscaling.RegisterScalableTargetResponse
    :show-inheritance:


