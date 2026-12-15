

EventBridge (events)
====================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.events.EventBus
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventTarget
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.events.EventBusManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.events.EventRuleManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.events.EventTargetManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.events.BatchArrayProperties
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.BatchRetryStrategy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsAppSyncParameters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsAwsVpcConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsBatchParameters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsCapacityProviderStrategyItem
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsDeadLetterConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsEcsParameters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsHttpParameters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsInputTransformer
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsKinesisParameters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsNetworkConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsPlacementConstraint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsPlacementStrategy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsRedshiftDataParameters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsRetryPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsRunCommandParameters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsSageMakerPipelineParameters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsSqsParameters
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.PutEventsRequestEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.RunCommandTarget
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.SageMakerPipelineParameter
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



.. autopydantic_model:: botocraft.services.events.CreateEventBusResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.DescribeRuleResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.EventsLogConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.ListEventBusesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.ListRuleNamesByTargetResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.ListRulesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.ListTargetsByRuleResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.PutEventsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.PutEventsResultEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.PutRuleResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.PutTargetsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.PutTargetsResultEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.RemoveTargetsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.RemoveTargetsResultEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.events.UpdateEventBusResponse
    :show-inheritance:


