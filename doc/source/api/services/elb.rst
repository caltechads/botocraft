

Elastic Load Balancing (elb)
============================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.elb.ClassicELB
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.elb.ClassicELBManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.elb.AppCookieStickinessPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.BackendServerDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ClassicELBHealthCheck
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ClassicELBInstance
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ClassicELBListener
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ClassicELBPolicies
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ClassicELBSourceSecurityGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.LBCookieStickinessPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ListenerDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.PolicyAttribute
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



.. autopydantic_model:: botocraft.services.elb.AddAvailabilityZonesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.AddTagsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.AdditionalAttribute
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ApplySecurityGroupsToLoadBalancerOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.AttachLoadBalancerToSubnetsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ClassicELBAccessLog
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ClassicELBConnectionDraining
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ClassicELBConnectionSettings
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ClassicELBCrossZoneLoadBalancing
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ClassicELBInstanceState
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ClassicELBLoadBalancerAttributes
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ClassicELBTagDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ConfigureHealthCheckOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.CreateLoadBalancerListenerOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.CreateLoadBalancerPolicyOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.DeleteAccessPointOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.DeleteLoadBalancerListenerOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.DeleteLoadBalancerPolicyOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.DeregisterEndPointsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.DescribeAccessPointsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.DescribeClassicELBAttributesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.DescribeEndPointStateOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.DescribeLoadBalancerPoliciesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.DescribeLoadBalancerPolicyTypesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.DescribeTagsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.DetachLoadBalancerFromSubnetsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.ModifyLoadBalancerAttributesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.PolicyAttributeDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.PolicyAttributeTypeDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.PolicyDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.PolicyTypeDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.RegisterEndPointsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.RemoveAvailabilityZonesOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.RemoveTagsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.SetLoadBalancerListenerSSLCertificateOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.SetLoadBalancerPoliciesForBackendServerOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.SetLoadBalancerPoliciesOfListenerOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.elb.TagKeyOnly
    :show-inheritance:


