---
status: accepted
---

# Lambda Release Surface: Code Updates, Versions, Aliases and Waiters

botocraft 0.37.0 can create, read, update and delete a Lambda function and an
event source mapping, but it cannot release a container-image function. A
release is: set the image, wait, set the configuration, wait, publish a
version, point an alias at it (instantly or by weighted traffic shift). The
release tool lambwright needs each of those steps through botocraft models. This
record fixes where each piece lives. `botocraft/services/lambda_.py` is
generated and is not edited. All changes are in `botocraft/data/lambda/*.yml`
and `botocraft/mixins/lambda_.py`, followed by `botocraft sync`.

Scope is container-image functions. No zip, S3-code or layer handling is added.

## Code update and publish: generated custom manager methods

`update_function_code` and `publish_version` both take a function name and
return the `FunctionConfiguration` shape, which is already the primary model
`LambdaFunction`. They are declared in `managers.yml` under
`FunctionConfiguration` as non-CRUD methods named `update_code` and
`publish_version`, with `response_attr: None` and `return_type: LambdaFunction`.
`update_code` hides the zip and S3 members (`ZipFile`, `S3Bucket`, `S3Key`,
`S3ObjectVersion`, `S3ObjectStorageMode`, `SourceKMSKeyArn`) and `PublishTo`, and
requires `ImageUri`. It keeps `Architectures`, `Publish`, `DryRun` and
`RevisionId`. The generator makes optional arguments keyword-only, so the call is
`update_code(FunctionName, ImageUri, *, Architectures=None, Publish=None,
DryRun=None, RevisionId=None)`. `return_type` is left out, so the generator emits
the quoted `"LambdaFunction"` itself (an unquoted name would fail at import,
because the managers are defined before the models). The result carries no `Tags`; `update()` behaves the same way, and
a caller who needs tags calls `get_function_configuration()`, which lists them.
`get()` is `GetFunction`; it returns the whole body and its own `Tags` map.

If the generator cannot express `hidden` plus `required` on one operation, the
fallback is a handwritten method on the manager mixin below. That is decided in
the first implementation task, not left open.

## Versions of one function: a manager mixin

The generator only emits a `PrimaryBoto3ModelQuerySet` for `list` and
`get_many`, so a generated `list_versions_by_function` would return a plain
list. `LambdaFunctionManagerMixin.versions(FunctionName)` pages
`list_versions_by_function` with the botocore paginator, never stops on an empty
page that still has a marker, builds `LambdaFunction` items, sessionizes them
and returns a `PrimaryBoto3ModelQuerySet`. This is the same shape as
`AgentCoreAgentRuntimeManagerMixin.list_versions`. The name is `versions`, not
`list_versions`, because it is discoverable next to `get` and `list` on the
manager the caller already holds. It is wired through `mixins:` in
`managers.yml`, with no matching `methods:` entry. The results of `versions()`
and `update_code` are not hydrated (no `list_tags` call): `Tags` keeps the model
default `[]`. The tag-hydrating decorators are not applied, so a listing of N
versions costs one call, not N+1.

A `LambdaFunction` returned by `versions()` or `publish_version` has a numeric
`Version` but the same primary key (`FunctionName`) as `$LATEST`. Left alone,
`.delete()` would delete the whole function and `.save()` would write that old
version's settings onto `$LATEST`. `LambdaFunctionModelMixin` therefore overrides
`save()` and `delete()` to raise `ValueError` when `Version` is set and is not
`$LATEST`. Deleting one version stays possible through the manager
(`delete(FunctionName, Qualifier=...)`).

## Aliases: a new primary model and manager

`AliasConfiguration` becomes the primary model `LambdaAlias` (the
`AliasConfiguration` name is not used by another botocraft service, but the
`Lambda` prefix matches `LambdaFunction`). Its manager is `LambdaAliasManager`
with `create`, `get`, `update`, `delete` and `list` backed by `create_alias`,
`get_alias`, `update_alias`, `delete_alias` and `list_aliases`. Every one of
these operations needs a `FunctionName`, which the `AliasConfiguration` response
does not contain. `FunctionName` is an `extra_fields` member of the model
(`str | None`, default `None`). Nothing in the generator fills a model field from a
call argument (ECS `TaskSet` does not do this; its `cluster` and `service` are
response fields), so decorators set it, the way `_hydrate_one` and
`_hydrate_many` set `Tags` for functions. A helper class `LambdaAliasFunctionName`
in `botocraft/mixins/lambda_.py` owns the logic and three decorators use it:
`alias_set_function_name` on `get` and `alias_set_function_names` on `list`
(both set `FunctionName` from the argument), and `alias_require_function_name`
on `create` and `update`, which raises `ValueError` before boto3 is called when
the model has no `FunctionName` (`create` and `update` read it from the model,
so a missing value would otherwise become a boto3 validation error) and also
stamps `FunctionName` on the result.

The primary key is `AliasArn` and `Name` is the name key, but the model defines
a `pk` property returning `OrderedDict(FunctionName=..., Name=...)`.
`PrimaryBoto3Model.delete` calls `manager.delete(**self.pk)` for an
`OrderedDict` pk, and `delete_alias` needs both values. The manager's `delete`
and `get` take `(FunctionName, Name)` as arguments; they do not read the model.
The generator's pk transformer cannot raise, so `LambdaAliasModelMixin.delete`
owns the check: it raises `ValueError` when `FunctionName` is unset, before the
pk is built.

`RoutingConfig` is `LambdaAliasRoutingConfig` (declared under `secondary:` with
the botocore shape key `AliasRoutingConfiguration` and that `alternate_name`) with
`AdditionalVersionWeights: dict[str, float]`. The botocore map shape has no
minimum length, so the default is an empty dict. **To move an alias fully onto
one version the caller must send an empty weights map, not omit `RoutingConfig`.**
`update()` serializes with `exclude_none=True`, so a model whose `RoutingConfig`
is `None` omits the member and AWS keeps the old weights. Setting
`RoutingConfig` to a model with `AdditionalVersionWeights={}` sends the empty
map and clears the weights. A test pins both behaviours at the boto layer,
because moto cannot tell them apart in a way that proves what was sent.

`update()` sends `RevisionId` from the model. A stale model therefore fails with
`PreconditionFailedException`, which is the behaviour that makes concurrent
alias moves safe, and the model must be re-read, not retried blindly.

## Waiters: a model mixin that follows the ECS convention

ECS puts `wait_until_stable(max_attempts, delay)` on the model and lets botocore
raise `WaiterError`. Lambda copies that shape (a model method, keyword
`max_attempts` and `delay`, a `WaiterError` on failure) but not the ECS code,
which is broken: it calls `get_waiter("services_stable", WaiterConfig=...)`, and
`Boto3ModelManager.get_waiter(self, name)` takes only a name, so it raises
`TypeError`. Lambda passes `WaiterConfig` to `waiter.wait()`, the valid botocore
form. The ECS bug is reported, not fixed here.
`LambdaFunctionModelMixin` adds
`wait_until_updated()`, `wait_until_active()` and
`wait_until_version_active(Qualifier=None)` (default `self.Version`), backed by `function_updated_v2`,
`function_active_v2` and `published_version_active`. Each takes keyword-only
`max_attempts` and `delay`, both defaulting to `None` so botocore's own waiter
defaults apply (they differ per waiter: 1s x 300 for the v2 waiters, 5s x 312
for `published_version_active`). The waiter config is passed to `wait()`.

The delegate that owns the call is a small class, `LambdaFunctionWaiter`,
constructed with the manager, so the three methods do not repeat the config and
error handling. On failure it re-raises `LambdaFunctionWaiterError`, a subclass of
`botocore.exceptions.WaiterError`, so code written for the ECS convention still
catches it. The subclass adds `status_reason` and `status_reason_code` and puts
them in the message. They come from a per-waiter path in `last_response`,
because the operations differ: `function_updated_v2` calls `GetFunction`, so the
keys are `Configuration.LastUpdateStatusReason` and
`Configuration.LastUpdateStatusReasonCode`; `function_active_v2` also calls
`GetFunction` and uses `Configuration.StateReason` and
`Configuration.StateReasonCode`; `published_version_active` calls
`GetFunctionConfiguration` and uses the flat `StateReason` and `StateReasonCode`.
`WaiterError` is also raised on timeout and on client errors such as
`ResourceNotFoundException`, where the reason is often absent or `last_response`
is an error dict with no `Configuration`. Both fields are `None` when the path is
absent, and the message then says why the waiter stopped.

Waiters return `None`, as ECS does. A model held across a wait can be stale in
`RevisionId`, so the documented release recipe re-reads the function with
`get_function_configuration()` after each wait and before the next `update()`.

## Image command: `ImageConfig` becomes a model field

Today `ImageConfig` is a method argument on `create()` and `update()` because it
exists only in the request shapes, while the model carries the read-side
`ImageConfigResponse` (which nests the real `ImageConfig`). Reading a function
back and updating it therefore loses the command unless the caller re-supplies
it. `ImageConfig: LambdaImageConfig | None` becomes an `extra_fields` member of
`LambdaFunction`, so `create()` and `update()` take it from the model like every
other setting. A `model_validator(mode="before")` in the model mixin fills it
from `ImageConfigResponse.ImageConfig` when AWS returns a function, so `get_function_configuration()`
followed by `update()` round-trips `Command`, `EntryPoint` and
`WorkingDirectory`. `ImageConfigResponse` stays, because it also carries `Error`.
`Boto3Model` sets `validate_assignment=True`, so the validator also runs on every
attribute assignment, with the full current state as input. It therefore fills
`ImageConfig` only when the `ImageConfig` key is absent (so `fn.ImageConfig = new`
and `fn.ImageConfig = None` are not overwritten), and accepts
`ImageConfigResponse` as either a dict (from AWS) or a model instance (on
assignment). Tests cover assignment.

This removes the `ImageConfig` keyword from `create()` and `update()`. Lambda
shipped in 0.37.0 one day before this record, so the break is small, but it is a
break and the changelog says so under "Breaking changes".

An explicit empty `Command` list is sent as an empty list. Passing `None` means
"unset" and AWS keeps the existing value. For that to be true the generated
defaults must change: `LambdaImageConfig.Command` and `EntryPoint` default to
`[]` today, so a model with only `Command` set also sends `EntryPoint: []`, and
`[]` cannot mean "unset". `models.yml` overrides both to `default: None`
(`secondary.ImageConfig.fields`). A list field needs a `python_type` without the
`builtins.` prefix for `= None` to take effect; a `default: None` alone still
generates `default_factory`. Likewise `AdditionalVersionWeights` generates as
`dict[str, float] | None` with an empty-dict default. `LambdaFunction.Layers` has
the same latent default issue and is left alone.

## Existing defect fixed on the way: `Architectures`

`LambdaFunction.Architectures` defaults to `[]` (`default_factory=list`) and
`create()` therefore sends `Architectures: []`, which botocore rejects
(`min length 1`). Creating a function with the generated defaults fails, image or
not (shown by a moto run). `models.yml` overrides it with `default: None` under
`fields`. The 0.37.0 "min length 1 defaults to `None`" rule missed it because
that rule checks whether the model's own shape is reachable from an operation
input, and `LambdaFunction` is built from the output shape
`FunctionConfiguration` with `CreateFunctionRequest` merged in through
`input_shapes`. Other primary models built the same way may have the same gap.
Fixing the rule is a `botocraft.sync` change and is proposed separately; it is
not part of this work. This is a bug fix to an already-released model and is listed under
"Fixed" in the changelog, with its own test. `LambdaFunction.update()` does not
send `Architectures`, so only `create()` changes.

## Invoke: an action on an existing resource

botocraft is not only a resource-definition tool: it acts on existing resources
(ECS `exec` on a task or service is the precedent, in `ECSExecMixin`). `invoke`
is such an action, for a post-release smoke check. It is handwritten, because
the caller may pass a Python value as the payload and `Invoke` returns a
streaming `Payload`.

`LambdaFunctionManagerMixin.invoke(FunctionName, *, Qualifier=None,
Payload=None, InvocationType="RequestResponse", LogType="None",
ClientContext=None) -> LambdaInvocationResponse`, and a model shortcut
`LambdaFunctionModelMixin.invoke(Payload=None, *, Qualifier=None, ...)` that
defaults `Qualifier` to `self.Version` when it is a number. `Payload` accepts
`bytes`, `str`, or any JSON-serializable value (serialized with `json.dumps`);
`None` sends no payload.

The return follows S3 `contents()` (ADR 0004): `LambdaInvocationResponse` carries
`StatusCode`, `FunctionError`, `LogResult` (as AWS returns it, base64),
`ExecutedVersion` and an **unread** `StreamingBody` as `Payload`. botocraft does
not read, decode or close it; the caller does. It is the botocore
`InvocationResponse` shape, generated as a secondary model with `force_create`
and `alternate_name: LambdaInvocationResponse` if the generator can type the
streaming member (as it does for S3 `GetObjectOutput`); otherwise it is a small
`Boto3Model` in `botocraft/mixins/lambda_.py`. Task 1 settles which.

A function error is not an exception: Lambda returns HTTP 200 with
`FunctionError` set, and the response reports it. A `ClientError` from the call
itself propagates unchanged. `invoke` runs the function's code and may have side
effects; the docstring says so.

Moto cannot run an image function without Docker, so `invoke` is tested at the
boto layer with a mocked client whose `Payload` is a botocore `StreamingBody`,
and a real `invoke` is not part of the moto cycle.

## Tests

Tests use pytest. Moto is not a dependency today and the existing service tests
use `MagicMock` and botocore `Stubber`. Moto is added with
`uv add --group=test "moto[awslambda]"` because the task requires a full-cycle
test against a real Lambda implementation. A scratch run against moto 5.2.6 and
botocore 1.44.18 showed:

- create with `PackageType=Image`, `ImageConfig`, `update_function_code`,
  `publish_version`, `create_alias`, `get_alias` and `update_alias` work, and
  an alias `RoutingConfig` round-trips on create and get;
- `list_versions_by_function` and the `function_updated_v2` and
  `published_version_active` waiters work, because moto reports every function as
  `Active` and `Successful` at once;
- `update_function_configuration` ignores a new `ImageConfig.Command`, so a moto
  test cannot prove `update()` sends it;
- moto never reports `InProgress` or `Failed`, so waiter polling and the failure
  path are not exercised.

Where moto cannot show behaviour, the test mocks the boto3 client (the pattern
in `tests/services/test_lambda.py`) and asserts the exact kwargs sent, and the
waiter tests drive a botocore `Stubber` through `InProgress` then `Successful`
and through `Failed`. Nothing is skipped.

## Consequences

- `LambdaFunction.update()` and `create()` lose the `ImageConfig` keyword.
- `LambdaFunction` gains an `ImageConfig` field, so `model_dump` now includes it
  for image functions.
- A `LambdaAlias` read from AWS has `FunctionName` set by botocraft, not by AWS.
- `save()` and `delete()` on a version-qualified `LambdaFunction` raise
  `ValueError`.
- The ECS `wait_until_stable` bug is found and left alone; it is out of scope.
- The generator behaviours assumed above (hidden plus required arguments on a
  custom method, `extra_fields` context on a new manager, `dict[str, float]`
  from the map shape) are confirmed by the first implementation task before any
  other work builds on them.
