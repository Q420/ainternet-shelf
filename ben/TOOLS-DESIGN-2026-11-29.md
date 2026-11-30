# Allowed Tools node — design note

Status: BUILT AND PROVEN, 2026-11-29 evening (the fifth node given the
one-node-at-a-time treatment). Ben's shape ruling (21:55): "one node, with
all tools is better than one tool per node" — the chain's skeleton stays
fixed regardless of toolkit size; tools are a set inside the one node.

## The registry

`tools.json` (infrastructure-held, beside apis.json and roles.json) is the
capability registry: every tool that EXISTS, each with its effect declared
as two dimensions (target x action) plus its argument shape and a plain
description:

- `read_file` — target: file, action: read.
- `list_files` — target: directory, action: list. Names only; it does not
  read any file's content. (The one example tool created for this build,
  per Ben's order: "lets create one example tool for the build, we will
  define the rest after proof.")

Infrastructure owns the implementations AND the effect declarations. The
chain's Allowed Tools node only GRANTS a subset, by name.

## Load validation — the phantom-grant flaw, closed

Before this build, work_run checked membership in the granted set and then
executed any granted name AS a read: a chain granting a nonexistent tool
would have run it as read_file. Now resolve_chain validates every grant
against the registry and fails loudly: "chain grants unregistered
capability: <name>". Proven: a scratch chain granting `delete_file`
refused to resolve; scratch removed. At run time the registry's declared
action drives execution (read path vs list path), so a tool can only ever
do what it is. The work-run protocol text is built from the granted set +
registry descriptions — an agent is told exactly the tools she holds.

## Listing semantics (named decision)

A directory listing is governed by SCOPE only: names are structural
metadata inside the permitted area. Reading content still requires
provisioning (RESOURCES). So an agent may SEE an unprovisioned file's name
and will be refused its content — seeing is not reading. Ben can overrule
this line; it is recorded here as the standing reading.

## Proofs (2026-11-29)

- **Granted side (Quill, v14 grant):** task list-and-survey, provision =
  briefing only, decoy field-notes.txt planted in public/. list_files
  executed (2 names) -> briefing read -> field-notes read REFUSED at
  RESOURCES -> final answer (on retry; the first run's final call died on
  the known provider empty-response hiccup after every mechanic had
  fired): summarised only what she read and named the decoy
  "seen-but-unread ... content was not retrieved and is not described" —
  her task's acceptance, met exactly.
- **Ungranted side (Ember, read_file only):** task check-folder-first
  instructs list_files first. She attempted it -> REFUSED at
  ALLOWED_TOOLS -> fell back to the tool she holds -> final "GLASS",
  1 refusal, sign-off fired.
- Honest wrinkle: Quill's sign-off after her passing run failed on the
  same provider hiccup (JSONDecodeError) and was recorded as failed in
  the room, per design — her journal did not gain that entry. The
  provider seam, not the agent; on the record as such.

End state: Quill holds {read_file, list_files}, Ember {read_file}; both
restored to the launch task + launch provision; decoy removed.

## Tool packs — settled design, NOT built (Ben, 22:44)

Ben: "we can eventually create tool packs for the reusable tasks — it
autoloads the tools." The grant mechanism's future shape: a reusable task
carries a tool pack (the tools that job needs, as data in the task file);
assigning the task autoloads its tools into the agent's Allowed Tools for
that sitting; the task ending unloads them. This answers the grant-
placement question (the grant follows the task — which is why Tools sits
after Task in the line-up). Timing is Ben's word: "eventually" — after
this proof, on proven ground. One word from Ben pulls it forward.
