

CodeConnections (codeconnections)
=================================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.codeconnections.Connection
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.Host
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.RepositorySyncDefinition
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.SyncBlocker
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.SyncBlockerSummary
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.SyncConfiguration
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.codeconnections.ConnectionManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codeconnections.HostManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codeconnections.RepositorySyncDefinitionManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codeconnections.SyncBlockerManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codeconnections.SyncBlockerSummaryManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.codeconnections.SyncConfigurationManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.codeconnections.CodeConnectionsVpcConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.SyncBlockerContext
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



.. autopydantic_model:: botocraft.services.codeconnections.CreateConnectionOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.CreateHostOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.CreateSyncConfigurationOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.DeleteConnectionOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.DeleteHostOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.DeleteSyncConfigurationOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.GetConnectionOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.GetHostOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.GetSyncBlockerSummaryOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.GetSyncConfigurationOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.ListConnectionsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.ListHostsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.ListRepositorySyncDefinitionsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.ListSyncConfigurationsOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.UpdateSyncBlockerOutput
    :show-inheritance:


.. autopydantic_model:: botocraft.services.codeconnections.UpdateSyncConfigurationOutput
    :show-inheritance:


