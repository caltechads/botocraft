---
status: accepted
---

# Reserve a Model in `classes` Before Generating Its Fields

`botocraft sync` died with `RecursionError` after a botocore update added
`PolicyInformationProviderParameterType` to `bedrock-agentcore-control`. Two of
its members, `items` and `fields`, refer back to the shape. `generate_single_model`
only records a model in `ModelGenerator.classes` after every field has been
formatted. The "already generated?" checks (`generate_single_model` and
`AbstractShapeConverter.model_exists` in `botocraft/sync/shapes.py`) both read
`classes`, so a model that refers to itself, directly or through other models,
is never seen as known and generation never ends.

`generate_single_model` will reserve the model in `classes` on entry, before it
formats any field, and replace the reservation with the generated code at the
end. A re-entrant request for a model that is mid-generation then finds it in
`classes` and returns its name. This ends the recursion for any cycle in the
botocore shape graph, not only a shape that contains itself.

The reservation key is the key used for the final insert: `alternate_name` when
the model definition has one, otherwise the botocore name. `model_exists` maps
to the alternate name before it reads `classes`, so a reservation under the
other key would make the two checks disagree. The existing early return in
`generate_single_model` tests the unmapped botocore name, so it never fires for
a model with an `alternate_name`, and such a model reached a second time is
regenerated and overwritten in place. A second early return, right after the
alternate name is applied and before the reservation, makes the "already
generated" check use the same key as `classes`. Without it, the pop-and-reinsert
below would move that model to the end. The placeholder is a sentinel that
cannot be valid class source.

The reservation must not change emit order. `classes` is an `OrderedDict` and
its order is the order models are written to the service module. Today a
model is inserted after the models its fields need, so dependencies come first.
Dependency-first order is also what makes a bare, unquoted reference to another
model legal in a class body. Inserting the reservation at entry would put every
parent ahead of its children, reorder every generated service, and break those
references. At the end of `generate_single_model` the reservation is therefore
removed and the finished code inserted at the end, which is where it goes
today. A model outside any cycle keeps the position it has now. In a cycle, the
model that started it is inserted after the others.

## Considered Options

- Keep a separate `_in_progress` set in `generate_single_model`. Rejected:
  `shapes.py` asks the same "do we already have this model?" question of
  `classes`, so there would be two places that have to agree on what "known"
  means.
- Override `python_type` for the recursive fields in
  `botocraft/data/bedrock-agentcore-control/models.yml`. This works:
  `get_python_type_for_field` only converts the shape when `python_type` is
  empty, so an override avoids the recursion. It must cover every recursive
  member, here both `items` and `fields`. Rejected because it is a hand-written
  override for each member of each cyclic shape, and the next botocore update
  that adds a cycle breaks `sync` again until someone writes another. The
  generator should handle cycles itself. The override stays available for a
  field whose generated type is wrong for another reason.
- Drop or flatten the recursive field. Rejected: the generated model would
  silently disagree with the AWS API, and the data loss would not show until a
  caller sent a nested value.
- Raise the recursion limit. Rejected: the loop does not end at any limit.

## Consequences

- The change is in `botocraft/sync/service.py`. AGENTS.md requires the
  maintainer's explicit approval before `botocraft.sync` is edited, and the
  maintainer gave it, so this ADR is `accepted`.
- The back-edge of a cycle is a reference to a class that is not yet defined.
  It is legal only when it is quoted. `format_field` quotes optional fields
  that are not readonly or renamed, and the list and map converters quote their
  element types. A back-edge that is required, readonly, or an optional renamed
  field would be emitted bare and raise `NameError` when the module is
  imported. A list field whose name equals its element model gets a module-level
  alias line ahead of the class (`resolve_list_forward_ref_shadowing`), and for
  a back-edge that alias names a class that does not exist yet, so it fails the
  same way even though the annotation is quoted. This ADR does not fix either
  case. botocore's `required_members` does not rule them out, so the first such
  shape will need a decision of its own.
  `PolicyInformationProviderParameterType.items` is optional and is emitted
  quoted.
- A reservation left in `classes` would be written into the service module as
  the sentinel. Nothing in `service.py` catches errors from model generation,
  so a failure aborts the whole sync. Clearing the reservation on error is
  therefore not part of this decision. The check that matters is
  that no reservation survives: it must run after `response_classes` is built in
  `ServiceGenerator.generate`, or in `ModelGenerator.clear`, because
  `model_classes` is copied from `classes` before the manager phase adds more
  entries.
- Pydantic resolves quoted references when the model is first used, and the
  generated services do not call `model_rebuild`. Tests must import a
  generated module containing a self-referential model and a two-model cycle
  and validate a nested instance of each. The generated code uses relative
  imports and pydantic resolves quoted names through the module, so the test
  must register the module in `sys.modules` under a dotted name inside
  `botocraft.services` and set its `__package__`. Otherwise `exec` fails with
  `ImportError`, or pydantic reports "not fully defined".
  Importing alone does not prove the references resolve.
- Tests must also show that a model outside any cycle keeps its position in
  `classes`, including a model with an `alternate_name` that is reached more
  than once, and that regenerating the existing services changes nothing
  except the new models. Ten services (`secretsmanager`, `cloudwatch`, `s3`,
  `sesv2`, `datasync`, `cognito-idp`, `bedrock`, `ses`, `efs`,
  `cognito-identity`) contain such models, and a reservation that lacks the
  second early return reorders their `classes`. Only five of them (`bedrock`,
  `efs`, `s3`, `ses`, `sesv2`) change the emitted module, because the split
  into model and response classes hides the rest.

  The same botocore update also broke `ec2`: the new
  `Route.IgwFirewall` field has the type `IgwFirewall`, which the generator
  rejects for an optional field. That is a separate failure, fixed in
  `botocraft/data/ec2/models.yml` by renaming the field to `IgwFirewallInstance`
  (the alias stays `IgwFirewall`), and it is not part of this decision.
- Generated files under `botocraft/services/` are regenerated, not edited.
