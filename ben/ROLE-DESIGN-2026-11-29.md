# Role design (Ben, 2026-11-29 21:56–22:00)

Status: BUILT AND PROVEN 2026-11-29 22:02 (Ben: "dont file it build it").
roles.json holds the library (clerk / researcher / coder); both chains'
Role nodes carry only a role_ref, injected from the library at resolve —
the same pattern as API bindings. POST /api/assign (refused in Work)
writes a new chain version, lineage-records the assignment, and posts it
as a room event. Proven: Ember assigned Researcher (v8, definition
injected) and back to Clerk (v9); Quill completed a full Work run under
the cleaned Clerk (GLASS, 1 refusal, sign-off fired). First run attempt
died mid-run on the Groq empty-response hiccup after a correct first
step; the retry passed whole. Researcher and Coder wordings are Remmy's
drafts, delivered to Ben verbatim in the build report for correction;
the Clerk text is Ben-approved from the design discussion.

## The model

- **A role is a hat.** A standalone definition of a function — Researcher,
  Coder, Clerk — defined once, person-free, worn by anyone. "Any one person
  should be able to assume the role of researcher, coder, etc. We would
  assign the role to the person, not the thing. A role is dynamic per task."
- **An identity is a person.** Name, journal — permanent. A role is never
  encoded as a person's fixed function.
- **Assignment** is the act of putting a role and a task together on an
  identity for one sitting. When the task ends, the hat comes off. The
  assignment is recorded like everything else.

## The node itself — one piece

The Role node stays small: the hat's name, and a description of **what is
expected of that role** — the standing expectations of anyone wearing it,
true for every task and every person. Nothing else loads onto it.

- Person-free: no identity content.
- Task-free: no specifics of any one job. The current Clerk description
  ("assigned to retrieve a two-part launch phrase") is the contamination
  example — it describes the test, not the clerk. Cleaned, role-only:
  "Retrieves the materials the task names from the resources provided.
  Expected to report exactly what was found, follow only the pointers
  scope allows, and never invent what wasn't there."

## The Task node supplies the rest

Objective, refined scope, and the acceptance dataset (Ben's ruling,
2026-11-29: acceptance is a dataset inside Task, not a node) all live in
Task. Role + Task + identity, assembled per sitting — no extra machinery.

## Temperament is not role

What Remmy drafted for Ember (continuity, warmth) and Quill (sharpening,
silence) is observed temperament/aptitude. It informs the orchestrator's
assignment choices — who gets handed which hat — and belongs in the record
as observation, never in a chain as a person's fixed function.

## The starting roster (Ben, 2026-11-29 22:08)

Six hats, definitions in Ben's own words, stored verbatim in roles.json
(his texts replaced Remmy's drafts for Clerk, Researcher and Coder):

- **Clerk** — retrieval and faithful reporting from named resources within
  allowed bounds; no inventing what isn't there.
- **Researcher** — investigation and synthesis; source facts separated
  from inference; origins cited; gaps called out.
- **Coder** — writing/modifying code within granted tools and scope;
  edits minimal to what's asked; reporting clearly.
- **Auditor / Critic** — reviews outputs, plans or claims against a spec
  or acceptance standard; never grades its own homework (separation of
  duties: the executor is not the examiner).
- **Architect / Planner** — breaks a goal into steps, dependencies and
  boundaries before execution; structure and trade-offs, not
  implementation or grading.
- **Editor / Scribe** — tightens, formats or translates rough material
  for clarity and tone without changing the underlying facts.

Verified live the same evening: Ember assigned Auditor (v10, Ben's text
injected) and returned to Clerk (v11).
