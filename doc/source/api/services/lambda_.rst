

Lambda (lambda)
===============


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.lambda_.LambdaAlias
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaEventSourceMapping
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaFunction
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.lambda_.LambdaAliasManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.lambda_.LambdaEventSourceMappingManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.lambda_.LambdaFunctionManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.lambda_.EventSourceMappingLoggingConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.EventSourceMappingMetricsConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.FileSystemConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.FunctionRuntimeConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.ImageConfigError
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.KafkaSchemaRegistryAccessConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.KafkaSchemaRegistryConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.KafkaSchemaValidationConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaAcceleratorConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaAliasRoutingConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaAmazonManagedKafkaEventSourceConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaCapacityProviderConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaDeadLetterConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaDestinationConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaDocumentDBEventSourceConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaDurableConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaEnvironment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaEphemeralStorage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaFilterCriteria
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaFilterCriteriaError
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaFunctionVpcConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaImageConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaImageConfigResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaInvocationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaLoggingConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaManagedInstancesConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaOnFailure
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaOnSuccess
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaProvisionedPollerConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaRuntimeVersionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaS3FilesConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaScalingConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaSelfManagedEventSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaSelfManagedKafkaEventSourceConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaSnapStart
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaTenancyConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.RuntimeVersionError
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.SourceAccessConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.TracingConfigResponse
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



.. autopydantic_model:: botocraft.services.lambda_.DeleteFunctionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.FunctionCode
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.FunctionCodeLocationError
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaConcurrency
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaFunctionCodeLocation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaGetFunctionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaResolvedS3Object
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaTagsError
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.LambdaTracingConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.ListAliasesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.ListEventSourceMappingsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.lambda_.ListFunctionsResponse
    :show-inheritance:


