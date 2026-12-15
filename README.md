<h1 align="center">
    <picture>
        <source media="(prefers-color-scheme: light)" srcset=".github/botocraft.png">
        <source media="(prefers-color-scheme: dark)" srcset=".github/botocraft-inverse.png">
        <img width="520" src=".github/botocraft.png" alt="botocraft">
    </picture>
</h1>
<p align="center">
    <a href="https://github.com/caltechads/botocraft/actions/workflows/tests.yml">
        <img src="https://github.com/caltechads/botocraft/actions/workflows/tests.yml/badge.svg" alt="Tests">
    </a>
    <!-- ponytail: static badges, bump with each release; switch to img.shields.io/pypi/v/botocraft for auto -->
    <a href="https://pypi.org/project/botocraft/">
        <img src="https://img.shields.io/badge/pypi-0.37.6-blue" alt="PyPI">
    </a>
    <a href="https://botocore.amazonaws.com/v1/documentation/api/latest/index.html">
        <img src="https://img.shields.io/badge/botocore-1.45.0-orange" alt="botocore 1.45.0">
    </a>
    <a href="https://pypi.org/project/botocraft/">
        <img src="https://img.shields.io/badge/python-3.10%20|%203.11%20|%203.12%20|%203.13%20|%203.14-blue" alt="Python">
    </a>
</p>

__AWS resources as Python objects, with Django-style managers and querysets, on top of boto3.__

boto3 gives you one client per service and a different calling convention for
every resource. `botocraft` gives you models you can get, change, save,
filter and follow. Same AWS API underneath, a lot less glue code on top.

📖 __Documentation__: <https://botocraft.readthedocs.io>

### 🔥 Why botocraft

- 🧱 __Object oriented.__ A `Service`, an `Instance` or a `Bucket` is a
  [pydantic](https://github.com/pydantic/pydantic) model. Read its fields,
  change them, call `save()` or `delete()`. Relations are properties:
  `service.task_definition`, `service.cluster`.
- 🧭 __One interface across services.__ boto3 makes you learn that ECS has
  `list_clusters` then `describe_clusters` (10 ARNs at a time), EC2 has only
  `describe_instances`, and S3 has `list_buckets` and a dozen `get_bucket_*`
  calls. In botocraft each resource has a manager with `get`, `list`,
  `create`, `update` and `delete` where AWS allows them.
- 📄 __Auto-paging.__ `list()` follows `NextToken` and batches the
  list-then-describe dance for you. You never write a paginator loop.
- 🔎 __Querysets.__ `list()` returns a Django-like queryset: `filter()`,
  `order_by()`, `first()`, `count()`, lookups like `__icontains`, `__in`,
  `__gt`, `__regex`, and tag filters.
- 🏷️ __Tags as a dict.__ `instance.tags["Environment"] = "prod"`, whatever
  tag shape the service's API uses.
- 🔄 __Stays current with AWS.__ Models and managers are generated from
  botocore's own service definitions, then extended by hand with the
  operations people actually need: scale a service, wait until it is stable,
  open an SSM tunnel to an instance, run ECS Exec.
- 🔑 __Multi-account friendly.__ `Model.objects.using(session)` returns a
  manager bound to any `boto3.Session`.

### 🆚 botocraft vs. bare boto3

Find the running EC2 instances tagged `Environment=prod`, newest first.

__boto3__

```python
import boto3

ec2 = boto3.client("ec2")
instances = []
for page in ec2.get_paginator("describe_instances").paginate(
    Filters=[
        {"Name": "instance-state-name", "Values": ["running"]},
        {"Name": "tag:Environment", "Values": ["prod"]},
    ]
):
    for reservation in page["Reservations"]:
        instances.extend(reservation["Instances"])
instances.sort(key=lambda i: i["LaunchTime"], reverse=True)
```

__botocraft__

```python
from botocraft.services import Instance

instances = (
    Instance.objects.list()
    .filter(State__Name="running", tags__Environment="prod")
    .order_by("-LaunchTime")
)
```

You get `Instance` objects back, not nested dicts, and they know how to
`save()`, `start`, `stop`, and reach their AMI, subnet and security groups.

### 👉 Getting started

```sh
pip install botocraft
```

Python 3.10 or newer. botocraft uses your normal boto3 credentials and region
configuration.

#### Example: ECS

```python
from botocraft.services import Cluster, Service

# list() pages through everything; no describe-in-chunks-of-10 loop
for cluster in Cluster.objects.list():
    print(cluster.clusterName)

# get a service, follow relations, scale it, wait for it to settle
service = Service.objects.get("my-service", cluster="my-cluster")
print(service.task_definition.family)
service.scale(4, wait=True)
print(service.is_stable)
```

#### Example: EC2 querysets

```python
from botocraft.services import Instance

instances = Instance.objects.list()          # every instance, all pages

running = instances.filter(State__Name="running")
big = running.filter(InstanceType__in=["m5.large", "m5.xlarge"])
prod = running.filter(tags__has_key="Environment", tags__Environment__icontains="prod")

print(prod.count())
print(prod.first().InstanceId)

# change a tag and save it back
instance = prod.first()
instance.tags["Reviewed"] = "2026-12-15"
instance.save()
```

A queryset is not lazy: `list()` fetches everything from AWS, and
`filter()`, `order_by()` and friends work on that result. See the
[queryset guide](https://botocraft.readthedocs.io/en/latest/overview/queryset.html)
for every lookup.

#### Example: another account

```python
import boto3
from botocraft.services import Service

session = boto3.Session(profile_name="prod", region_name="us-west-2")
service = Service.objects.using(session).get("my-service", cluster="my-cluster")
```

### ☁️ Supported AWS services

| | | |
|---|---|---|
| ACM | Amplify | Application Auto Scaling |
| Auto Scaling | Bedrock | Bedrock AgentCore |
| Bedrock AgentCore Control | Bedrock Runtime | CloudWatch |
| CloudWatch Logs | CodeBuild | CodeConnections |
| CodePipeline | Cognito Identity | Cognito User Pools |
| DataSync | DocumentDB | EC2 |
| ECR | ECS | EFS |
| ElastiCache | Elastic Load Balancing (Classic) | Elastic Load Balancing v2 |
| EventBridge | EventBridge Schemas | Grafana |
| IAM | Inspector2 | Kinesis |
| KMS | Lambda | OpenSearch |
| RDS | Route 53 | S3 |
| Secrets Manager | SES | SESv2 |
| SQS | SSM | STS |

Not everything in each service is modeled. Where a resource is missing, you
can still use the boto3 client directly, since botocraft is built on it.

### 📖 Documentation

Full docs at [botocraft.readthedocs.io](https://botocraft.readthedocs.io/en/latest/):
the service models, the [queryset guide](https://botocraft.readthedocs.io/en/latest/overview/queryset.html),
tags, sessions, ECS Exec, tunneling to private instances, the
[changelog](https://botocraft.readthedocs.io/en/latest/changelog.html), and how
to [add a service](https://botocraft.readthedocs.io/en/latest/runbook/authoring.html).

### 📌 Compatibility

- Python 3.10, 3.11, 3.12, 3.13 and 3.14
- `boto3` and `botocore` 1.35.58 or newer. The generated services are built
  against botocore 1.45.0.

### 🤝 Contributing

Models under `botocraft/services` are generated; change behavior in
`botocraft/mixins` and the service definitions in `botocraft/data`, then
regenerate. See the [contributing guide](https://botocraft.readthedocs.io/en/latest/runbook/contributing.html).
Issues and pull requests are welcome at
<https://github.com/caltechads/botocraft/issues>.
