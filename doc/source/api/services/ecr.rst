

ECR (ecr)
=========


Primary Models
--------------

Primary models are models that you can act on directly. They are the models that
represent resources in the AWS service, and are acted on by the managers.



.. autopydantic_model:: botocraft.services.ecr.ECRImage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.Repository
    :show-inheritance:



Managers
--------

Managers work with the primary models to provide a high-level interface to the
AWS service. They are responsible for creating, updating, and deleting the
resources in the service, as well as any additional operations that are
available for those models.


.. autoclass:: botocraft.services.ecr.ECRImageManager
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.ecr.RepositoryManager
   :members:
   :show-inheritance:




Secondary Models
----------------

Secondary models are models that are used by the primary models to organize
their data. They are not acted on directly, but are used to describe the
structure of the fields in the primary models or other secondary models.



.. autopydantic_model:: botocraft.services.ecr.EncryptionConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.ImageIdentifier
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.ImageScanningConfiguration
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.ImageTagMutabilityExclusionFilter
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



.. autopydantic_model:: botocraft.services.ecr.BatchDeleteImageResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.BatchGetImageResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.CreateRepositoryResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.DeleteRepositoryResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.DescribeImageReplicationStatusResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.DescribeImageScanFindingsResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.DescribeRepositoriesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.ECRAttribute
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.EcrAwsEcrContainerImageDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.EcrCvssScore
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.EcrCvssScoreAdjustment
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.EcrCvssScoreDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.EcrPackageVulnerabilityDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.EcrRecommendation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.EcrRemediation
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.EcrResourceDetails
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.EcrVulnerablePackage
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.EnhancedImageScanFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.ImageFailure
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.ImageReplicationStatus
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.ImageScanFinding
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.ImageScanFindings
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.ImageScanStatus
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.ListImagesFilter
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.ListImagesResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.ListTagsForResourceResponse
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.Resource
    :show-inheritance:


.. autopydantic_model:: botocraft.services.ecr.ScoreDetails
    :show-inheritance:


