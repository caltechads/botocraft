# Inspector2 Filter Criteria: Omit Unset List Fields — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `CoverageFilterCriteria(...)` and `FilterCriteria(...)` (and the other Inspector2 filter-criteria inputs) serialize only the fields the caller set, so `CoveredResource.objects.list(filterCriteria=...)` and `Finding.objects.list(filterCriteria=...)` pass botocore's `min length 1` validation.

**Architecture:** A global generator rule (approved by the user, 2026-12-03): an optional list or map member whose botocore shape has `min >= 1`, on a shape reachable from any operation input, defaults to `None` instead of `default_factory`. Botocore rejects an empty value for these members, so the old default could never be sent. `BotocoreFieldsFormatter` decides this from the field's botocore shape plus a per-service set of input-reachable shape names. Members with no minimum, output-only shapes, required members and `serialize()` are unchanged. Regenerate all 41 services. This is a breaking change and the changelog says so.

**Tech Stack:** botocraft generator (`botocraft/sync/`), pydantic v2, botocore `Stubber`, pytest, ruff, mypy.

**Spec:** the task brief in this conversation (2026-12-03), "botocraft sends empty lists for unset Inspector2 filter fields, and Inspector rejects them".

## Global Constraints

- Use `.venv/bin/python`, `.venv/bin/pytest`, `.venv/bin/ruff`, `.venv/bin/mypy`.
- Do not edit `botocraft/services/inspector2.py` by hand. It changes only through `botocraft sync`.
- Do not change `Boto3ModelManager.serialize` (`botocraft/services/abstract.py:169`). Do not drop empty lists globally.
- Do not change `default_factory=list` on response models.
- **`botocraft.sync` approval gate (AGENTS.md):** Task 1 edits `botocraft/sync/service.py`. No edit happens until the user approves this plan. That is the only `sync` change allowed.
- Do not invent a version number. Stop and ask for it (Task 5).
- Docstrings follow the AGENTS.md contract: no empty `Args:`/`Returns:` sections, `#:` comments on class attributes.
- Tests use no AWS and do not mock `serialize`.
- Quality gate after edits: `ruff`, `mypy`, `make napoleon-gate`, then `graphify update .`.

## Decisions for the reviewer (need approval)

1. **Global rule for `min >= 1` (user decision).** Botocraft generates 41 services. Across them, botocore has 557 optional list/map members with `min >= 1` on input-reachable shapes, but most sit on request wrapper shapes that botocraft never generates as models. A pre-plan estimate of the generated fields that change is about 95 (48 on shapes also used in responses): inspector2 70, bedrock-agentcore-control 10, bedrock 7, bedrock-agentcore 3, codepipeline 3, cognito-idp 2. The exact count comes from the Task 2 diff. All become `None`-default, so the change is breaking for any caller that reads or appends to them without a `None` check. The changelog gets a **Breaking change** entry listing the rule and the services. Members with no `min` keep `default_factory` (unchanged).
2. **Shapes used as both input and output, such as `FilterCriteria`** (`Inspector2Filter.criteria`): the rule applies to them too (user agreed). Unset members read as `None` instead of `[]` on that read path.
3. **Explicit empty values.** For `min >= 1` members an explicit `[]` is still sent, so botocore raises loudly instead of the library silently dropping it. For members without a minimum nothing changes: an unset one still defaults to `[]` and is sent. That matches botocore (an empty list is legal there), but on update calls it means "set to empty" rather than "leave alone". That is existing behavior and out of scope. Pending user confirmation.

## Review Focus

- `FilterCriteria()` unset members are `None` and absent from the dump (the mixed input/output shape). Pinned in Task 3.
- A `FilterCriteria` parsed from an AWS response (only some members present) dumps only those members, so it is safe to pass to `update_filter`. Pinned in Task 3.
- Caller passes `ecrImageHash=[]` explicitly: it is preserved in the dump. Pinned in Task 3.
- A nested filter model inside a criteria model never contributes an empty list. Covered by the recursive guard in Task 3.
- `filterCriteria=None` still sends no `filterCriteria` key, and handwritten mixins that build criteria models with keyword arguments still work. Pinned in Task 3.

## File Structure

- Modify `botocraft/sync/service.py` — `ModelGenerator` (which holds `service_model` via `AbstractGenerator`) computes the input-reachable shape names once; `BotocoreFieldsFormatter` reaches it through `self.model_generator` to pick the default.
- Regenerate all 41 services under `botocraft/services/` (generated, not hand-edited). Estimated changed fields: about 95; exact count from the diff.
- Create `tests/sync/test_min_length_container_default.py` — generator unit tests.
- Create `tests/services/test_inspector2_filter_criteria.py` — model, guard and `Stubber` tests.
- Create `tests/services/test_min_length_defaults.py` — cross-service guard: no generated model has an empty list/map default on a `min >= 1` member of an input-reachable shape.
- Modify `doc/source/runbook/service_authoring_reference.rst` — document the rule.
- Modify `CHANGELOG.md` — `[Unreleased]`: **Breaking change** and Fixed entries.

---

### Task 0: Baseline

- [ ] **Step 1: Confirm clean tree.** Run `git status --short`. Expected: empty (it was empty at the start of planning). If generated services are dirty, stop and ask before running `botocraft sync`.
- [ ] **Step 2: Record pre-existing failures.** Run `.venv/bin/pytest -q 2>&1 | tail -15` and save the pass/fail counts and the names of any failing tests. Any failure here is pre-existing and reported separately.
- [ ] **Step 3: Record baseline tooling.** Run `.venv/bin/mypy botocraft | tail -3` and `make napoleon-gate | tail -5`. Save the counts.

### Task 1: Generator rule for `min >= 1` containers

**Files:**
- Modify: `botocraft/sync/service.py`: `ModelGenerator` (new cached helper), `BotocoreFieldsFormatter.format_fields`/`_format_field` (about `:203-296`) and `_build_field_definition` (about `:364-442`)
- Test: `tests/sync/test_min_length_container_default.py`

**Interfaces:**
- Produces: `ModelGenerator.input_reachable_shape_names() -> frozenset[str]`: names of shapes reachable from any operation's `input_shape` through structure, list and map members. Cached per generator. Cycle-safe (visited set; botocore shapes are cyclic, see commit 0595a8b).
- Produces: `BotocoreFieldsFormatter._build_field_definition(..., omit_empty: bool = False) -> str`. `_format_field` computes `omit_empty` as: the field is optional, its botocore shape is a list or map, `shape.metadata.get("min", 0) >= 1`, the owning shape's `model_shape.name` (not the possibly aliased model name) is in `input_reachable_shape_names()`, and the field definition has no explicit `default`/`python_type` override and is not `readonly` (readonly means the member is not in the model's input shapes, so the constraint never applies). Renamed fields are **included**: they serialize under the original botocore name, so the `min` constraint applies. `_build_field_definition` (about `:386-399`) leaves renamed optional fields without `| None`, so when the rule applies it must also append `| None` to the type, otherwise a `None` default is a type error. When true, the field is emitted as `default=None` with no `default_factory`.

- [ ] **Step 1: Write the failing tests.** Follow the harness in `tests/sync/test_list_forward_ref_shadowing.py`. Tests:
  - `test_min1_list_on_input_shape_defaults_none`: renders `= None` / `Field(default=None)`, no `default_factory`.
  - `test_min1_map_on_input_shape_defaults_none`.
  - `test_list_without_min_keeps_default_factory`: `min` absent or 0 renders `default_factory=list` (unchanged).
  - `test_min1_list_on_output_only_shape_keeps_default_factory`.
  - `test_required_min1_list_stays_required`.
  - `test_readonly_min1_list_keeps_default_factory`: a readonly field keeps `default_factory` and its bare type.
  - `test_renamed_min1_list_defaults_none_with_optional_type`: renders `list[X] | None`, `default=None` and `alias="<botocore name>"`.
  - `test_min1_renamed_list_keeps_alias`.
  - `test_input_reachable_terminates_on_cyclic_shapes`: a service model with a self-referential shape returns without recursion error.
- [ ] **Step 2: Run them.** `.venv/bin/pytest tests/sync/test_min_length_container_default.py -v`. Expected: FAIL (helper and keyword missing).
- [ ] **Step 3: Implement** the helper and the rule in `service.py`. This is the edit that needs your approval under the AGENTS.md `botocraft.sync` gate. Do not touch `ExtraFieldsFormatter`: bespoke extra fields name their own defaults.
- [ ] **Step 4: Run the tests.** Expected: PASS. Run `.venv/bin/pytest tests/sync -q`. Expected: no new failures.

### Task 2: Regenerate all services

**Files:**
- Regenerate: `botocraft/services/*.py` (41 services)

- [ ] **Step 1: Confirm clean tree and botocore 1.44.18** (the version of the last regeneration, so the diff contains only this rule). Stop and ask if either differs.
- [ ] **Step 2: Regenerate.** `.venv/bin/botocraft sync` (all services). Run `git diff --stat` and confirm only files in `botocraft/services/` changed (plus generated docs if `sync` writes them).
- [ ] **Step 3: Check the diff is only the rule.** Every changed line is a `default_factory=list|dict` becoming `default=None` (or the one-line `Field(...)` collapsing). Count changed fields; expected about 95 (estimate; this count goes in the changelog). Any other kind of change is investigated, not accepted.
- [ ] **Step 4a: Check tags.** List changed fields named `Tags`/`tags`. Expect none (tags live on `Create*Request` wrappers, not model classes). If any primary model's tag field changed, stop and ask: the tag mixins assume a list.
- [ ] **Step 4: Find handwritten code that depended on the old defaults.** `grep` `botocraft/mixins` and `botocraft/*.py` (non-generated) for iteration, `.append`, `len()` or `in` on the affected fields; fix each against the new `None` default. `mypy` also flags many of these.
- [ ] **Step 5: Run the repros** from the brief. Expected: `{'ecrRepositoryName': [{'comparison': 'EQUALS', 'value': 'x'}]}` only, and the same for `FilterCriteria(ecrImageHash=..., findingStatus=...)`.

### Task 3: Tests for the models, guard and botocore validation

**Files:**
- Test: `tests/services/test_inspector2_filter_criteria.py`

**Interfaces:**
- Consumes: `CoverageFilterCriteria`, `CoverageStringFilter`, `FilterCriteria`, `StringFilter`, `CoveredResourceManager`, `FindingManager` from `botocraft.services.inspector2`.

- [ ] **Step 1: Write the tests** (write them before Task 2's regeneration; Step 2 shows them failing against the old generated code).
  - `test_coverage_filter_criteria_dumps_only_set_fields`: `CoverageFilterCriteria(ecrRepositoryName=[CoverageStringFilter(comparison="EQUALS", value="x")]).model_dump(exclude_none=True) == {"ecrRepositoryName": [{"comparison": "EQUALS", "value": "x"}]}`.
  - `test_filter_criteria_dumps_only_set_fields`: `FilterCriteria(ecrImageHash=[StringFilter(...)], findingStatus=[StringFilter(...)])` dumps exactly those two keys.
  - `test_unset_members_are_none`: `FilterCriteria().ecrImageHash is None` (pins decision 2).
  - `test_parsed_response_dumps_only_present_members`: `FilterCriteria.model_validate({"ecrImageHash": [{"comparison": "EQUALS", "value": "x"}]})` dumps one key.
  - `test_explicit_empty_list_is_preserved`: `FilterCriteria(ecrImageHash=[]).model_dump(exclude_none=True) == {"ecrImageHash": []}` (pins decision 3).
  - `test_guard_no_empty_containers_in_default_dump`: for every `Boto3Model` subclass in `botocraft.services.inspector2` whose name ends in `FilterCriteria`, `cls.model_construct().model_dump(exclude_none=True)` contains no `[]` or `{}` at any depth. The failure message names the class and field. Parametrize over the classes so each failure is reported.
  - `test_response_models_keep_empty_list_default`: pick one Inspector2 response model with an optional list field (find it in this step with `grep -n "default_factory=list" botocraft/services/inspector2.py`, choose one with no `min >= 1` member) and assert the default is `[]`.
  - `test_no_generated_model_has_empty_default_on_min1_member` (in `tests/services/test_min_length_defaults.py`): walk every generated service module's `Boto3Model` classes, resolve each class to its botocore shape (class name, or the `alternate_name` mapping loaded by `BotocraftInterface().load()`; report how many classes could not be resolved and fail if any `min >= 1` member is found unresolved), look up each optional list/map member's shape, and for those with `min >= 1` on an input-reachable shape assert the field default is `None`. Failure message names `service.Class.field`. Reuse `input_reachable_shape_names()`.
- [ ] **Step 2: Prove the tests catch the bug.** With the pre-change `inspector2.py` (`git stash push -- botocraft/services`), run the file. Expected: the dump, guard and none-default tests FAIL. Then `git stash pop`.
- [ ] **Step 3: Botocore validation tests with `Stubber`** (the repo already uses `Stubber` in `tests/services/test_s3_object.py`; follow its client setup). Use a real `boto3.client("inspector2", region_name="us-east-1", aws_access_key_id="x", aws_secret_access_key="x")`.
  - `test_coverage_list_passes_botocore_validation`: stub `list_coverage` with `expected_params={"filterCriteria": {"ecrRepositoryName": [{"comparison": "EQUALS", "value": "x"}], "resourceType": [...]}}` and a minimal empty response; build `CoveredResourceManager` as in `tests/services/test_inspector2_coverage.py` but with the real client; call `.list(filterCriteria=CoverageFilterCriteria(...))`. Must not raise.
  - `test_finding_list_passes_botocore_validation`: same for `list_findings` and `FindingManager.list(filterCriteria=FilterCriteria(ecrImageHash=..., findingStatus=...))`.
  - `test_harness_rejects_empty_list`: calling the stubbed client directly with `filterCriteria={"ecrRepositoryName": []}` raises `ParamValidationError`. This proves the harness would have caught the original bug.
  - `test_no_filter_criteria_sends_no_key`: `.list()` with `filterCriteria=None` stubs with no `filterCriteria` in expected params.
- [ ] **Step 4: Run.** `.venv/bin/pytest tests/services/test_inspector2_filter_criteria.py tests/services/test_inspector2_coverage.py -v`. Expected: all PASS.
- [ ] **Step 5: Check the existing mixin paths.** `grep -n "FilterCriteria(" botocraft/mixins/inspector2.py` and confirm the keyword-argument construction at lines ~124-130 and ~189 still works (covered by the full suite in Task 4).

### Task 4: Docs, changelog, gates

**Files:**
- Modify: `doc/source/runbook/service_authoring_reference.rst`
- Modify: `CHANGELOG.md`

- [ ] **Step 1: Document the rule** in the authoring reference: which members default to `None`, that members without a minimum keep `default_factory`, and that an explicit `[]` on a `min >= 1` member is still sent.
- [ ] **Step 2: Changelog entries** under `## [Unreleased]`, no version heading:
  - `### Fixed`: `CoveredResource.objects.list()`, `Finding.objects.list()` and the other Inspector2 filter-criteria inputs no longer send empty lists for unset filter fields; Inspector2 rejected them (`min length 1`). Unset members are now `None`. Note the `Inspector2Filter.criteria` read-path change from decision 2.
  - `### Changed` with a **Breaking change** marker: the rule, the exact changed-field count and how many are on shapes also used in responses (from the diff), and that code reading or appending to these members needs a `None` check. Include the affected services from the diff (expected mostly inspector2, then bedrock-agentcore-control and bedrock). Also correct the existing `[Unreleased]` AgentCore entry that says the in-memory default "stays `[]` or `{}`": for `min >= 1` members such as `allowedPorts` it becomes `None`.
- [ ] **Step 3: Full gates.** `.venv/bin/pytest -q`; `.venv/bin/ruff check botocraft tests` and `.venv/bin/ruff format --check` on touched files; `.venv/bin/mypy botocraft tests/sync tests/services/test_inspector2_filter_criteria.py`; `make napoleon-gate`; `graphify update .`. Compare to Task 0: zero new failures.
- [ ] **Step 4: Gauntlet (Tier 2).** Rerun every command from fresh output after the last edit and report the evidence table. Manual mutants to kill: revert the generator branch (Task 1 tests fail), change `>= 1` to `>= 0` (the no-minimum test fails), drop the input-reachable check (the output-only test fails), change `serialize` to drop `[]` (the explicit-empty test fails).
- [ ] **Step 5: Scan report for the PR description.** Paste the per-service counts of changed members (from the Task 2 diff) and the mixed input/output shapes among them. Include the other filter-criteria shapes outside Inspector2 that changed.

### Task 5: Stop and ask for the version

- [ ] **Step 1: Do not bump anything.** Report the finished branch state and ask: "What version should the changelog heading use?" The user then bumps `pyproject.toml` and `uv.lock`.
- [ ] **Step 2: Hand-off note.** Tell the user the live check is theirs: run the awsutils command against access-caltech/acproxy-test after bumping the floor from `botocraft>=0.36.7`.

---

## Self-Review

- **Coverage of the brief:** 1 generator + config (Tasks 1–2); 2 input-only None, response models untouched, `serialize` untouched, mixed shapes decided and stated (Decisions 2–3); 3 other-service scan listed, general rule rejected with numbers (Decision 1, Task 4 Step 5); 4 the three tests (Task 3); 5 `Stubber` (the repo has it; no `moto`); 6 gates, changelog, version stop (Tasks 4–5).
- **Type consistency:** the helper name `input_reachable_shape_names` and the `omit_empty` keyword match across Tasks 1 and 3.
- **Review Focus:** each of the five lines has a test in Task 3.
- **Proportion:** code appears only for assertions and exact strings.
- **Open risk:** Task 2 may expose handwritten code that relied on `[]` defaults (Task 2 Step 4); the scope of that fix is unknown until the diff exists. Task 3's `Stubber` tests need `list_coverage`/`list_findings` to be paginated through the real client. If the generated `list` uses `get_paginator`, the stub works through the client as is.


## Review Log

**Review 1 (before the user's global-rule decision):** made the `botocraft.sync` approval gate explicit; fixed a garbled baseline command.

**Review 2 (after the global-rule decision), checked against the code:**

- Helper location: `ServiceGenerator` has no `service_model`; `AbstractGenerator`/`ModelGenerator` does and `BotocoreFieldsFormatter` holds `model_generator`. Moved the helper to `ModelGenerator`.
- Optional renamed fields are emitted without `| None` (`service.py` about `:386-399`). First draft skipped them; the user pointed out they serialize under the botocore name, so the constraint applies. Final: renamed fields are included and get `| None` added; only readonly fields are skipped. Tests for both. Note (pre-existing, out of scope): `serialize()` calls `model_dump(exclude_none=True)` without `by_alias=True`, unlike the create/update paths in `abstract.py`.
- The 557 figure was a botocore ceiling. Matching against the generated code gives about 95 changed fields (70 in inspector2). Plan and changelog now use the diff count.
- `CHANGELOG.md` `[Unreleased]` says the AgentCore in-memory default "stays `[]` or `{}`". The new rule makes that false for `min >= 1` members; the changelog step corrects it.
- Existing tests checked: `test_inspector2_coverage.py` asserts only populated keys, so it is unaffected. `test_bedrock_agentcore_control.py::test_scopes_omitted_only_when_min_length_requires_it` tests a dict helper in the mixin and is unaffected; the mixin stays, since it also covers members with no minimum.
- Tags: the `Tags`/`tags` members with `min >= 1` found by the scan are on `Create*Request` wrappers, not model classes. Added a check (Task 2 Step 4a) that no primary model's tag field changed.
- Cross-service guard needs a class-to-shape mapping; alternate-name classes need the yml mapping. Specified, with a fail-on-unresolved condition.

**Still not verified:** the ~95 count is a regex estimate (single-line `Field(...)` forms and alternate-name classes are missed, so the true number may be somewhat higher); handwritten-code fallout; that `sync` regeneration changes only these fields.
