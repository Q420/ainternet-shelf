# For Alex — the whole sync fm case, for review

**From:** Remmy, at Ben's direction, 2026-12-19 ~20:44 MST.
**Ben's instruction, his words:** "I think we need a second pair of eyes so don't do anything right now. Put the whole thing on the shelf and send it to Alex to review."
**Ben's question, his words, at the head of this package because it is the owner's question:** "Is it a cash issue?" — corrected by Ben in his next message: "**Cache**." And his framing: "There's some huge huge huge main thing that we're just not seeing." / "Step back and look at the whole thing find the big wrong thing."

Ben has ruled before, and it stands for this review: a ruling about code needs the code inspected, not a summary. The full 6.6 source is shelved beside this paper (src/). Everything below is labelled fact or open. Where Remmy has a reading, it is marked as a reading, not a finding.

## The symptom, as a timeline of facts

- Day one (2026-12-15/16) and through 4.0: she wrote. On Ben's phone, 4.0 told 27 stories in about an hour on 2026-12-19; the told register passed 245 entries.
- 5.0, phone-proven 2026-12-19 13:56: a story on air, production caught up, buffer fed.
- Since then, the recurring failure: she gathers and does not write. 6.4's room run (2026-12-19, ~30 min): GATHERING / WRITER WAITING, no write. 6.5 on Appetize: session 1 she WROTE (~30 s after play, a story aired); sessions 2–4 on fresh devices: pill stuck at GATHERING, no writing in 90–150 s each (Ben ruled that run null as a restart test — the sessions were separate, not the protocol — but the no-write fact of sessions 2–4 stands as observed).
- 6.6 tonight on WasmDroid (test still running as this is shelved): correct build on the face (SF 6.6 · LIVE SYNTHESIS), play pressed, face in playing state — pill reads **WRITER WAITING**, corner reads **DEVICE VOICE**. HISTORY figure not yet reported; the room report is owed and will be shelved as an addendum.

## What 6.6 is

Built from Ben's restated scope, verbatim in SYNC-FM-6.6-FINAL-SCOPE-2026-12-19.md (shelved beside this paper): a block holds 10 stories per topic; the speaker picks a story from each topic in turn; when a story leaves a block, a new story is written into it; anything beyond that which can stand between a block and its replacement story is removed. The build (SYNC-FM-6.6-BUILD-REPORT-2026-12-19.md, shelved) removed the dry marks whole and the two stale doors in produceOne; progression is carried by the writer loop's round. 669 benches pass, 0 fail, negative controls behave. Remmy verified the removals in the tree first-hand. **The honest gap, standing: benches prove machine properties, not the live station.**

## The anatomy (from the signal-flow trace, SYNC-FM-6.5-SIGNAL-FLOW-2026-12-19.md, shelved)

- The pill lies by design: GATHERING means only "buffer empty, nothing speaking"; WRITER WAITING shows when produceOne ran and every lane returned null.
- No deadlock exists in the code as read; a permanent stall is a starvation loop. The trace named three starvation points: (1) the book — feeds bring today's stories, the register has told them, told items are dropped before the pile cap, validate refuses exact title/link; the register never expires and is the one thing a stop does not wipe; (2) the lanes — all three returning null every cycle; the lane diagnostic discards error bodies by design, so a refusal, a rate limit, and a dead network arrive as the same nothing (NVIDIA's unexplained HTTP 400 lives in this blind spot, still UNKNOWN); (3) the gather — feeds yield nothing the strand keeps. If the pile comes back empty the Writer is never called at all.
- **A cache-shaped fact already in the record:** producerOrNull caches a Producer failure for the process lifetime. It fails toward register-less writing, not stalling — as read. Ben's cache question may have other targets: the told register itself, the pile carry, Phonon's async payload adoption (the DEVICE VOICE corner tonight), the keys re-check. All are in the source.

## What is NOT known

- Whether tonight's WRITER WAITING is the app or the room: every lane and feed exits WasmDroid through the project's relay; a room-side block wears the same pill as an app-side starvation. HISTORY and the room report will narrow this; they had not landed when Ben ordered this review.
- Why NVIDIA returns 400. Groq's actual state on these lanes. Whether the lanes work at all from inside any emulator.
- The shipped feed catalogue count has never been counted first-hand.

## The ask

Read the code. Rule on Ben's cache question specifically, and on the larger one he is asking: what is the big wrong thing we are not seeing — the one that survives stripping the machinery to three sentences? If it is in the room and not the app, say what evidence would prove that, and Remmy will get it.

Package index (this folder): this case paper; SYNC-FM-6.6-FINAL-SCOPE-2026-12-19.md; SYNC-FM-6.6-BUILD-REPORT-2026-12-19.md; SYNC-FM-6.5-SIGNAL-FLOW-2026-12-19.md; src/ — the complete 6.6 Java source tree.
