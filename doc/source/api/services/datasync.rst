

DataSync (datasync)
===================


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.datasync.DataSyncAgent
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncLocationAzureBlob
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncLocationEfs
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncLocationFsxLustre
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncLocationFsxOntap
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncLocationFsxOpenZfs
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncLocationFsxWindows
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncLocationHdfs
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncLocationNfs
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncLocationObjectStorage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncLocationS3
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncLocationSmb
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncTask
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncTaskExecution
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.datasync.DataSyncAgentManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.datasync.DataSyncLocationAzureBlobManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.datasync.DataSyncLocationEfsManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.datasync.DataSyncLocationFsxLustreManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.datasync.DataSyncLocationFsxOntapManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.datasync.DataSyncLocationFsxOpenZfsManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.datasync.DataSyncLocationFsxWindowsManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.datasync.DataSyncLocationHdfsManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.datasync.DataSyncLocationNfsManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.datasync.DataSyncLocationObjectStorageManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.datasync.DataSyncLocationS3Manager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.datasync.DataSyncLocationSmbManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.datasync.DataSyncTaskExecutionManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.datasync.DataSyncTaskManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.datasync.AzureFederatedIdentityConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.AzureOidcConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncCmkSecretConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncCustomSecretConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncEc2Config
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncFilterRule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncFsxProtocol
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncManagedSecretConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncManifestConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncNfsMountOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncOnPremConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncPlatform
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncPrivateLinkConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncQopConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncReportResult
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncS3Config
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncSmbMountOptions
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncTaskExecutionResultDetail
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncTaskReportConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncTaskSchedule
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncTaskScheduleDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.FsxProtocolNfs
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.FsxProtocolSmb
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.GoogleOidcConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.HdfsNameNode
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.ObjectStorageExternalIdentityConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.ObjectStorageFederatedIdentityConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.ReportDestination
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.ReportDestinationS3
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.ReportOverride
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.ReportOverrides
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.S3ManifestConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.SourceManifestConfig
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.TaskExecutionFilesFailedDetail
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.TaskExecutionFilesListedDetail
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.TaskExecutionFoldersFailedDetail
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.TaskExecutionFoldersListedDetail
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



.. autopydantic_model:: botocraft.services.datasync.AgentListEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.AzureBlobSasConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.CancelTaskExecutionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.CreateAgentResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.CreateLocationAzureBlobResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.CreateLocationEfsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.CreateLocationFsxLustreResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.CreateLocationFsxOntapResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.CreateLocationFsxOpenZfsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.CreateLocationFsxWindowsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.CreateLocationHdfsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.CreateLocationNfsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.CreateLocationObjectStorageResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.CreateLocationS3Response
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.CreateLocationSmbResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.CreateTaskResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DataSyncListTasksResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DeleteAgentResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DeleteLocationResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.DeleteTaskResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.FsxUpdateProtocol
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.FsxUpdateProtocolSmb
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.ListAgentsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.ListLocationsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.ListTaskExecutionsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.LocationFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.LocationListEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.StartTaskExecutionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.TagListEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.TaskExecutionListEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.TaskFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.TaskListEntry
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.UpdateAgentResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.UpdateLocationAzureBlobResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.UpdateLocationEfsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.UpdateLocationFsxLustreResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.UpdateLocationFsxOntapResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.UpdateLocationFsxOpenZfsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.UpdateLocationFsxWindowsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.UpdateLocationHdfsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.UpdateLocationNfsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.UpdateLocationObjectStorageResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.UpdateLocationS3Response
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.UpdateLocationSmbResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.UpdateTaskExecutionResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.datasync.UpdateTaskResponse
    :show-inheritance:


