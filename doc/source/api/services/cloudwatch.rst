

CloudWatch (cloudwatch)
=======================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.cloudwatch.AlarmMuteRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchAnomalyDetector
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchDashboard
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchInsightRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchMetric
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchMetricStream
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CompositeAlarm
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.MetricAlarm
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.OTelEnrichmentStatus
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.cloudwatch.AlarmMuteRuleManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.cloudwatch.CloudWatchAnomalyDetectorManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.cloudwatch.CloudWatchDashboardManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.cloudwatch.CloudWatchInsightRuleManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.cloudwatch.CloudWatchMetricManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.cloudwatch.CloudWatchMetricStreamManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.cloudwatch.CompositeAlarmManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.cloudwatch.MetricAlarmManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.cloudwatch.OTelEnrichmentStatusManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchActionConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchAlarmMuteRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchAlarmMuteSchedule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchAlarmMuteTargets
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchAlarmPromQLCriteria
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchAlarmTagsPropagation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchAnomalyDetectorConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchDimension
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchEntity
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchEvaluationCriteria
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchEvaluationWindow
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchMetricCharacteristics
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchMetricDataQuery
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchMetricMathAnomalyDetector
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchMetricStat
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchSingleMetricAnomalyDetector
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchSlidingWindow
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchWallClockWindow
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchWarmUpConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.EntityMetricData
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.LabelOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.MetricDatum
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.OTelEnrichmentMetricSelector
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.Range
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.StatisticSet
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



.. autopydantic_model:: botocraft.services.cloudwatch.AlarmHistoryItem
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchMetricStreamFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchMetricStreamStatisticsConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchScheduledQueryConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.CloudWatchTag
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.DeleteDashboardsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.DeleteInsightRulesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.DeleteMetricStreamOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.DescribeAlarmHistoryOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.DescribeAlarmsForMetricOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.DescribeAlarmsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.DescribeAnomalyDetectorsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.DimensionFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.DisableInsightRulesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.EnableInsightRulesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.GetAlarmMuteRuleOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.GetDashboardOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.GetMetricStreamOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.ListAlarmMuteRulesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.ListDashboardsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.ListMetricStreamsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.ListMetricsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.LogAlarm
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.MetricStreamStatisticsMetric
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.PartialFailure
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.ScheduleConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.StartMetricStreamsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.StartOTelEnrichmentOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.StopMetricStreamsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cloudwatch.StopOTelEnrichmentOutput
    :show-inheritance:


