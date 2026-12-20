# SYNC FM 6.14 · THE REDUCTION — SCOPE

Written by Remmy, 2026-12-20. Basis: the three whole-code audits
of 6.13.1 and the comparison (AUDIT-COMPARISON-6.13.1-2026-12-20.md).
Ben's ruling, 2026-12-20 03:54: **the two-build plan** — this is
Build 1 of two. Build 2 (the play road and the controls) is a
separate scope, written after this build is proven on the phone.
The two builds are never combined.

## Governing sentence

This build removes and corrects; it adds nothing. On air, the
station behaves exactly as 6.13.1 does, except the two named
defects stop happening.

## In

1. **The dead core, out.** Numbers.java (267 lines) and
   RingView.java (407 lines) whole; the PhononVoice download
   machinery (no caller); the census dead-function tail; the
   duplicated JSON parser pairs unified to one copy.
2. **HistoryWipe, out whole**, with its call sites. Data
   protection: its one-time flag lives in per-package
   preferences, so it re-arms on every delivery and attempts to
   delete the shelf's told-register. The register is the
   station's one persistent memory; the threat goes.
3. **The legacy Programme, out.** Programme.java, the
   programmes.txt machinery, and writerLoop's 45-second
   consultation of it. ProgrammeSchedule becomes the only
   schedule in the house; the free stream's word band stops
   being set by a ghost.
4. **The steer apparatus, out.** *[Remmy's recommendation,
   written in as a line of the plan — Ben may strike it with a
   word when he reads this paper.]* applySteer, Blocks.steerTo,
   directedKey, and the ACTION_DIAL path: ~210–250 lines behind
   a control the face never had, dead since 6.11.
5. **The bumper floor, corrected** (confirmed defect). A bumper
   write is judged at the bumper's own band — 6 to 25 words —
   not at the cascade's standing 40-word floor. On the
   writeTelling precedent: no floor-retry, never padded. A
   bumper that can't be written stands absent, as now; a bumper
   that is written is a bumper.
6. **markTold, reordered** (confirmed behavioural defect;
   Alex's 6.6 finding 1, confirmed by all three auditors). A
   story is marked told when its block accepts it — never
   before the offer. A refused story stays untold and eligible.
7. **The programme register, shelved.** *[Remmy's
   recommendation, strikeable like item 4.]* programme-told.txt
   takes the stream book's discipline — shelf copy when
   granted, private merge — so the programme's memory survives
   a fresh package the way the stream's does.

## Not in — Build 2's territory, untouched by this build

The play road (joins, polls, silence budgets, the cascade's
budgets, whole-segment render); the face and its controls,
including the pause-that-is-a-stop and its label; the programme
switch's read-at-start; skip's behaviour in gaps and pauses; the
drawer; the blend; the topics machinery; the dark form; the
hold-music bed. Nothing in this build changes how starting,
skipping, or stopping feels. That is Build 2's whole subject.

## Acceptance

- The tree compiles clean with every retired name unreferenced.
- The bench suite runs green end to end, with new benches
  pinning item 5 (a 12-word bumper answer is accepted by the
  bumper write) and item 6 (a refused offer leaves the story
  untold).
- Benches belonging to deleted code retire with it; the bench
  count change is reported plainly, not hidden.
- The final line count is reported against the audited 16,162.
- Delivered as a full fresh app under the standing delivery
  law: package ca.mrnight.syncfm53, version 6.14.0 (vc46),
  drawer label matching, the attachment named
  sync-fm-6.14.0.apk, known gaps in the delivery message.

## The trade, named

Build 2 — the play road, the controls, the 6.13.2 thread —
waits behind this build's phone proof. Nothing else live is
displaced. If this build's proof fails, Build 2's paper is not
written until the failure is understood.
