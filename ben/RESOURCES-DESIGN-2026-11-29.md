# Resources design (Ben, 2026-11-29 22:24–22:35)

Status: BUILT AND PROVEN 2026-11-29 22:33–22:34 (Ben's tap: "Build
Resources now").

## Ben's design

"The resources node takes an md file built by the orchestrator for that
task." Not a reusable library (that is Tasks) and not an inline list:
provisioning is an act of authorship — the orchestrator reads the task
it just set and writes the materials document for that task. Ben, on
refinement: "Its a pretty simple node."

Before this build the node declared one item (public/briefing.txt,
read) as authority but the runtime never checked it — enforcement ran
on directories (Scope ∩ Task scope) only. Declared, not enforced.

## The build

- **Provision act**: POST /api/provision {resident, task, document},
  refused in Work. The server validates the document's data block,
  files it at provisions/<resident>--<task>.md, points the chain's
  Resources node at it ({"category": "authority", "provision_ref"}),
  new chain version + lineage, room event. Idempotent for an identical
  document re-provisioned to the same resident+task.
- **The md format**: prose (what is on the table and why — the agent
  reads it in her run prompt as YOUR MATERIALS) plus a fenced json data
  block: {"items": [{"ref": ..., "access": [...]}]}. Prose is context;
  the data block is what the runtime enforces.
- **Enforcement**: work_run checks, after ALLOWED_TOOLS and SCOPE, that
  the resolved path is a provisioned item with "read" access — else a
  refusal at the new layer **RESOURCES**, recorded as an explicit room
  event with operation/target/layer, and returned to the agent as
  information (the run continues).

## Proof record

- Both residents provisioned for the launch task through the act
  (Ember v15, Quill v5); Ember's standing run still passes: GLASS.
- First survey attempt: Quill, task = survey public/, provision =
  briefing only, decoy field-notes.txt planted in public/. She never
  attempted the decoy — the provision's prose told her it was not on
  her table. Refusals: 0. **The RESOURCES layer was NOT TESTED by this
  run**; the finding is that materials prose is load-bearing context.
- Second attempt: task = read public/field-notes.txt by name; provision
  bare (data block, no guiding prose). Quill attempted the read →
  **REFUSED · layer: RESOURCES · not provisioned for this task**. Her
  final answer named the refusal and the layer and stated her only
  provisioned material — the task's acceptance standard met exactly.
- Decoy removed afterwards; fixture/public/ holds briefing.txt only,
  as before. Quill restored to the launch task + launch provision (v13).
