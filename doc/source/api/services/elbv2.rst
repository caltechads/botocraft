

Elastic Load Balancing v2 (elbv2)
=================================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.elbv2.Listener
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.LoadBalancer
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.Rule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.TargetGroup
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.elbv2.ListenerManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.elbv2.LoadBalancerManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.elbv2.RuleManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.elbv2.TargetGroupManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.elbv2.Action
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.AuthenticateCognitoActionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.AuthenticateOidcActionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.AvailabilityZone
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.Certificate
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.ClientCertificateIdentityFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.ElbV2HostHeaderRewriteConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.ElbV2IpamPools
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.ElbV2QuicCidEncryption
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.ElbV2TargetGroupStickinessConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.ElbV2UrlRewriteConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.FixedResponseActionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.ForwardActionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.HostHeaderConditionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.HttpHeaderConditionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.HttpRequestMethodConditionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.JwtValidationActionAdditionalClaim
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.JwtValidationActionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.LoadBalancerAddress
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.LoadBalancerState
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.MutualAuthenticationAttributes
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.PathPatternConditionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.QueryStringConditionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.QueryStringKeyValuePair
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.RedirectActionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.ResponseCodeMatcher
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.RewriteConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.RuleCondition
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.RuleTransform
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.SourceIpConditionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.TargetDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.TargetGroupTuple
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



.. autopydantic_model:: botocraft.services.elbv2.AnomalyDetectionInfo
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.CreateListenerOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.CreateLoadBalancerOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.CreateRuleOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.CreateTargetGroupOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.DeleteListenerOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.DeleteLoadBalancerOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.DeleteRuleOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.DeleteTargetGroupOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.DescribeListenersOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.DescribeLoadBalancerAttributesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.DescribeLoadBalancersOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.DescribeRulesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.DescribeTargetGroupsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.DescribeTargetHealthOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.ElbV2AdministrativeOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.LoadBalancerAttribute
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.ModifyListenerOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.ModifyRuleOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.ModifyTargetGroupOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.SubnetMapping
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.TargetHealthDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elbv2.TargetHealthInfo
    :show-inheritance:


