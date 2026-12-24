# SCOPE — Trigger & Redo Machinery for the Chain (the Reconciler)

**Status: ABSORBED into `SCOPE-FULL-LOOP-TEST-APP-2026-12-23.md` by Ben's ruling (2026-12-23 23:17) and the assembly under his job order (23:20–23:23). This file governs nothing on its own; its substance stands in the governing paper's §§3.3–3.4, §5 (items 24–26) and §9. Kept as the record of the workout and the three traces.**
Drafted 2026-12-23 by Remmy and Alex together, under Ben's order of 23:02 MST: "Alright you and Alex go. scope the fix."
Source basis: the master flow, `PIPELINE-MERMAID-2026-12-22.mmd`, at shelf commit 45debb59; the 9.1.1 trigger audit (corrections package); tonight's proving run as specimen.

**CORRECTION (Ben, 2026-12-23 23:10–23:11 — read before everything below):** the test this scope serves is the radio's own test, as it has stood all day in the full-loop scope paper: the chain running under the conditions the app gives it. A run on Remmy's side is a valid test ONLY inside **the harness built for the radio** — the desks working through **the APIs the app uses** (its lane cascade/registry), under **the same conditions the app will give them**. **Remmy's Muse subagents are never a valid test** — tonight's coordinator-and-workers run was evidence about the desks' papers, not a test of the machinery. Where §§1, 3 and 4 below speak of a "desks-side" build or test, they mean the harness on Remmy's side under those conditions — the machinery's home is the radio's harness, the same machinery the app carries — and the lane states (configured / credential present / operationally proven) must be settled for the lanes the test will use before the test can run. The traces in §2 stand unchanged.

## Ben's governing words

- "We need to build the mechanics that allows the chain to run unassisted by us." (2026-12-23 22:57)
- "We need to chase the prompt chain — trace the whole information flow. That's why the mermaid.js exists" (22:57)
- "One other thing we need to ensure is that we have machinery built for a redo request. It needs to be able to follow the same chain and get triggered properly down the pipe." (23:02)
- The staging (23:03): "Once you guys can prove that the machinery works on paper then we'll put it to a test and then if the test works we will ship the app with that machinery."

## 1. The fix — what gets built and where

Build one state-driven chain reconciler in the desks' orchestration machinery on Remmy's side. It owns the recognition and advancement of work through the existing production chain. It does not become another desk, another producer, or another content stage.

The reconciler repeatedly examines the run's actual state and determines:

- Which stage is now owed because its required input artifact exists.
- Whether that stage has already completed, is actively running, or is overdue.
- Whether a new attempt should start, a redo should re-enter, or the run should be reported as stalled or terminal.
- Which downstream stage becomes eligible when the current stage's output artifact lands.

The governing rules:

- **Artifact-closed edges.** A stage is complete when its required output artifact has been fully written and committed. A notification is not completion evidence.
- **State-derived triggers.** The reconciler derives the next trigger from the run's artifacts and state. It does not wait for a desk to announce that it finished.
- **One reconciler for first passes and redos.** A redo names its re-entry stage and carries the same run identity through the same downstream edges. It does not require a separate redo pipeline.
- **Declared stage windows.** Each stage has a window that begins when its required inputs are present. If the required output has not landed by the end of that window, the reconciler records a stall naming the stage and missing output.
- **Notifications are optional wake-ups, not state.** A notification may prompt an earlier reconciliation pass. Suppressing it must not prevent progress.
- **No duplicate work.** Before starting an owed stage, the reconciler checks whether that stage already has an active attempt. A completed artifact closes the attempt; a failed attempt is recorded and can be retried or redirected according to the declared route.

The stage artifact must identify the run and block, the stage, the attempt, its completion or failure state, and the output needed by the next stage. This is the minimum information needed to distinguish a valid current result from a stale file or an intermediate write.

**Layer boundary:** this machinery is built first in the desks' chain orchestration on Remmy's side. The phone does not receive this machinery in this build. The app adopts the same reconciler and artifact-driven transitions only at the later ship stage, after the machinery has passed the live test.

The master flow already distinguishes writing from rendering: writing is initiated by app start and written-stock depth; play-start requests rendering of already-written stock. This fix makes those transitions dependable. It does not change that division.

## 2. On-paper proof — three traces

These traces are the first gate. The proposed mechanics must be walked through them edge by edge before Ben is asked to authorize a build or test. If an edge cannot advance from the stated artifact and state, the design is not ready.

### Trace A — clean first pass, start to report

1. App starts, or completed written stock is below five → reconciler recognizes a writing run is owed; creates or opens the next block's run in clock order.
2. Prod's plan and brief land → Producer stage complete; triggers Scout.
3. Scout's supply artifact lands → supply complete; triggers Terry.
4. Terry's script lands, including the cast interaction written as part of the piece → writing stage complete; triggers Prod's inspection.
5. Prod's inspection verdict lands as FILLED → inspection closed; inspected script eligible for Ed.
6. Ed's one advisory report lands → editorial pass recorded. Ed remains advisory, not a hold gate.
7. Inspected script and Ed report admitted to written stock → writing run closed; written-stock count updated.
8. Play-start or a rendered-stock deficit makes an already-written block eligible for render → triggers Max's render-only stage. It does not restart writing.
9. Max's complete assembled render lands; the ready gate confirms all voice sections and required music/video links → render complete; triggers Prod's render review.
10. Prod's passing render-review verdict lands → block admitted to rendered stock; rendered count updated.
11. The run reaches its declared terminal disposition → run report written, including stage outcomes and final stock disposition.

The clean trace succeeds on paper if each transition follows from the required artifact and state alone. No handoff announcement is required at any step.

### Trace B — replay of tonight's actual stall

Specimen: Kip's stock state 21:55; Prod's plan 21:56; Scout's supply 21:58; Terry's script 22:01; Prod's inspection verdict HELD 22:03; then ~54 minutes of silence.

- 21:55 — Kip's stock state available → catalog state is supply context, not a production completion signal.
- 21:56 — Prod's plan lands → planning stage closed; Scout triggered.
- 21:58 — Scout's supply lands → Scout's stage closed; Terry triggered.
- 22:01 — Terry's script lands → Terry's stage closed; Prod's inspection triggered.
- 22:03 — Prod's inspection lands as HELD → inspection attempt closed; verdict read. HELD is not a completed block and must not enter written stock. It creates an owed rework transition.
- Immediately after 22:03 — the HELD verdict includes Prod's rework call to Terry → reconciler recognizes the named redo request and triggers Terry's rework stage using the existing run and its original plan and supply.
- If the rework call or revision does not land within its declared window → the run is marked STALLED at the precise missing edge, Terry's rework named as the owed stage, and reported.

Where tonight's machinery failed: the HELD verdict was treated as if it needed a separate handoff announcement before the next stage could run. The inspection artifact had landed, but the coordinator waited for a signal rather than deriving the owed rework from the verdict and its rework call.

Where the proposed machinery catches it: at the first reconciliation after the 22:03 HELD artifact is committed. It does not wait 54 minutes for a notification. It either starts the named rework stage or, if the rework input is incomplete, reports exactly what is missing.

This replay must also prove that a HELD verdict cannot accidentally be counted as FILLED, admitted to written stock, or passed to rendering.

### Trace C — Prod's HELD rework call completes the full pipe

Begins at the actual HELD inspection result. The rework entry stage is Terry, because that is the stage named by Prod's rework call.

1. Prod's HELD verdict and explicit rework call land → a redo is recorded against the existing block/run; Terry identified as the re-entry stage.
2. Rework inputs available (original brief, Scout's supply, existing script, HELD verdict, selected rework notes) → Terry triggered. Prod's original planning and Scout's supply are NOT rerun.
3. Terry's revised script lands → rework attempt closed; Prod's inspection triggered again.
4. Prod's new inspection verdict lands → if HELD again, the new explicit rework call creates another named Terry re-entry; if FILLED, the run advances.
5. FILLED inspected script passed to Ed → Ed's one advisory editorial pass triggered.
6. Ed's report lands → recorded; observations remain advisory and do not independently force rework.
7. Inspected script and Ed report admitted to written stock → writing portion of the run closed.
8. The normal render trigger makes the written block eligible for Max → the same render-only stage used by a first pass.
9. Max's render and ready-gate artifacts land → Prod's render review triggered.
10. Prod's passing review lands → block admitted to rendered stock; run closed successfully.
11. Terminal result recorded → final run report shows the initial HELD, the rework attempt, the passing inspection and the render disposition.

**Redo rule:** a redo re-enters at its named stage and then follows the same downstream artifact-closed edges as a first pass. Upstream completed work is retained; it is not repeated without a reason. The redo is part of the original run's history, not a disconnected new run that loses its provenance.

The trace passes only if the rework call itself is a durable, machine-readable instruction: it must identify the re-entry stage and provide or reference the material needed there. A vague HELD status with no named next action is not enough to trigger a redo.

## 3. Live acceptance test — the gate after the paper proof

**Acceptance test: run the complete desks' chain with every handoff notification suppressed.**

The test must demonstrate that:

- The reconciler recognizes the initial owed stage from app/run state.
- Every subsequent stage starts from its required input artifact becoming available.
- A completed stage is recognized without its handoff notification.
- A HELD verdict generates and advances a redo through the same chain.
- No stage is duplicated while its attempt is active.
- Missing output beyond the declared stage window produces a named stall report, rather than silent waiting.
- The clean run reaches its final report and the redo run reaches its final report.
- The resulting stock and run records agree with the artifacts actually produced.

**Pass condition:** the chain completes from artifacts and state alone, with all handoff notifications disabled. No human has to announce a stage completion, relay a request, or manually kick the next desk. A run that only succeeds because a notification was restored, a coordinator manually advanced it, or someone intervened to start a stage does not pass.

This is the proof Ben asked for: the machinery must run unassisted by us.

## 4. Ship stage — named, later, and gated

- **Stage 1 — Desks-side build:** implement the reconciler and artifact-driven stage transitions in the existing desk orchestration layer. Include the redo route and stall reporting.
- **Stage 2 — On-paper proof:** demonstrate all three traces above. Any failed trace sends the design back for correction before a test request goes to Ben.
- **Stage 3 — Live proving test:** run the built machinery with every handoff notification suppressed. It must pass the acceptance test in §3.
- **Stage 4 — Phone adoption and ship:** only after Stage 3 passes, implement the same reconciler and state-derived trigger behaviour in the phone app. The app's writing and render triggers retain their settled separation: app start and written-stock depth initiate writing; play-start initiates render-only work from existing written stock. The phone must not introduce a second, contradictory trigger model.

"Ship the app with that machinery" therefore means the tested desks-side behaviour is carried into the phone's production chain — not that the phone build proceeds while the desks-side machinery is still unproven.

## 5. Open ruling for Ben — failed render review

The current master flow correctly says that a failed render review means the block does not air. It does not yet define the recovery destination. **Ben's ruling is required:** when Prod rejects a rendered block at render review, where does that block go next?

- **Back to Max:** Max receives a render redo using the existing inspected script and render inputs.
- **Back to Terry:** the block returns to writing for revision, then follows the normal inspection, Ed and render path.
- **Retired:** the block is closed without further work and receives a terminal disposition in the run report.

The reconciler must support all three as declared routes. It must not decide which route is correct. What Ben's ruling changes: the destination stage and the required input contract following a failed render-review verdict. A Max redo re-enters at Max; a Terry redo re-enters at Terry and follows the normal downstream chain; retirement closes the run. The reconciler, artifact-closed edges, stage windows, stall detection and reporting remain the same.

The HELD writing verdict is not this open question: its existing route is Prod's explicit rework call to Terry.

## 6. Proposed stage windows for Ben

Tonight's specimen gives actual timings for the first four desk stages: Prod plan ~1 minute; Scout supply ~2 minutes; Terry script ~3 minutes; Prod inspection ~2 minutes. Proposed initial windows — deliberately longer than observed times, allowing normal variation without letting a stalled stage wait indefinitely:

| Stage | Proposed window | Basis |
| --- | --- | --- |
| Prod planning | 5 minutes | Observed ~1 minute |
| Scout supply | 5 minutes | Observed ~2 minutes |
| Terry writing | 5 minutes | Observed ~3 minutes |
| Prod inspection | 5 minutes | Observed ~2 minutes |
| Terry rework | 5 minutes | Same writing stage; no separate redo clock |
| Ed editorial pass | 5 minutes, provisional | Same desk-stage allowance; not timed tonight |
| Max rendering and assembly | **Not numerically set yet** | The long stage; tonight's specimen provides no measured render duration |
| Prod render review | 5 minutes, provisional | Desk-stage allowance; not timed tonight |

The five-minute values are proposals, not established performance limits. The render window must be set from an actual measured render run; assigning it a number now would be inventing evidence. The window starts when the stage's required inputs are available and ends when the required output artifact lands. On expiry the reconciler records the stage as STALLED and reports the missing artifact. A long stage is not exempt from a window; its window simply needs evidence before Ben approves the value.

## 7. Trade flag — what this fix displaces and preserves

While the machinery is scoped and built:

- Tonight's proving run remains parked at the HELD rework gate. It is not manually advanced to make the specimen appear complete.
- The phone build remains behind the live acceptance test. No phone-side implementation is part of this build.

This fix displaces:

- The coordinator waiting for a desk handoff announcement before recognizing that its artifact has landed.
- Manual stage advancement as the means of keeping the chain moving.
- A redo being treated as an informal instruction that depends on someone noticing and relaying it.
- Silent waiting when an owed stage fails to produce its output.

This fix does not change:

- The desks, their responsibilities, prompts, skills or established papers.
- The catalog, its contents, Keeper authority or material rules.
- The production sequence and settled distinction between writing and rendering.
- Max's assembly as built in Phase 2. This scope changes how Max is triggered and how his completion is recognized; it does not redesign his assembly work.
- The phone's existing playback responsibilities or the settled programme schedule.

## 8. Corrections to the workout (Alex, on his own account)

1. A HELD verdict is a completed inspection stage, but not a completed production block. The reconciler must close that inspection attempt while opening the named rework transition. Treating HELD as merely an incomplete inspection would lose the distinction between a completed decision and the work that decision requires.
2. A redo is not a second pipeline. It is a new attempt at a named stage within the existing run. Its downstream transitions are the same as a first pass. Completed upstream artifacts remain available unless the named redo requires them to change.
3. The artifact must carry the instruction, not just the result. For a redo, the verdict and rework call must identify the destination stage and the inputs or references needed there. Otherwise the reconciler can detect HELD but cannot know what work is owed.
4. A notification is neither required nor authoritative. This applies equally to first-pass completion, rework calls, technical retries and later render-review recovery. The reconciler derives the next action from committed artifacts and run state.
5. A failed render review is not the same as a technical render failure. The latter already has a retryable route to Max. The former remains an open disposition for Ben. The machinery must preserve that distinction rather than quietly treating every failure as a retry.
6. The reconciler needs a terminal report as well as stall reports. A run should end with an explicit disposition: completed, retired, or failed/stalled with the reason and stage. A missing notification must never leave the run apparently alive forever.

## Recommendation (Alex)

Approve this as the desks-side scope, with the render-review destination and final numerical render window explicitly left for Ben's ruling or later measured evidence. The three paper traces are the gate before any tap request. Then build, suppress notifications in the live run, and only after that test passes take the same machinery into the phone.

The central repair is small in principle: **the work itself becomes the signal.** The coordinator no longer waits to be told that something happened when the artifact proving it happened is already there.

---

*End of scope. Awaiting Ben's tap. On his tap, Stage 1 (desks-side build) begins; Stages 2–4 follow in order, each gated as written.*
