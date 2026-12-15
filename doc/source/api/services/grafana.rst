

grafana (grafana)
=================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.grafana.ManagedGrafanaServiceAccount
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.ManagedGrafanaServiceAccountToken
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.ManagedGrafanaWorkspace
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.grafana.ManagedGrafanaServiceAccountManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.grafana.ManagedGrafanaServiceAccountTokenManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.grafana.ManagedGrafanaWorkspaceManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.grafana.AuthenticationSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.ManagedGrafanaServiceAccountTokenWithKey
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.NetworkAccessConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.VpcConfiguration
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



.. autopydantic_model:: botocraft.services.grafana.AssertionAttributes
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.AssociateLicenseResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.AuthenticationDescription
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.AwsSsoAuthentication
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.CreateWorkspaceResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.CreateWorkspaceServiceAccountResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.CreateWorkspaceServiceAccountTokenResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.DeleteWorkspaceResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.DeleteWorkspaceServiceAccountResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.DeleteWorkspaceServiceAccountTokenResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.DescribeWorkspaceAuthenticationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.DescribeWorkspaceConfigurationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.DescribeWorkspaceResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.DisassociateLicenseResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.IdpMetadata
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.ListPermissionsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.ListVersionsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.ListWorkspaceServiceAccountTokensResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.ListWorkspaceServiceAccountsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.PermissionEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.RoleValues
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.SamlAuthentication
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.SamlConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.UpdateError
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.UpdateInstruction
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.UpdatePermissionsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.UpdateWorkspaceAuthenticationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.UpdateWorkspaceConfigurationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.UpdateWorkspaceResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.grafana.User
    :show-inheritance:


