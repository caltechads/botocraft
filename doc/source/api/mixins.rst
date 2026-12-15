.. _api_mixins:

Model and Manager extensions
============================

``botocraft`` provides a number of mixins and decorators that are used to extend
the functionality of the model and manager classes which are generated from
the ``botocore`` definitions and ``botocraft`` definitions.  These mixins and
decorators are used to:

- provide additional methods to those classes that are not provided by the AWS API
- implement those methods in a more useful way
- translate between what the AWS API provides and what we want to provide to the user.

.. note::

   The mixins and decorators are not intended to be used directly by the user.
   They are intended to be used by the botocraft code generator to generate the
   service and manager classes.


Models
------

.. autoclass:: botocraft.mixins.tags.TagsDict
   :members:
   :show-inheritance:

.. autopydantic_model:: botocraft.mixins.ecr.ImageInfo
   :members:
   :show-inheritance:
   :exclude-members: update_forward_refs, model_extra, model_fields_set, validate, schema_json, model_rebuild, model_post_init, model_parametrized_name, model_json_schema, copy, from_orm, dict, json, schema, schema_json

Base classes
------------

Every generated model and manager inherits from the classes below.  The
``Bases:`` line on each generated class links here, so this is where to find
the methods and attributes that the generated classes inherit.

.. autoclass:: botocraft.services.abstract.TransformMixin
   :members:

.. autopydantic_model:: botocraft.services.abstract.Boto3Model
   :members:
   :show-inheritance:

.. autopydantic_model:: botocraft.services.abstract.PrimaryBoto3Model
   :members:
   :show-inheritance:

.. autopydantic_model:: botocraft.services.abstract.ReadonlyPrimaryBoto3Model
   :members:
   :show-inheritance:

.. autoclass:: botocraft.services.abstract.Boto3ModelManager
   :members:
   :show-inheritance:

Decorators
----------

Application autoscaling
~~~~~~~~~~~~~~~~~~~~~~~

.. autofunction:: botocraft.mixins.application_autoscaling.scaling_policy_only

.. autofunction:: botocraft.mixins.application_autoscaling.scalable_target_only

.. autofunction:: botocraft.mixins.application_autoscaling.scheduled_action_only

EC2
~~~

.. autofunction:: botocraft.mixins.ec2.ec2_instances_only

.. autofunction:: botocraft.mixins.ec2.ec2_instance_only

ECR
~~~

.. autofunction:: botocraft.mixins.ecr.repo_list_images_ecr_images_only

.. autofunction:: botocraft.mixins.ecr.image_list_images_ecr_images_only

ECS
~~~

.. autofunction:: botocraft.mixins.ecs.ecs_services_only

.. autofunction:: botocraft.mixins.ecs.ecs_clusters_only

.. autofunction:: botocraft.mixins.ecs.ecs_task_definitions_only

.. autofunction:: botocraft.mixins.ecs.ecs_container_instances_only

.. autofunction:: botocraft.mixins.ecs.ecs_task_populate_taskDefinition

.. autofunction:: botocraft.mixins.ecs.ecs_task_populate_taskDefinitions

.. autofunction:: botocraft.mixins.ecs.ecs_tasks_only


Manager Mixins
--------------

Lambda
~~~~~~

.. autoclass:: botocraft.mixins.lambda_.LambdaFunctionManagerMixin
   :members:

EC2
~~~

.. autoclass:: botocraft.mixins.ec2.AMIManagerMixin
   :members:

.. autoclass:: botocraft.mixins.ec2.EC2TagsManagerMixin
   :members:


Model Mixins
------------

Lambda
~~~~~~

.. autoclass:: botocraft.mixins.lambda_.LambdaFunctionModelMixin
   :members:

.. autoclass:: botocraft.mixins.lambda_.LambdaAliasModelMixin
   :members:

.. autoclass:: botocraft.mixins.lambda_.LambdaFunctionWaiter
   :members:

