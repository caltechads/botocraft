

Kinesis (kinesis)
=================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.kinesis.KinesisConsumer
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kinesis.KinesisShard
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kinesis.KinesisStream
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.kinesis.KinesisConsumerManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.kinesis.KinesisShardManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.kinesis.KinesisStreamManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.kinesis.HashKeyRange
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kinesis.KinesisEnhancedMetrics
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kinesis.KinesisRecord
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kinesis.KinesisStreamModeDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kinesis.KinesisWarmThroughput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kinesis.SequenceNumberRange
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



.. autopydantic_model:: botocraft.services.kinesis.ConsumerDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kinesis.DescribeStreamConsumerOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kinesis.DescribeStreamSummaryOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kinesis.ListStreamConsumersOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kinesis.ListStreamsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kinesis.StreamDescriptionSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kinesis.UpdateShardCountOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.kinesis.UpdateStreamWarmThroughputOutput
    :show-inheritance:


