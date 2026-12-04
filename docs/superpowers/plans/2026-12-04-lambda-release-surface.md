# Lambda Release Surface Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A caller can release a container-image Lambda function through botocraft models: update code, wait, update config, publish a version, create and move an alias (including weighted routing), list one function's versions, and delete, with no raw boto3.

**Architecture:** All changes are YAML in `botocraft/data/lambda/` plus handwritten classes in `botocraft/mixins/lambda_.py`, then `botocraft sync --service lambda`. `update_code` and `publish_version` are generated custom manager methods; `versions()` is a manager mixin; waiters, the `ImageConfig` fill and the version guard are a model mixin. `LambdaAlias` is a new primary model with a `pk` property and `FunctionName` set by decorators. No `botocraft.sync` change.

**Tech Stack:** botocraft YAML generator, pydantic v2, botocore waiters, pytest, `MagicMock`, botocore `Stubber`, moto (new test dependency).

**Spec:** `docs/adr/0006-lambda-release-surface-code-versions-aliases-waiters.md` is the design. The task brief is in the conversation. Open owner decisions are listed below.

## Global Constraints

- Container-image functions only: no zip, S3-code or layer handling beyond what exists.
- Never edit `botocraft/services/` (generated). Config in `botocraft/data/lambda/`; behavior in `botocraft/mixins/lambda_.py`. Do not change `botocraft.sync`; if it seems necessary, stop and ask.
- Use `.venv/bin/python`, `.venv/bin/pytest`, `.venv/bin/ruff`, `.venv/bin/mypy`. Add moto only with `uv add --group=test "moto[awslambda]"`.
- Regenerate with `.venv/bin/botocraft sync --service lambda` only. After every sync run `git status --short` and confirm the only changes outside the files the task lists are `botocraft/services/lambda_.py` and `doc/source/api/services/lambda_.rst`; anything else, stop and report drift.
- Mixin code is cohesive classes (helper classes, not loose function piles), with the AGENTS.md docstring contract and Napoleon `#:` comments on attributes and module globals.
- Tests are offline, use `123456789012` as the account, and set `AWS_DEFAULT_REGION` and fake credentials with `monkeypatch.setenv` (there is no conftest; pattern: `tests/services/test_bedrock_agentcore_control.py:34`).
- Model-level `save`, `delete` and `wait_until_*` call `self.objects.using(self.session)`, which builds a real boto3 client. In MagicMock and Stubber tests use `patch.object(LambdaFunction, "objects")` with `objects.using.return_value = manager` (pattern: `tests/services/test_amplify.py:336`).
- MagicMock tests that call `get()`/`update()` need `client.list_tags.return_value = {"Tags": {}}` and `client.update_function_configuration.return_value = function_payload()` (pattern: `tests/services/test_lambda.py:56-70`).
- Branch before committing; do not push. Do not invent a version number.

## Owner decisions (answered 2026-12-04)

1. Patch release: **0.37.1**, dated 2026-12-04 (patch over 0.37.0). Changelog entries come from the `changelog-generator` skill in Task 9.
2. Remove the `ImageConfig` parameter from `create()`/`update()` for a model field (approved; breaking, though a patch release by the owner's call, so the changelog says so plainly).
3. moto as a test dependency (approved).
4. `ValueError` from `save()`/`delete()` on a version-qualified `LambdaFunction` (approved).
5. Fix `Architectures` and `ImageConfig.Command/EntryPoint` defaults (approved). Cause: the 0.37.0 min-length rule checks the model's own shape, and `LambdaFunction` is built from output shape `FunctionConfiguration` with request shapes merged in. Fixing the rule in `botocraft.sync` needs separate approval; this work uses YAML overrides only.
6. `invoke` is **in scope** (the owner wants botocraft to act on existing resources, like ECS exec). Owner chose an unread stream (as S3 `contents()`), see ADR 0006 "Invoke".
7. Commit the ADR and this plan with Task 1 (approved).

## Review Focus

- Moving an alias fully to one version: `RoutingConfig=None` sends nothing (AWS keeps old weights); `AdditionalVersionWeights={}` sends the empty map.
- A version-qualified `LambdaFunction` (from `versions()` or `publish_version`): `.delete()` must not delete the whole function and `.save()` must not overwrite `$LATEST`.
- `fn.ImageConfig = None` or `= new` after a read is not overwritten by the response fill; `Command=[]` is sent as `[]`; an unset `Command`/`EntryPoint` is not sent.
- A waiter that times out or gets `ResourceNotFoundException` still raises `LambdaFunctionWaiterError`, with `status_reason is None`.
- Stale `RevisionId` after a wait: `update()` and alias `update()` send the model's `RevisionId`; the documented recipe re-reads with `get()`.
- `LambdaAlias.create()`/`update()` with no `FunctionName` raises `ValueError` before any boto3 call; `update()` result has `FunctionName` set.
- `create()` with generated defaults sends no `Architectures` (was `[]`, rejected by botocore).
- `invoke` leaves `Payload` unread (the caller reads it) and a function error (HTTP 200 with `FunctionError`) comes back as a response, not an exception; a dict payload is sent as JSON.

---

### Task 1: Branch, baseline, moto and generator spike

**Files:**
- Modify: `pyproject.toml`, `uv.lock` (via `uv add`)
- Create: `tests/services/test_lambda_release.py` (fixtures and smoke test)
- Commit also: `docs/adr/0006-lambda-release-surface-code-versions-aliases-waiters.md`, this plan.

**Interfaces:**
- Produces: fixtures `aws_env` (monkeypatch region and credentials), `lambda_client` (boto3 client inside `mock_aws`), `role_arn`, `manager(cls)` returning a manager bound to `lambda_client`, and `image_function` (a `LambdaFunction` created with `PackageType="Image"`, `Architectures=["x86_64"]` until Task 3 fixes the default).

- [ ] **Step 1:** `git switch -c feature/lambda-release-surface` (the ADR and plan are untracked; that is expected).
- [ ] **Step 2: Baseline.** Run `.venv/bin/pytest -q` and `make napoleon-gate`; record the failure list and the napoleon violation count in the task notes. The gate is already red at HEAD (15 violations outside lambda), so it is a baseline, not a regression.
- [ ] **Step 3:** `uv add --group=test "moto[awslambda]"`. Confirm `import moto` works and the diff to `uv.lock` does not change `botocore` or `boto3` pins; if it does, stop and report.
- [ ] **Step 4: Generator spike** (decides the ADR fallbacks now). In a scratch copy of `botocraft/data/lambda/` edits (reverted at the end of the step), add one custom method with a hidden argument and a required argument, an `extra_fields.FunctionName`, the `AliasConfiguration` model, and a secondary `InvocationResponse` (`force_create`, `alternate_name: LambdaInvocationResponse`), run `botocraft sync --service lambda`, and confirm the generated code has the expected signature, `dict[str, float]` for `AdditionalVersionWeights`, a typed streaming `Payload` (as S3 `GetObjectOutput.Body`), and imports cleanly. If the streaming member cannot be typed, Task 7 defines `LambdaInvocationResponse` as a `Boto3Model` in the mixin instead. Revert with `git checkout botocraft/data botocraft/services doc`. If hide+required fails, switch Task 2 to the mixin fallback (a handwritten `update_code` on `LambdaFunctionManagerMixin` with the same signature) and note it.
- [ ] **Step 5:** Write the fixtures and `test_moto_creates_image_function` (create through `LambdaFunctionManager.create(model, Code=FunctionCode(ImageUri=...))`, then `get()`). Run `.venv/bin/pytest tests/services/test_lambda_release.py -v`; expected 1 passed.
- [ ] **Step 6:** Commit `TEST: add moto and Lambda release fixtures`.

### Task 2: `update_code` and `publish_version`

**Files:**
- Modify: `botocraft/data/lambda/managers.yml` (two methods under `FunctionConfiguration`)
- Regenerated: `botocraft/services/lambda_.py`, `doc/source/api/services/lambda_.rst`
- Test: `tests/services/test_lambda_release.py`

**Interfaces:**
- Produces: `LambdaFunctionManager.update_code(FunctionName: str, ImageUri: str, *, Architectures: list[Literal["x86_64","arm64"]] | None = None, Publish: bool | None = None, DryRun: bool | None = None, RevisionId: str | None = None) -> LambdaFunction`
- Produces: `LambdaFunctionManager.publish_version(FunctionName: str, *, CodeSha256: str | None = None, Description: str | None = None, RevisionId: str | None = None) -> LambdaFunction`

- [ ] **Step 1: Write failing tests**
  - `test_update_code_sends_only_image_members`: `update_code("demo", "x/y:2", Publish=True, RevisionId="r1")` calls `client.update_function_code` with exactly `{"FunctionName":"demo","ImageUri":"x/y:2","Publish":True,"RevisionId":"r1"}`; the result is a `LambdaFunction` with `Tags is None`.
  - `test_update_code_requires_image_uri`: no `ImageUri` raises `TypeError`.
  - `test_publish_version_returns_numbered_function`: payload `Version: "3"`; `fn.Version == "3"`; kwargs contain only `FunctionName`; `fn.delete()` raises `ValueError` (guard arrives in Task 3, so mark `pytest.mark.xfail(strict=True)` here and remove the mark in Task 3).
  - `test_update_and_publish_in_moto`: with `image_function`, `update_code` then `publish_version` gives `Version == "1"`.
- [ ] **Step 2:** Run them; expected FAIL (`AttributeError: update_code`).
- [ ] **Step 3:** Add `update_code` (`boto3_name: update_function_code`, `response_attr: None`, no `return_type`; `args` hide `ZipFile`, `S3Bucket`, `S3Key`, `S3ObjectVersion`, `S3ObjectStorageMode`, `SourceKMSKeyArn`, `PublishTo`; `ImageUri.required: true`) and `publish_version` (`boto3_name: publish_version`, same, hide `PublishTo`). Follow `generator-yaml-pitfalls.md`.
- [ ] **Step 4:** `.venv/bin/botocraft sync --service lambda`; check the drift rule; confirm the generated signatures, that the return annotation is the quoted `"LambdaFunction"`, and that `ImageUri` reaches `client.update_function_code`.
- [ ] **Step 5:** Run the tests; expected 3 passed, 1 xfailed. Mutant: make `ImageUri` not required in the YAML, regenerate, confirm `test_update_code_requires_image_uri` fails, restore and regenerate.
- [ ] **Step 6:** Commit `FEATURE: add LambdaFunctionManager.update_code and publish_version`.

### Task 3: Model mixin, `ImageConfig` field, version guard and default fixes

**Files:**
- Modify: `botocraft/mixins/lambda_.py` (add `LambdaFunctionModelMixin`), `botocraft/data/lambda/models.yml` (`mixins:` and `extra_fields.ImageConfig` and `fields.Architectures` on `FunctionConfiguration`; `secondary.ImageConfig.fields` for `EntryPoint`/`Command`)
- Regenerated: services and docs
- Test: `tests/services/test_lambda_release.py`

**Interfaces:**
- Produces: `class LambdaFunctionModelMixin` with `@model_validator(mode="before") @classmethod _fill_image_config(cls, data: Any) -> Any`, and `save(self, **kwargs: Any) -> Any` and `delete(self) -> Any` that raise `ValueError` when `self.Version not in (None, "$LATEST")`, else call `super()`.
- Produces: `LambdaFunction.ImageConfig: LambdaImageConfig | None = None`; `create(model, Code, Publish=None, PublishTo=None, CodeSigningConfigArn=None)` and `update(model)` without an `ImageConfig` parameter; `LambdaFunction.Architectures` and `LambdaImageConfig.Command`/`EntryPoint` default `None`.

- [ ] **Step 1: Write failing tests**
  - `test_create_with_default_architectures_sends_none` (MagicMock): `create(LambdaFunction(FunctionName="d", Role=..., PackageType="Image"), Code=...)` sends no `Architectures` key.
  - `test_get_fills_image_config_from_response`: response `ImageConfigResponse={"ImageConfig":{"Command":["a.h"],"EntryPoint":["/e"],"WorkingDirectory":"/w"}}` gives those three values on `fn.ImageConfig`.
  - `test_response_with_only_error_leaves_image_config_none`.
  - `test_update_sends_only_set_image_members`: `fn.ImageConfig = LambdaImageConfig(Command=["b.h"])`; `update(fn)` sends `ImageConfig == {"Command":["b.h"]}` and never `ImageConfigResponse`.
  - `test_update_round_trips_read_image_config`: `get()` then `update()` with no edits sends the same three members.
  - `test_empty_command_is_sent_and_none_is_not`: `Command=[]` sends `{"Command": []}`; `Command=None` omits the key.
  - `test_assignment_is_not_clobbered`: after a read, `fn.ImageConfig = None` stays `None`; `= new` stays `new`; assigning `ImageConfigResponse` as a model instance does not raise.
  - `test_create_signature_has_no_image_config`: `inspect.signature` of `create` and `update` has no `ImageConfig`; `"ImageConfig" in fn.model_dump()` for an image function.
  - `test_create_sends_image_config_in_moto`: create with all three; `get()` shows them on `ImageConfig`.
  - `test_version_function_refuses_save_and_delete`: a model with `Version="2"`: `.save()` and `.delete()` raise `ValueError` and the client is untouched; with `$LATEST`, `.delete()` calls `delete_function` (patch `objects`). Remove the xfail from Task 2 and assert a `publish_version` result also raises on `.delete()`.
  - `test_manager_delete_version_passes_qualifier`: `manager.delete("demo", Qualifier="2")` calls `delete_function(FunctionName="demo", Qualifier="2")`.
- [ ] **Step 2:** Run; expected FAIL.
- [ ] **Step 3:** Implement the mixin: the validator fills `ImageConfig` only when the key is absent, accepts `ImageConfigResponse` as dict or model, and ignores an `Error`-only response; the guard methods as above. YAML: `mixins:` on `FunctionConfiguration` (RDS `DBInstance` precedent), `extra_fields.ImageConfig` (`python_type: '"LambdaImageConfig | None"'`, `default: None`), `fields.Architectures.default: None`, `secondary.ImageConfig.fields.{EntryPoint,Command}.default: None`.
- [ ] **Step 4:** `botocraft sync --service lambda`; drift check; confirm the `ImageConfig` parameter is gone and `data.get("ImageConfig")` is used.
- [ ] **Step 5:** Run these and `tests/services/test_lambda.py`; expected all pass. Mutant: make the validator fill unconditionally; `test_assignment_is_not_clobbered` must fail; restore.
- [ ] **Step 6:** Commit `FIX: Lambda create defaults; FEATURE: ImageConfig model field and version guard`.

### Task 4: `versions()` manager mixin

**Files:**
- Modify: `botocraft/mixins/lambda_.py` (add `LambdaFunctionManagerMixin`), `botocraft/data/lambda/managers.yml` (`mixins:` under `FunctionConfiguration`, no `versions` method entry)
- Test: `tests/services/test_lambda_release.py`

**Interfaces:**
- Produces: `LambdaFunctionManagerMixin.versions(self, FunctionName: str) -> PrimaryBoto3ModelQuerySet[LambdaFunction]`

- [ ] **Step 1: Write failing tests** (paginator mock as in `test_list_hydrates_tags_per_function`):
  - `test_versions_paginates_all_pages`: pages `[$LATEST, 1]` with a marker, then `[2]`; order is `["$LATEST","1","2"]`; `list_versions_by_function` receives `FunctionName="demo"`.
  - `test_versions_empty_page_with_marker_continues`.
  - `test_versions_empty_returns_queryset`: a `PrimaryBoto3ModelQuerySet` of length 0.
  - `test_versions_items_have_no_tag_calls`: `list_tags` not called; `Tags is None`; a numbered item's `.delete()` raises `ValueError`.
  - `test_versions_in_moto`: after two `publish_version` calls, `versions("f")` returns `$LATEST`, `1`, `2`.
- [ ] **Step 2:** Run; expected FAIL.
- [ ] **Step 3:** Implement with `self.client.get_paginator("list_versions_by_function")`, build `LambdaFunction` items, `self.sessionize(results)`, return `PrimaryBoto3ModelQuerySet(results)` even when empty. Pattern: `AgentCoreAgentRuntimeManagerMixin.list_versions` (`botocraft/mixins/bedrock_agentcore_control.py:163-202`). Import the model inside the method.
- [ ] **Step 4:** Wire in `managers.yml`; sync; drift check; confirm `LambdaFunctionManager` lists the mixin as a base.
- [ ] **Step 5:** Run; expected 5 passed. Mutant: `break` on empty pages; the marker test must fail; restore.
- [ ] **Step 6:** Commit `FEATURE: add LambdaFunctionManager.versions`.

### Task 5: Aliases

**Files:**
- Modify: `botocraft/data/lambda/models.yml` (primary `AliasConfiguration` → `LambdaAlias`; secondary `AliasRoutingConfiguration` → `LambdaAliasRoutingConfig`), `botocraft/data/lambda/managers.yml` (`AliasConfiguration` block), `botocraft/mixins/lambda_.py` (class `LambdaAliasFunctionName` and decorators `alias_set_function_name`, `alias_set_function_names`, `alias_require_function_name`)
- Test: `tests/services/test_lambda_release.py`

**Interfaces:**
- Produces: `LambdaAlias` with `AliasArn`, `Name`, `FunctionVersion`, `Description`, `RevisionId`, `RoutingConfig: LambdaAliasRoutingConfig | None`, `FunctionName: str | None = None`; `pk` property returning `OrderedDict(FunctionName=..., Name=...)` (primary-model precedent: amplify `Branch`, `botocraft/data/amplify/models.yml:87-94`). Note `primary_key: AliasArn` still drives `__hash__`.
- Produces: `LambdaAliasRoutingConfig.AdditionalVersionWeights: dict[str, float]` defaulting to `{}`.
- Produces: `LambdaAliasManager.create(model: LambdaAlias) -> LambdaAlias`, `.get(FunctionName: str, Name: str) -> LambdaAlias | None`, `.update(model: LambdaAlias) -> LambdaAlias`, `.delete(FunctionName: str, Name: str) -> None`, `.list(FunctionName: str, *, FunctionVersion: str | None = None) -> PrimaryBoto3ModelQuerySet[LambdaAlias]`. Every returned alias has `FunctionName` set. Decorators: `alias_set_function_name` on `get`; `alias_set_function_names` on `list`; `alias_require_function_name` on `create` and `update` (raises `ValueError`, then sets `FunctionName` on the result).

- [ ] **Step 1: Write failing tests**
  - `test_routing_config_default_is_empty_dict`.
  - `test_alias_create_sends_routing_dict`: `RoutingConfig(AdditionalVersionWeights={"2":0.1})` is sent as `{"AdditionalVersionWeights":{"2":0.1}}`; the result has `FunctionName == "f"`.
  - `test_alias_create_and_update_require_function_name`: `ValueError`, client not called.
  - `test_alias_update_empty_map_vs_none`: `AdditionalVersionWeights={}` sends `{"AdditionalVersionWeights": {}}`; `RoutingConfig=None` sends no `RoutingConfig` key.
  - `test_alias_update_sends_revision_id_and_sets_function_name`.
  - `test_alias_get_and_list_set_function_name`.
  - `test_alias_model_delete_uses_pk`: patch `objects`; `alias.delete()` calls `delete_alias(FunctionName="f", Name="live")`.
  - `test_alias_weights_in_moto`: create with `0.1`, `get` shows `{"2": 0.1}`; `update` to version `2` with `{}`. This asserts the moto result and also the kwargs through a `wraps=` spy; moto accepted `{}` in a scratch run, but treat the moto assertion as unverified and relax it if it fails.
- [ ] **Step 2:** Run; expected FAIL.
- [ ] **Step 3:** Author the YAML (primary `AliasConfiguration`: `alternate_name: LambdaAlias`, `primary_key: AliasArn`, `arn_key: AliasArn`, `name_key: Name`, `input_shapes: [CreateAliasRequest, UpdateAliasRequest]`, `extra_fields.FunctionName`, `properties.pk`; secondary `AliasRoutingConfiguration` with `alternate_name: LambdaAliasRoutingConfig`; manager block with `get_alias`, `list_aliases` (`response_attr: Aliases`), `create_alias`, `update_alias`, `delete_alias` (`return_type: None`, `response_attr: None`) and the decorators above). Follow `common-manager-patterns.md` for context-required get/list.
- [ ] **Step 4:** Sync; drift check; confirm generated signatures; `grep -n "LambdaAlias" botocraft/services/*.py` shows no other service defines the names.
- [ ] **Step 5:** Run; expected 8 passed. Mutant: make `update` drop empty dicts; the empty-map test must fail; restore.
- [ ] **Step 6:** Commit `FEATURE: add LambdaAlias and LambdaAliasManager`.

### Task 6: Waiters

**Files:**
- Modify: `botocraft/mixins/lambda_.py` (add `LambdaFunctionWaiter`, `LambdaFunctionWaiterError`, three methods on `LambdaFunctionModelMixin`)
- Test: `tests/services/test_lambda_release.py`

**Interfaces:**
- Produces: `class LambdaFunctionWaiterError(botocore.exceptions.WaiterError)` with `status_reason: str | None` and `status_reason_code: str | None`; `__init__(self, name, reason, last_response, status_reason=None, status_reason_code=None)` calls `super().__init__(name, reason, last_response)`.
- Produces: `class LambdaFunctionWaiter(manager)` with `wait(self, waiter_name: str, *, max_attempts: int | None = None, delay: int | None = None, **wait_kwargs: Any) -> None`.
- Produces on the model: `wait_until_updated(self, *, max_attempts: int | None = None, delay: int | None = None) -> None` (waiter `function_updated_v2`), `wait_until_active(...)` (`function_active_v2`), `wait_until_version_active(self, Qualifier: str | None = None, *, max_attempts=None, delay=None) -> None` (`published_version_active`; `Qualifier` defaults to `self.Version`). The first two pass `FunctionName`; the third passes `FunctionName` and `Qualifier`. A version-qualified model's `wait_until_updated`/`wait_until_active` check `$LATEST` only; the docs say so.

- [ ] **Step 1: Write failing tests** (botocore `Stubber` on a real boto3 lambda client, `objects` patched):
  - `test_wait_until_updated_polls_then_succeeds`: stub `get_function` `InProgress` then `Successful` under `Configuration.LastUpdateStatus`; returns `None`; only `GetFunction` is stubbed, so a wrong waiter name fails.
  - `test_wait_until_updated_failure_surfaces_reason`: `Failed` with `LastUpdateStatusReason="image deleted"` and `...Code="ImageDeleted"`; `LambdaFunctionWaiterError` is a `WaiterError`; both fields set and both strings in `str(exc)`.
  - `test_wait_until_active_failure_reads_state_reason`: `Configuration.StateReason`/`StateReasonCode`.
  - `test_wait_until_version_active_flat_response`: stub `get_function_configuration` with flat `State`; failure reads flat `StateReason`; `Qualifier` defaults to `self.Version` and reaches the call.
  - `test_waiter_config_only_non_none_keys`: spy the waiter; with both `None`, `wait` gets no `WaiterConfig` (or an empty one); with `delay=0` only `{"Delay": 0}`.
  - `test_wait_timeout_has_no_reason`: exactly `max_attempts` `InProgress` stubs with `max_attempts=2, delay=0`; `status_reason is None`, `status_reason_code is None`, `str(exc)` names the waiter and says why.
  - `test_wait_not_found_has_no_reason`: `ResourceNotFoundException` raises the subclass with `status_reason is None` even though botocore's `reason` holds the error text.
  - `test_waiters_pass_in_moto`: all three return `None`.
- [ ] **Step 2:** Run; expected FAIL.
- [ ] **Step 3:** Implement `LambdaFunctionWaiter.wait`: `self.manager.get_waiter(name)` then `waiter.wait(**wait_kwargs, WaiterConfig={...})` with only non-None keys (`MaxAttempts`, `Delay`); catch `WaiterError` and re-raise the subclass built from `exc.kwargs["name"]`, `exc.kwargs["reason"]` and `exc.last_response` (`WaiterError` does not expose `.name`/`.reason`). Read reason keys by per-waiter path (ADR "Waiters"), `None` when absent or when `last_response` has no `Configuration`/reason.
- [ ] **Step 4:** Sync; no generated diff expected; confirm.
- [ ] **Step 5:** Run; expected 8 passed. Mutant: read the flat key for `function_updated_v2`; the reason test must fail; restore.
- [ ] **Step 6:** Commit `FEATURE: add Lambda waiters`.

### Task 7: `invoke`

**Files:**
- Modify: `botocraft/mixins/lambda_.py` (`invoke` on `LambdaFunctionManagerMixin` and `LambdaFunctionModelMixin`; a `LambdaInvocationResponse` `Boto3Model` here only if Task 1 found the generator cannot type the streaming member), `botocraft/data/lambda/models.yml` (secondary `InvocationResponse` with `alternate_name: LambdaInvocationResponse` and `force_create: true`, otherwise nothing)
- Test: `tests/services/test_lambda_release.py`

**Interfaces:**
- Produces: `LambdaInvocationResponse` with `StatusCode: int | None`, `FunctionError: str | None`, `LogResult: str | None` (base64, as AWS returns it), `ExecutedVersion: str | None`, `Payload: StreamingBody | None` (unread; follow how S3 `GetObjectOutput.Body` is typed).
- Produces: `LambdaFunctionManagerMixin.invoke(self, FunctionName: str, *, Qualifier: str | None = None, Payload: bytes | str | Any = None, InvocationType: Literal["RequestResponse","Event","DryRun"] = "RequestResponse", LogType: Literal["None","Tail"] = "None", ClientContext: str | None = None) -> LambdaInvocationResponse`.
- Produces: `LambdaFunctionModelMixin.invoke(self, Payload: bytes | str | Any = None, *, Qualifier: str | None = None, InvocationType=..., LogType=..., ClientContext=None) -> LambdaInvocationResponse`; `Qualifier` defaults to `self.Version` when that is a number, else `None`.

- [ ] **Step 1: Write failing tests** (MagicMock client whose `invoke` returns a botocore `StreamingBody` over `io.BytesIO`; model tests patch `objects`):
  - `test_invoke_serializes_payload`: `{"a": 1}` sends `b'{"a": 1}'`; `str` and `bytes` pass through unchanged; `None` sends no `Payload` key.
  - `test_invoke_returns_unread_stream`: `response.Payload.read() == b'{"ok": true}'` (the stream was not read by `invoke`) and `StatusCode == 200`.
  - `test_invoke_function_error_is_a_response`: `FunctionError="Unhandled"` with status 200 returns a response and raises nothing.
  - `test_invoke_log_result_is_not_decoded`: `LogType="Tail"` returns the base64 string as AWS sent it.
  - `test_invoke_kwargs_only_set_members`: `Qualifier`, `ClientContext`, `InvocationType`, `LogType` reach the client; `None` members are omitted.
  - `test_invoke_event_type`: `InvocationType="Event"` (status 202) returns a response.
  - `test_model_invoke_uses_numeric_version_as_qualifier`: `Version="3"` sends `Qualifier="3"`; `$LATEST` sends none; an explicit `Qualifier` wins.
  - `test_client_error_propagates`: a `ClientError` is not wrapped.
- [ ] **Step 2:** Run; expected FAIL.
- [ ] **Step 3:** Implement per the Interfaces: a handwritten mixin method (it serializes the payload); build the response model from the boto response without touching `Payload`. The docstring says `invoke` runs the function and may have side effects, and that the caller reads and closes `Payload`. Pattern for an action on an existing resource: `ECSExecMixin.exec` (`botocraft/mixins/ecs.py:531`); pattern for an unread stream: S3 `contents()` and ADR 0004.
- [ ] **Step 4:** `botocraft sync --service lambda`; drift check.
- [ ] **Step 5:** Run; expected 8 passed. Mutant: make `invoke` read the payload; `test_invoke_returns_unread_stream` must fail; restore.
- [ ] **Step 6:** Commit `FEATURE: add Lambda invoke`.

### Task 8: Full release cycle against moto

**Files:**
- Test: `tests/services/test_lambda_release.py`

**Interfaces:**
- Consumes: everything from Tasks 2-6.

- [ ] **Step 1: Write `test_full_release_cycle_in_moto`**: create image function with all three `ImageConfig` members → `update_code` to `:2` → `wait_until_updated` → `get` → change `MemorySize` and `ImageConfig.Command` → `update` → `wait_until_updated` → `get` → `publish_version` (v1) → `wait_until_version_active` → alias `live` on v1 → second `update_code` → `wait_until_updated` → `get` → `publish_version` (v2) → `wait_until_version_active` → alias `update` with `{"2": 0.1}`, then `0.5` → alias `update` to `FunctionVersion="2"` with `{}` → `versions()` returns `$LATEST`,1,2 → demote alias to v1 → delete alias → delete function; the final `get` raises `ClientError` with code `ResourceNotFoundException`.
- [ ] **Step 2:** Run it; expected PASS. Where moto cannot prove a step, assert the kwargs on a `wraps=` spy and comment "moto limitation": a changed `ImageConfig.Command` on update, and alias `RevisionId` (moto never changes it, and accepts stale ids). Moto also lets a referenced version be deleted, which AWS refuses; do not assert on that.
- [ ] **Step 3:** Run `.venv/bin/pytest -q`; expected zero new failures against the Task 1 baseline.
- [ ] **Step 4:** Commit `TEST: Lambda release cycle against moto`.

### Task 9: Docs, changelog, quality gates and gauntlet

**Files:**
- Modify: `CHANGELOG.md`, `doc/source/changelog.rst` (new `0.37.1 (2026-12-04)` section, generated with the `changelog-generator` skill as the owner asked, then edited to match the existing reStructuredText style: `Breaking changes`, `Enhancements`, `Bugfixes` headings, double-backtick literals, no em-dash asides); `doc/source/api/mixins.rst` (new Lambda section with `autoclass` for `LambdaFunctionManagerMixin`, `LambdaFunctionModelMixin`, `LambdaFunctionWaiter`, `LambdaFunctionWaiterError`, `LambdaAliasFunctionName`, `LambdaInvokeResult`, `LambdaFunctionError`; the generated page does not list inherited mixin methods); the release recipe in `doc/source/overview/` (find the page that documents usage with `grep -rln "wait_until_stable" doc/source`; if none, add a short subsection to `doc/source/api/mixins.rst`). `_services_index.rst` already links `api/services/lambda_`, so no toctree change.
- Version files (`.bumpversion.cfg`, `pyproject.toml`, `botocraft/__init__.py`, `doc/source/conf.py`): hand-edit to `0.37.1`; do not run the bumpversion CLI.

- [ ] **Step 1:** Write the release recipe: set image (`update_code`), `wait_until_updated`, `get`, set config, `update`, `wait_until_updated`, `get`, `publish_version`, `wait_until_version_active`, alias `update`. State that waits return nothing and the model must be re-read for a fresh `RevisionId`.
- [ ] **Step 2:** Add the changelog entries, in `0.37.0` style. Breaking: `ImageConfig` parameter removed from `create()`/`update()` (now a model field); `save()`/`delete()` on a version-qualified function raise `ValueError`. Fixed: `create()` no longer sends `Architectures: []`; `LambdaImageConfig.Command`/`EntryPoint` default `None`. Enhancements: `update_code`, `publish_version`, `versions`, `LambdaAlias`, waiters, `LambdaFunctionWaiterError`, `invoke`. This is a patch release by the owner's decision, so the Breaking changes block says that the `ImageConfig` parameter is removed even though it is a patch.
- [ ] **Step 3:** `.venv/bin/ruff check` and `.venv/bin/ruff format --check` on touched files; `.venv/bin/mypy botocraft/mixins/lambda_.py tests/services/test_lambda_release.py`; `make napoleon-gate`. Compare against the Task 1 baseline; fix new findings and report pre-existing ones separately.
- [ ] **Step 4:** `graphify update .`.
- [ ] **Step 5:** Run the gauntlet (Tier 3, public API): failure model from Review Focus; full suite, types, lint, changed-code coverage on `botocraft/mixins/lambda_.py`, manual mutants (empty-map handling, version guard, flat-vs-nested reason key, fill-only-when-absent), and a final fresh rerun with the evidence table.
- [ ] **Step 6:** Commit `DOCS: changelog and docs for Lambda release surface`.
- [ ] **Step 7:** Final report: methods and signatures added; what moto could not cover (changed `ImageConfig` on update, `InProgress`/`Failed` waiter states, alias `RevisionId` change, delete of a referenced version); convention decisions; the ECS `wait_until_stable` bug (`get_waiter` takes no `WaiterConfig`).