.. autoclass:: botocraft.mixins.lambda_.LambdaFunctionWaiterError
   :members:

.. autoclass:: botocraft.mixins.lambda_.LambdaAliasFunctionName
   :members:

Any
~~~

.. autoclass:: botocraft.mixins.tags.TagsDictMixin
   :members:

Application AutoScaling
~~~~~~~~~~~~~~~~~~~~~~~

.. autoclass:: botocraft.mixins.application_autoscaling.ScalableTargetModelMixin
   :members:

AutoScaling
~~~~~~~~~~~

.. autoclass:: botocraft.mixins.autoscaling.AutoScalingGroupModelMixin
   :members:

EC2
~~~

.. autoclass:: botocraft.mixins.ec2.InstanceModelMixin
   :members:

.. autoclass:: botocraft.mixins.ec2.AMIModelMixin
   :members:

.. autoclass:: botocraft.mixins.ec2.SecurityGroupModelMixin
   :members:

RDS
~~~

.. autoclass:: botocraft.mixins.rds.RDSInstanceModelMixin
   :members:

DocumentDB
~~~~~~~~~~

.. autoclass:: botocraft.mixins.docdb.DocDBClusterModelMixin
   :members:

ElastiCache
~~~~~~~~~~~

.. autoclass:: botocraft.mixins.elasticache.CacheClusterModelMixin
   :members:

.. autoclass:: botocraft.mixins.elasticache.ReplicationGroupModelMixin
   :members:

ECR
~~~

.. autoclass:: botocraft.mixins.ecr.RepositoryMixin
   :members:

.. autoclass:: botocraft.mixins.ecr.ECRImageMixin
   :members:

ECS
~~~

.. autoclass:: botocraft.mixins.ecs.ECSExecMixin
   :members:

.. autoclass:: botocraft.mixins.ecs.ECSServiceModelMixin
   :members:

.. autoclass:: botocraft.mixins.ecs.ECSTaskModelMixin
   :members:

.. autoclass:: botocraft.mixins.ecs.ECSContainerInstanceModelMixin
   :members:

Lambda release recipe
~~~~~~~~~~~~~~~~~~~~~

To release a new container image of a Lambda function, shift an alias to it, and
keep every step consistent, wait after each change.  The ``wait_until_*`` methods
return nothing, so re-read the function with ``get()`` after each wait to get a
fresh ``RevisionId`` before the next write.

.. code-block:: python

   from botocraft.services import (
       LambdaAlias,
       LambdaAliasRoutingConfig,
       LambdaFunction,
       LambdaImageConfig,
   )

   name = "my-function"
   LambdaFunction.objects.update_code(name, ImageUri=image_uri)
   fn = LambdaFunction.objects.get(name)
   fn.wait_until_updated()
   fn = LambdaFunction.objects.get(name)
   current = fn.ImageConfig
   fn.ImageConfig = LambdaImageConfig(
       Command=["app.handler"],
       EntryPoint=current.EntryPoint if current else None,
       WorkingDirectory=current.WorkingDirectory if current else None,
   )
   LambdaFunction.objects.update(fn)
   fn.wait_until_updated()
   fn = LambdaFunction.objects.get(name)
   version = LambdaFunction.objects.publish_version(name)
   version.wait_until_version_active()
   alias = LambdaAlias.objects.get(name, "live")
   alias.FunctionVersion = version.Version
   alias.RoutingConfig = LambdaAliasRoutingConfig(AdditionalVersionWeights={})
   LambdaAlias.objects.update(alias)

``ImageConfig`` is replaced as a whole, so the recipe copies ``EntryPoint`` and
``WorkingDirectory`` from the value read back from AWS.  The final alias step
sends ``AdditionalVersionWeights={}`` in ``RoutingConfig`` to clear any canary
weights and move the alias fully to the new version; leaving ``RoutingConfig``
as ``None`` keeps the old weights.
A failed wait raises :py:class:`~botocraft.mixins.lambda_.LambdaFunctionWaiterError`.
