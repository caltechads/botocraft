

Bedrock AgentCore Control (bedrock-agentcore-control)
=====================================================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreAgentRuntime
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreAgentRuntimeEndpoint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreApiKeyCredentialProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreCodeInterpreter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreGateway
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreGatewayRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreGatewayTarget
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreHarness
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreHarnessEndpoint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreMemory
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreOauth2CredentialProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCorePaymentCredentialProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCorePolicyGeneration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.Policy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PolicyEngine
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PolicyGenerationAsset
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.bedrock_agentcore_control.AgentCoreAgentRuntimeEndpointManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.AgentCoreAgentRuntimeManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.AgentCoreApiKeyCredentialProviderManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.AgentCoreCodeInterpreterManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.AgentCoreGatewayManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.AgentCoreGatewayRuleManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.AgentCoreGatewayTargetManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.AgentCoreHarnessEndpointManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.AgentCoreHarnessManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.AgentCoreMemoryManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.AgentCoreOauth2CredentialProviderManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.AgentCorePaymentCredentialProviderManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.AgentCorePolicyGenerationManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.PolicyEngineManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.PolicyGenerationAssetManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.bedrock_agentcore_control.PolicyManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreCodeInterpreterCertificate
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreDocument
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreGatewayRuleAction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreNetworkConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCorePolicyGenerationResource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCorePortRange
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreS3Location
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreVpcConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentRuntimeArtifact
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AllowedPort
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AllowedWorkloadConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AmazonPayConfigurationOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ApiGatewayTargetConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ApiGatewayToolConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ApiGatewayToolFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ApiGatewayToolOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ApiKeyCredentialProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ApiSchemaConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AtlassianOauth2ProviderConfigOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AuthorizationData
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AuthorizerConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AuthorizingClaimMatchValueType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.BuildLifecycleHooks
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CapacityProviderConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CapacityProviderVolumeConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CedarPolicy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CertificateConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CertificateLocation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CircuitBreakerConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ClaimMatchValueType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.Code
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CodeConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CodeInterpreterNetworkConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CoinbaseCdpConfigurationOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.Condition
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ConfigurationBundleAction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ConfigurationBundleReference
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ConnectorConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ConnectorParameterOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ConnectorSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ConnectorTargetConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ConsolidationConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ContainerConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ContentConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CpuConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CredentialProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CredentialProviderConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CustomClaimValidationType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CustomConsolidationConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CustomExtractionConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CustomJWTAuthorizerConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CustomOauth2ProviderConfigOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CustomReflectionConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CustomTransformConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DomainOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.EfsAccessPointConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.EfsConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.EpisodicConsolidationOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.EpisodicExtractionOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.EpisodicReflectionConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.EpisodicReflectionOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ExtractionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ExtractionConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.Fallback
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.FallbackTarget
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.FallbackTriggers
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.FilesystemConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GatewayInterceptorConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GatewayPolicyEngineConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GatewayProtocolConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GithubOauth2ProviderConfigOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GoogleOauth2ProviderConfigOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessAfterInvocationHook
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessAfterToolCallHook
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessAgentCoreBrowserConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessAgentCoreCodeInterpreterConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessAgentCoreGatewayConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessAgentCoreMemoryConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessAgentCoreMemoryRetrievalConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessAgentCoreRuntimeEnvironment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessBedrockModelConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessBeforeInvocationHook
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessBeforeToolCallHook
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessDisabledMemoryConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessEnvironmentArtifact
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessEnvironmentProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessGatewayOutboundAuth
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessGeminiModelConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessHook
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessHookEventBridgeTarget
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessHookLambdaTarget
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessHookSnsTarget
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessHookTarget
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessInlineFunctionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessLiteLlmModelConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessManagedMemoryConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessMemoryConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessModelConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessOpenAiModelConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessRemoteMcpConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessRemoteMcpOutboundAuth
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessSkill
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessSkillAwsSkillsSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessSkillGitAuth
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessSkillGitSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessSkillS3Source
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessSlidingWindowConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessSummarizationConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessSystemContentBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessTool
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessToolConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessTruncationConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessTruncationStrategyConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HostingEnvironment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HttpApiSchemaConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HttpConnectorSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HttpConnectorTargetConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HttpPostLifecycleHookAction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HttpTargetConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.IamCredentialProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.IamPrincipal
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.IncludedOauth2ProviderConfigOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.IndexedKey
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.InferenceConnectorSource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.InferenceConnectorTargetConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.InferenceOperationConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.InferenceProviderTargetConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.InferenceTargetConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.InterceptorConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.InterceptorInputConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.InterceptorPayloadExclusionSelector
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.InterceptorPayloadFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.InvocationConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.KinesisResource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.KmsKeySourceType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.LambdaInterceptorConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.LambdaTransformConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.LifecycleConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.LifecycleHook
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.LifecycleHookAction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.LinkedinOauth2ProviderConfigOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.LinuxOperatingSystemConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.LlmExtractionConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MCPGatewayConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ManagedResourceDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ManagedVpcResource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MatchModelEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MatchModels
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MatchPaths
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MatchPrincipalEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MatchPrincipals
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.McpLambdaTargetConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.McpServerTargetConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.McpTargetConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.McpToolSchemaConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MemoryRecordSchema
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MemoryStrategy
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MessageBasedTrigger
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MetadataConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MetadataSchemaEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MicrosoftOauth2ProviderConfigOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ModelEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ModelMapping
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.NamespaceKeyEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.NamespaceKeyValidation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.NumberValidation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.OAuth2AuthorizationData
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.OAuthCredentialProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.Oauth2AuthorizationServerMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.Oauth2Discovery
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.Oauth2ProviderConfigOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.OnBehalfOfAuthenticationConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.OnBehalfOfTokenExchangeConfigType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.OperatingSystemConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PassthroughTargetConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PayPalConfigurationOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PaymentProviderConfigurationOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PolicyDefinition
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PolicyGenerationDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PolicyInformationProviderApiKeyCredentialProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PolicyInformationProviderCapability
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PolicyInformationProviderConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PolicyInformationProviderCredentialProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PolicyInformationProviderIamCredentials
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PolicyInformationProviderMethod
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PolicyInformationProviderParameterType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PolicyStatement
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PrivateEndpoint
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PrivateEndpointOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PrivateKeyJwtConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PrivateKeySource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ProtocolConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ProviderPrefix
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ReflectionConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.RequestHeaderConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ResourceConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ResponseStreamingConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.RouteToTargetAction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.RuntimeHooksConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.RuntimeMetadataConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.RuntimeTargetConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.S3BucketMountConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.S3CertificateConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.S3Configuration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.S3FilesAccessPointConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.S3FilesConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SalesforceOauth2ProviderConfigOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SecretsManagerCertificateConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SecretsManagerLocation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SelfManagedConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SelfManagedLatticeResource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SemanticConsolidationOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SemanticExtractionOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SensitiveJson
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SessionConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SessionStorageConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SlackOauth2ProviderConfigOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.StaticOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.StaticRoute
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.StickinessConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.StrategyConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.StreamDeliveryResource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.StreamDeliveryResources
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.StreamingConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.StringListValidation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.StringValidation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.StripeConfigurationOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.StripePrivyConfigurationOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SummaryConsolidationOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SvidCredentialProvider
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SystemManagedBlock
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.TargetConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.TargetTrafficSplitEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.TimeBasedTrigger
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.TokenBasedTrigger
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.TokenExchangeGrantTypeConfigType
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ToolDefinition
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ToolSchema
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ToolsFileSystemConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.TrafficSplitEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.TriggerCondition
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.Unit
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UserPreferenceConsolidationOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UserPreferenceExtractionOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.Validation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.WafConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.WeightedOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.WeightedRoute
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.WorkloadIdentityDetails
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



.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreCreatePolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreDeletePolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreGetPolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AgentCoreUpdatePolicyResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AmazonPayConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.AtlassianOauth2ProviderConfigInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CoinbaseCdpConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.Content
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CreateAgentRuntimeEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CreateAgentRuntimeResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CreateApiKeyCredentialProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CreateCodeInterpreterResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CreateGatewayResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CreateGatewayRuleResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CreateGatewayTargetResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CreateHarnessEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CreateHarnessResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CreateMemoryOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CreateOauth2CredentialProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CreatePaymentCredentialProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CreatePolicyEngineResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CreatePolicyInformationProviderConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CustomConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CustomConsolidationConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CustomExtractionConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CustomMemoryStrategyInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CustomOauth2ProviderConfigInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.CustomReflectionConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DeleteAgentRuntimeEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DeleteAgentRuntimeResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DeleteApiKeyCredentialProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DeleteCodeInterpreterResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DeleteGatewayResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DeleteGatewayRuleResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DeleteGatewayTargetResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DeleteHarnessEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DeleteHarnessResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DeleteMemoryOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DeleteMemoryStrategyInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DeleteOauth2CredentialProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DeletePaymentCredentialProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.DeletePolicyEngineResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.EpisodicMemoryStrategyInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.EpisodicOverrideConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.EpisodicOverrideConsolidationConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.EpisodicOverrideExtractionConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.EpisodicOverrideReflectionConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.EpisodicReflectionConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GetAgentRuntimeEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GetAgentRuntimeResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GetApiKeyCredentialProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GetCodeInterpreterResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GetGatewayResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GetGatewayRuleResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GetGatewayTargetResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GetHarnessEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GetHarnessResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GetMemoryOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GetOauth2CredentialProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GetPaymentCredentialProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GetPolicyEngineResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GetPolicyGenerationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GithubOauth2ProviderConfigInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.GoogleOauth2ProviderConfigInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessAgentCoreRuntimeEnvironmentRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessEnvironmentProviderRequest
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.HarnessSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.IncludedOauth2ProviderConfigInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.InvocationConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.LinkedinOauth2ProviderConfigInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListAgentRuntimeEndpointsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListAgentRuntimesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListApiKeyCredentialProvidersResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListCodeInterpretersResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListGatewayRulesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListGatewayTargetsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListGatewaysResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListHarnessEndpointsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListHarnessesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListOauth2CredentialProvidersResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListPaymentCredentialProvidersResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListPolicyEnginesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListPolicyGenerationAssetsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListPolicyGenerationSummariesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ListPolicySummariesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MemoryStrategyInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MessageBasedTriggerInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.MicrosoftOauth2ProviderConfigInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ModifyConsolidationConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ModifyExtractionConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ModifyInvocationConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ModifyMemoryStrategies
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ModifyMemoryStrategyInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ModifyReflectionConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ModifySelfManagedConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.ModifyStrategyConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.Oauth2ProviderConfigInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PayPalConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PaymentProviderConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PolicyGenerationSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.PolicySummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.RecordExpirySpecification
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SalesforceOauth2ProviderConfigInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SecretReference
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SelfManagedConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SemanticMemoryStrategyInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SemanticOverrideConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SemanticOverrideConsolidationConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SemanticOverrideExtractionConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SlackOauth2ProviderConfigInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.StartPolicyGenerationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.StripeConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.StripePrivyConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SummaryMemoryStrategyInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SummaryOverrideConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.SummaryOverrideConsolidationConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.TimeBasedTriggerInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.TokenBasedTriggerInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.TriggerConditionInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdateAgentRuntimeEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdateAgentRuntimeResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdateApiKeyCredentialProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdateGatewayResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdateGatewayRuleResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdateGatewayTargetResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdateHarnessEndpointResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdateHarnessResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdateMemoryOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdateOauth2CredentialProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdatePaymentCredentialProviderResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdatePolicyEngineResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdatePolicyInformationProviderConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdatedAuthorizerConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdatedDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdatedHarnessEnvironmentArtifact
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdatedHarnessMemoryConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdatedPolicyInformationProviderConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UpdatedPolicyInformationProviderUrl
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UserPreferenceMemoryStrategyInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UserPreferenceOverrideConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UserPreferenceOverrideConsolidationConfigurationInput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.bedrock_agentcore_control.UserPreferenceOverrideExtractionConfigurationInput
    :show-inheritance:


