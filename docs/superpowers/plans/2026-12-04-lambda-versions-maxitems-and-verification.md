# Lambda `versions()` MaxItems and Verification Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Finish the per-function Lambda version listing the owner asked for (`MaxItems`, documented `$LATEST` handling, full test coverage) and prove the `ImageConfig` round trip and waiter-failure reasons with tests.

**Architecture:** `LambdaFunctionManager.versions()` already exists (commit `9e0bef8`, shipped in the 0.37.1 changelog) as a hand-written manager mixin in `botocraft/mixins/lambda_.py`, attached by 3 lines in `botocraft/data/lambda/managers.yml`. This plan adds one keyword argument to that mixin and the missing tests. No YAML change is needed, so regeneration must produce a zero diff, which is itself a check.

**Tech Stack:** pydantic v2, botocore paginator and `Stubber`, moto (already a test dependency), pytest.

**Spec:** The task brief (conversation, 2026-12-04) and `docs/adr/0006-lambda-release-surface-code-versions-aliases-waiters.md`. Earlier plan: `docs/superpowers/plans/2026-12-04-lambda-release-surface.md`.

## What the repo already has (verified 2026-12-04, 80 Lambda tests pass)

| Brief item | State at HEAD `b65fbfc` |
|---|---|
| `versions(FunctionName)` returning `PrimaryBoto3ModelQuerySet[LambdaFunction]` | Exists, paginates, **includes `$LATEST`**, no `MaxItems` |
| Name/location follows conventions | Mixin because the generator only returns a queryset from `list`/`get_many`. Other per-parent lists use `list_versions` (IAM, Grafana, Schemas). `versions` is already public in 0.37.1; keep it |
| `ImageConfig` round trip | Mock tests for get/update; moto test for create then get (all 3 members). **No update test with real request validation** |
| Waiter failure reasons | Stubber tests exist for `wait_until_updated` (`LastUpdateStatusReason(+Code)`), `wait_until_active`, `wait_until_version_active` (`StateReason(+Code)`), timeout, not-found |
| Changelog | Top entry is 0.37.1. Repo is already at 0.37.2 (`b65fbfc`), which has no entry |

## Global Constraints

- Never edit `botocraft/services/` or `botocraft.sync`. Source of truth: `botocraft/data/lambda/` and `botocraft/mixins/lambda_.py`.
- Use `.venv/bin/python`, `.venv/bin/pytest`, `.venv/bin/ruff`, `.venv/bin/mypy`.
- Mixin code follows the AGENTS.md docstring contract (no empty `Args:`/`Returns:`; `Raises:` only when meaningful) and Napoleon `#:` comments.
- Tests are offline, account `123456789012`, region and credentials set via `monkeypatch.setenv` (existing fixtures in `tests/services/test_lambda_release.py`).
- **Do not invent a version number. Do not change any version string except the heading in `doc/source/changelog.rst`, and only after the owner answers Open Question 1.**
- Branch before committing (`git switch -c feature/lambda-versions-maxitems`); do not push.

## Open Questions for the owner

1. **Changelog heading.** Top entry is `0.37.1 (2026-12-04)`; the repo is at 0.37.2. Which heading do the new lines go under (a new 0.37.3 section, a 0.38.0 section, or appended to 0.37.1)? I will not choose.
2. **Nonexistent function.** Recommended: `versions("nope")` raises `botocore.exceptions.ClientError` (`ResourceNotFoundException`). That is what botocraft does elsewhere: generated `get()` and `list()` call boto3 and let `ClientError` propagate; none of them swallow it. An empty queryset would hide a mistyped name, which matters to Demote. Moto diverges from AWS here (it returns an empty list), so this is tested with `Stubber`, not moto.
3. **Order.** AWS returns `$LATEST` first, then versions ascending, and moto matches. The AWS docs do not promise it. Recommended: do not sort in code; document "in the order AWS returns them" and tell Demote to sort published versions by `int(Version)`.
4. **Version waiter reasons.** botocore's `PublishedVersionActive` waiter reads only `State`, so a failed version surfaces `StateReason`/`StateReasonCode`, not `LastUpdateStatusReason`. The brief says the version waiter should include `LastUpdateStatusReason`. Recommended: keep current behavior (that is what the API reports for a version) and say so in the report. Say if you want a fallback to the `LastUpdateStatus*` keys.

## Review Focus

- `MaxItems` caps the **total** returned including `$LATEST` (`MaxItems=2` with 3 published gives `["$LATEST","1"]`). It is passed as `PaginationConfig={"MaxItems": n}`, not sent as the API page size, and moto ignores a server-side `MaxItems`.
- `MaxItems=None` leaves `paginate(FunctionName=...)` exactly as today (an existing test pins that call).
- A function with no published versions returns `["$LATEST"]` (length 1), not an empty queryset. Callers filter `Version != "$LATEST"`.
- A first page with `NextMarker` must be followed with `Marker`; with `MaxItems` reached, no further call is made.
- `ImageConfig` update: a read-then-update sends only set members and does not clear the rest; moto ignores `ImageConfig` on update, so the update leg uses `Stubber` for real request-shape validation.
- Waiter failure keeps the `WaiterError` base class and puts reason and code in `str(exc)`.

---

### Task 1: Branch and baseline

**Files:** none changed.

- [ ] **Step 1:** `git switch -c feature/lambda-versions-maxitems`.
- [ ] **Step 2:** Run `.venv/bin/pytest -q`, `.venv/bin/ruff check botocraft/mixins/lambda_.py tests/services/test_lambda_release.py`, `.venv/bin/mypy botocraft/mixins/lambda_.py`, `make napoleon-gate`. Record every failure and the napoleon count as the baseline (the gate is already red outside Lambda).
- [ ] **Step 3:** `.venv/bin/botocraft sync --service lambda` then `git status --short`. Expected: no change outside `graphify-out/` (proves the generated tree is in sync and that Task 2 needs no regeneration). Any diff: stop and report drift.

### Task 2: `versions(FunctionName, *, MaxItems)` and its tests

**Files:**
- Modify: `botocraft/mixins/lambda_.py` (`LambdaFunctionManagerMixin.versions`, ~line 809)
- Test: `tests/services/test_lambda_release.py` (after `test_versions_in_moto`, ~line 372)

**Interfaces:**
- Produces: `LambdaFunctionManagerMixin.versions(self, FunctionName: str, *, MaxItems: int | None = None) -> PrimaryBoto3ModelQuerySet[LambdaFunction]`.
- Consumes: existing fixtures `manager`, `image_function`, helpers `versions_manager(*pages)`, `function_payload(**extra)`.

- [ ] **Step 1: Write failing tests** (all in `test_lambda_release.py`):
  - `test_versions_max_items_passes_pagination_config`: `versions_manager([function_payload(Version="$LATEST")])`; `mgr.versions("demo", MaxItems=2)`; assert `paginate.assert_called_once_with(FunctionName="demo", PaginationConfig={"MaxItems": 2})`. (The existing `test_versions_paginates_all_pages` already pins the no-`MaxItems` call.)
  - `test_versions_three_published_in_moto` (uses `image_function`): update `Description` then `publish_version` three times; assert `[fn.Version for fn in versions] == ["$LATEST","1","2","3"]`; for each published item assert `isinstance(Version, str)`, `FunctionArn.endswith(f":{Version}")`, non-empty `CodeSha256`, `Description` equals the value set before that publish, `LastModified` set; assert the `$LATEST` ARN has no qualifier.
  - `test_versions_max_items_caps_total_in_moto`: same setup, `MaxItems=2` gives `["$LATEST","1"]`.
  - `test_versions_follows_marker_with_stubber`: real client from `manager(LambdaFunctionManager).client` under `Stubber`; page 1 returns 2 versions and `NextMarker="m1"` with expected params `{"FunctionName":"demo"}`; page 2 expects `{"FunctionName":"demo","Marker":"m1"}` and returns 1; assert 3 results and `assert_no_pending_responses()`. A second case with `MaxItems=2` and the same page 1 queues only page 1 and asserts 2 results (no second call; a queued unused response must not exist, so the `Stubber` raises on any extra call).
  - `test_versions_unpublished_function_returns_only_latest_in_moto` (uses `image_function`): result `[fn.Version] == ["$LATEST"]`, `len == 1`, and filtering `Version != "$LATEST"` gives `[]`.
  - `test_versions_nonexistent_function_raises_client_error`: `Stubber.add_client_error("list_versions_by_function", "ResourceNotFoundException", expected_params={"FunctionName": "nope"})`; `pytest.raises(ClientError)` and assert `exc.response["Error"]["Code"] == "ResourceNotFoundException"`.
- [ ] **Step 2:** Run `.venv/bin/pytest tests/services/test_lambda_release.py -k versions -q`. Expected: the `MaxItems` tests fail (`TypeError: unexpected keyword argument`); the rest pass or fail only if they uncover a real bug (record which).
- [ ] **Step 3:** Change the signature and body: add `*, MaxItems: int | None = None`; call `paginator.paginate(FunctionName=..., **({"PaginationConfig": {"MaxItems": MaxItems}} if MaxItems is not None else {}))`. Update the docstring: `$LATEST` is **included** and comes first as AWS returns it, filter with `fn.Version != "$LATEST"`; `MaxItems` caps the total returned, including `$LATEST`; order is as AWS returns it (Open Question 3); `Raises: botocore.exceptions.ClientError` for a missing function (Open Question 2); empty queryset only if AWS returns no versions. Add a `Keyword Args:` section.
- [ ] **Step 4:** Rerun the `-k versions` command, then the whole file. Expected: all pass.
- [ ] **Step 5:** Commit `FEATURE: LambdaFunctionManager.versions takes MaxItems; add versions tests`.

### Task 3: ImageConfig round-trip test

**Files:**
- Test: `tests/services/test_lambda_release.py` (near `test_create_sends_image_config_in_moto`, ~line 271)
- Modify only if a test fails: `botocraft/mixins/lambda_.py` (`LambdaFunctionModelMixin` image-config fill, not generated code)

- [ ] **Step 1: Write the test** `test_image_config_round_trips_create_update_get_with_stubber`: a real client under `Stubber`, so botocore validates request shapes. Queue, in order: `create_function` with `ImageConfig={"Command": [...], "EntryPoint": [...], "WorkingDirectory": "/app"}`; `update_function_configuration` with changed `Command` and `WorkingDirectory` and the unchanged `EntryPoint` (assert via `expected_params`); `get_function_configuration` returning `ImageConfigResponse={"ImageConfig": {...changed...}}`; plus the `list_tags` response `get()` needs. Assert `get().ImageConfig` equals the updated three members.
- [ ] **Step 2:** Confirm `IMAGE_CONFIG` at the top of the file has all three members (`Command`, `EntryPoint`, `WorkingDirectory`) and that `test_create_sends_image_config_in_moto` asserts all three; widen the constant if not. Moto cannot test the update leg (probe: moto leaves `ImageConfigResponse` unchanged after `update_function_configuration`), so no moto update test.
- [ ] **Step 3:** Run `.venv/bin/pytest tests/services/test_lambda_release.py -k image_config -q`. A failure is a product bug: fix it in the mixin, add the failing case as a regression test, and record it for the report.
- [ ] **Step 4:** Commit `TEST: ImageConfig create/update/get round trip`.

### Task 4: Waiter failure reasons

**Files:**
- Test: `tests/services/test_lambda_release.py` (near `test_wait_until_version_active_flat_response`, ~line 604)

- [ ] **Step 1:** Add `test_wait_until_version_active_failure_message_includes_reason_and_code`: Stubber returns `{"State":"Failed","StateReason":"boom","StateReasonCode":"InternalError"}`; assert `"boom"` and `"InternalError"` in `str(exc)`, plus both attributes (the existing test checks attributes only). The `wait_until_updated` case already asserts the message; do not duplicate it.
- [ ] **Step 2: Mutation check.** Temporarily change one `WAITER_REASON_PATHS` key (`"LastUpdateStatusReason"` to `"X"`); run `-k wait`; expect failures in both the updated and version-active tests; restore with `git checkout -p`/`git diff` clean for that hunk and rerun green.
- [ ] **Step 2b:** Run `-k wait -q`. Any failure is a product bug: fix in `LambdaFunctionWaiter`, record for the report.
- [ ] **Step 3:** Commit `TEST: waiter failure message includes status reason and code`.

### Task 5: Docs and changelog

**Files:** `doc/source/changelog.rst`; `doc/source/api/mixins.rst` (already has `autoclass ... LambdaFunctionManagerMixin :members:`, so the new docstring publishes itself); any runbook page that shows `versions()`.

- [ ] **Step 1:** `grep -rn "versions(" doc/source` and update any example that should mention `MaxItems` or the `$LATEST` filter.
- [ ] **Step 2: Blocked on Open Question 1.** Add under the owner's heading, in the file's existing `Enhancements`/`Bugfixes` style: "`LambdaFunctionManager.versions()` takes `MaxItems`, which caps the number returned including `$LATEST`. `$LATEST` is always included first; filter with `Version != "$LATEST"`. A missing function raises `ClientError`." Add a Bugfixes line only if Task 3 or 4 fixed something.
- [ ] **Step 3:** `graphify update .`.
- [ ] **Step 4:** Commit `DOCS: changelog for versions MaxItems`.

### Task 6: Gauntlet (Tier 2: small feature plus tests; no money/auth/data-loss)

- [ ] Run, from fresh output after the last edit: `.venv/bin/pytest -q`; `.venv/bin/ruff check` and `ruff format --check` on touched files; `.venv/bin/mypy` on touched files; `make napoleon-gate` (compare to the Task 1 baseline; report pre-existing failures separately); `.venv/bin/botocraft sync --service lambda` then `git status --short` (expect no diff).
- [ ] Manual mutants on `versions()`, each must fail a test, then restore and rerun green: (a) drop the `PaginationConfig` kwarg; (b) change `is not None` to `truthy` (`MaxItems=0` case: add a test if it survives, deciding 0 behavior with the owner); (c) drop the `Marker` follow-up by breaking `results.extend` to first page only.
- [ ] Real execution: the moto tests above are the realistic invocation; state that no real AWS call was made.
- [ ] Final report in the gauntlet format plus the three items requested: method name and signature, how `$LATEST` is handled, each failed test and what changed.

---

## Plan Review (self-review, run against the brief)

1. **Spec coverage.** Method and signature: Task 2. `$LATEST` decision and documentation: Task 2 Step 3 and the unpublished-function test. Fields (`Version`, `FunctionArn`, `CodeSha256`, `Description`, `LastModified`): Task 2 moto test. Order: Task 2 moto test plus Open Question 3. Pagination with small `MaxItems`: Task 2 (moto cap and Stubber marker). No published versions: Task 2. Nonexistent function: Task 2 plus Open Question 2. ImageConfig round trip: Task 3. Waiter reasons: Task 4 plus Open Question 4. Changelog and docs: Task 5. Regenerate-not-hand-edit: Task 1 Step 3 and Task 6 (no YAML change needed). Version number: Open Question 1.
2. **Correction found by review.** The brief assumed the method does not exist. It does (`9e0bef8`), so this plan adds only the missing `MaxItems` and tests rather than re-implementing.
3. **Correction found by review.** The brief expects moto to cover pagination and the nonexistent function. Moto ignores a server-side `MaxItems` and returns an empty list for a missing function, so those two cases use `Stubber` (and moto's client-side `MaxItems` cap), or the tests would pass while proving nothing about AWS.
4. **Correction found by review.** The brief expects `wait_until_version_active` to carry `LastUpdateStatusReason`; botocore's waiter reads `State`, so the reason fields are `StateReason`/`StateReasonCode`. Raised as Open Question 4 instead of silently changing behavior.
5. **Type consistency.** `versions` signature is identical in Interfaces, Step 3 and the report; waiter attribute names (`status_reason`, `status_reason_code`) match `LambdaFunctionWaiterError`.
6. **Proportion.** One mixin keyword plus about nine tests; no new files, dependencies, or generated changes.
7. **Unverified at plan time:** that `IMAGE_CONFIG` holds all three members (Task 3 Step 2 checks), and that a mixed-case `MaxItems=0` behaves sensibly (Task 6 mutant b).
