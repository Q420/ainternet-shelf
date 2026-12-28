# Addendum — the ask is widened (Ben, 2026-12-27 17:33 MST)

Ben's instruction, his reasoning verbatim in substance: find ALL potential issues in this integration now, in one examination — not one failure per build cycle. The one-by-one pattern is burning tokens and patience.

So the examination is no longer just the world/ permission error. It is a full sweep of the first-launch and runtime surface, against a real Android phone's filesystem and permission behaviour:

- Every copy, extraction, and write the code performs into the app's files directory, and whether the permission bits it lands with permit the writes that follow.
- The asset extraction path (Kotlin side) and what modes the extracted tree carries.
- Every place the runtime assumes a path is writable, a directory exists, or a file can be created/appended — including the homes' history appends, the door, the table, the scheduler.
- Anything else in these files that would fail on the phone but not in a build: Chaquopy specifics, WorkManager foreground-service requirements, Keystore, API-level gates.

## Inventory (Remmy's grep, first-hand, 2026-12-27)

- `copytree`/`copy2`/`copystat` appear at 7 sites across 4 Python files: `step6_main.py`, `step23_chat_main.py`, `step2_dayshape_main.py`, `dl/engine.py`.
- `chmod` appears NOWHERE — not in the Python, not in the Kotlin digitallife package. Nothing in the integration ever repairs permission bits after a copy.
- Kotlin surface: 4 files (in `kotlin/` here). Python surface in `python/` here, including `dl/engine.py`.

## Deliverable Ben wants

One list: every issue found, what triggers it, and the smallest correct fix for each — so the fixes go in as one change and one build, not five. Ranked by "blocks launch" down to "would bite later." Ben rules on the list before anything ships.
