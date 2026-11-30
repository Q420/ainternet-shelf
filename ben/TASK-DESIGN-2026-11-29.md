# Task design (Ben, 2026-11-29 22:11–22:15)

Status: BUILT AND PROVEN 2026-11-29 22:14–22:16 (Ben: "do it :)").

## Ben's design, in his strokes

- "task time :) arguablly the easiest node of the buch to build lol"
- "it can intake premade md files ;)"
- "reusable tasks"

## The build

- **Library**: `tasks/*.md`, infrastructure-held, like apis.json and
  roles.json. The chain's Task node carries only
  `{"category": "context", "task_ref": "<id>"}`; at resolve, the file's
  contents inject: title (first `#` line), the full document, and the
  refined scope parsed from the file's fenced json data block.
- **The md format**: prose sections (Objective, Output, Acceptance —
  the acceptance dataset lives here, per Ben's ruling) plus one data
  block, `## Refined scope (data)`, machine-readable because refusals
  are computed from it. Prose advises; only data can refuse.
- **Assignment**: POST /api/assign-task, refused in Work. Validates the
  task's refined scope ⊆ the resident's Scope envelope (Invariant 1)
  before writing a new chain version; lineage-records; room event.
  Resolve validates the same subset at load.
- **work_run** now speaks the document itself ("YOUR TASK — the
  document below is the task as written"), not a JSON objective field.
- First library entries: `retrieve-launch-phrase` (the standing clerk
  job; its objective carried verbatim from the inline node it replaced)
  and `briefing-word-count` (written for the reusability proof).

## Proof record

- Both residents resolve the one shared file (746 chars injected).
- Over-scope task (permit archive/) refused at assignment, reason
  stated: exceeds the envelope ['public/']. Scratch file removed.
- Ember assigned briefing-word-count (v13), ran it in Work: final "63".
  Returned and re-assigned the shared task (v14) in Discussion — an
  earlier assign-back attempt during Work was refused by the guard,
  as designed.
- Quill ran the shared task from the file: GLASS, 0 refusals (she did
  not attempt the archive read this time — single instance, noted as
  observation only).
- Boot failure en route: parse_task used `re` before it was imported;
  fixed (import line), server restarted clean.

## The word-count lesson (filed, not hidden)

Ember's "63" against Remmy's expected "64": the briefing has 64
whitespace-separated tokens, one of which is a lone em-dash; tokens
containing a letter or digit number 63. Ember counted words the
ordinary way; the task file's Output section said "whitespace-separated
tokens" — by the file's letter she fails its acceptance, by ordinary
counting she is right. The ambiguity is in the task text Remmy wrote.
Lesson: an acceptance standard is only as exact as its definitions —
the dataset's definitions are part of the standard.
