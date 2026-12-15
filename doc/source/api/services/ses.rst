

SES (ses)
=========


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.ses.SESConfigurationSet
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESCustomVerificationEmailTemplate
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESIdentity
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESReceiptFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESReceiptRuleSet
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESTemplate
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.ses.SESConfigurationSetManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ses.SESCustomVerificationEmailTemplateManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ses.SESIdentityManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ses.SESReceiptFilterManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ses.SESReceiptRuleSetManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ses.SESTemplateManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.ses.CloudWatchDimensionConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.EventDestination
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.ReceiptAction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.ReceiptIpFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.ReceiptRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESAddHeaderAction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESBody
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESBounceAction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESBulkEmailDestination
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESBulkEmailDestinationStatus
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESCloudWatchDestination
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESConnectAction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESContent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESDeliveryOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESDestination
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESKinesisFirehoseDestination
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESLambdaAction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESMessageTag
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESRawMessage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESReputationOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESS3Action
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESSNSAction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESSNSDestination
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESStopAction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESTrackingOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESWorkmailAction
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



.. autopydantic_model:: botocraft.services.ses.DeleteReceiptFilterResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.DeleteReceiptRuleSetResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.DeleteTemplateResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.GetCustomVerificationEmailTemplateResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.GetTemplateResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.ListCustomVerificationEmailTemplatesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.ListIdentitiesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.ListReceiptFiltersResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.ListReceiptRuleSetsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.ListTemplatesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESDeleteConfigurationSetResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.SESListConfigurationSetsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ses.TemplateMetadata
    :show-inheritance:


