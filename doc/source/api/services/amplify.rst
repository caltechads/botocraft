

Amplify (amplify)
=================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.amplify.AmplifyBranch
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.AmplifyWebhook
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.App
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.Artifact
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.BackendEnvironment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.DomainAssociation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.Job
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.amplify.AmplifyBranchManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.amplify.AmplifyWebhookManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.amplify.AppManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.amplify.ArtifactManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.amplify.BackendEnvironmentManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.amplify.DomainAssociationManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.amplify.JobManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.amplify.AmplifyCertificate
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.AmplifyStep
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.AmplifyWafConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.AutoBranchCreationConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.Backend
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.CacheConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.CreateDeploymentResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.CustomRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.JobConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.JobSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.ProductionBranch
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.SubDomain
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.SubDomainSetting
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



.. autopydantic_model:: botocraft.services.amplify.CertificateSettings
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.DeleteAppResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.DeleteBackendEnvironmentResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.DeleteBranchResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.DeleteDomainAssociationResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.DeleteWebhookResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.GenerateAccessLogsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.GetAppResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.GetArtifactUrlResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.GetBackendEnvironmentResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.GetBranchResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.GetDomainAssociationResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.GetJobResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.GetWebhookResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.ListAppsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.ListBranchesResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.ListDomainAssociationsResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.StartDeploymentResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.UpdateAppResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.UpdateBranchResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.UpdateDomainAssociationResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.amplify.UpdateWebhookResult
    :show-inheritance:


