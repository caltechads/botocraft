

Cognito Identity Provider (cognito-idp)
=======================================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.cognito_idp.CognitoGroup
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CognitoIdentityProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CognitoResourceServer
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CognitoUser
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CognitoUserPool
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CognitoUserPoolClient
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CognitoUserPoolDomain
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.cognito_idp.CognitoGroupManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.cognito_idp.CognitoIdentityProviderManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.cognito_idp.CognitoResourceServerManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.cognito_idp.CognitoUserManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.cognito_idp.CognitoUserPoolClientManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.cognito_idp.CognitoUserPoolDomainManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.cognito_idp.CognitoUserPoolManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.cognito_idp.AccountRecoverySettingType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.AcrLevelConfigType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.AdminCreateUserConfigType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.AdvancedSecurityAdditionalFlowsType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.AnalyticsConfigurationType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.AttributeType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CustomDomainConfigType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CustomEmailLambdaVersionConfigType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CustomSMSLambdaVersionConfigType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.DcrConfigurationType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.DeviceConfigurationType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.EmailConfigurationType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.EumsSmsConfigurationType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.FailoverType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.InboundFederationLambdaType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.IssuerConfigurationType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.KeyConfigurationType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.LambdaConfigType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.MFAOptionType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.MessageTemplateType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.NumberAttributeConstraintsType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.PasswordPolicyType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.PreTokenGenerationVersionConfigType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.RecoveryOptionType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.RefreshTokenRotationType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.ResourceServerScopeType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.RoutingType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.SchemaAttributeType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.SignInPolicyType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.SmsConfigurationType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.StringAttributeConstraintsType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.TokenValidityUnitsType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.UserAttributeUpdateSettingsType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.UserPoolAddOnsType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.UserPoolPolicyType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.UsernameConfigurationType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.VerificationMessageTemplateType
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



.. autopydantic_model:: botocraft.services.cognito_idp.AdminCreateUserResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.AdminDisableUserResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.AdminEnableUserResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.AdminGetUserResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.AdminResetUserPasswordResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.AdminSetUserPasswordResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CognitoCreateGroupResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CognitoGetGroupResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CognitoListGroupsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CognitoListUsersResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CreateIdentityProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CreateResourceServerResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CreateUserPoolClientResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.CreateUserPoolResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.DeleteUserPoolDomainResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.DescribeIdentityProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.DescribeResourceServerResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.DescribeUserPoolClientResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.DescribeUserPoolDomainResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.DescribeUserPoolResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.ListIdentityProvidersResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.ListResourceServersResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.ListUserPoolClientsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.ListUserPoolsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.ProviderDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.UpdateGroupResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.UpdateIdentityProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.UpdateResourceServerResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.UpdateUserPoolClientResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.UserPoolClientDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.cognito_idp.UserPoolDescriptionType
    :show-inheritance:


