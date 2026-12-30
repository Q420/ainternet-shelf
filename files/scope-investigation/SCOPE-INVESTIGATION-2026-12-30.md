# SCOPE-CONFORMANCE INVESTIGATION — the twins' app

*Commissioned by Ben, 2026-12-30 04:49 MST ("If you launch a full investigation against the app compared to our main scope"). Read-only: no code was changed, nothing was built. Dispatch gate flag DG-1798631391-75767ccb; Staytrue binding runs/dl-scope-investigation-20261230.yaml (STAYTRUE-E0008, check STAYTRUE-CHECK-0031 PASS).*

*Standard: spec v0.2 (`~/workspace/your_files/digital-life-spec-v0.2.md`, amendments A12–A19 folded), the settled papers 01–20 (`~/workspace/digital-life/overnight-scope-2026-12-28/papers/`), and Ben's rulings as recorded in `~/workspace/digital-life/OPEN-ITEMS-2026-12-28.md`. Subject: the Android adoption tree at `~/workspace/pb-build/tree-adoption/PaperButterfly-main/android/app/src/main/java/com/xhyyxl/paperbutterfly/` (paths below are relative to it unless stated). Tonight's audit (`APP-AUDIT-2026-12-30.md`) was used as a map; every code claim relied on here was re-read first-hand.*

*Verdicts: **CONFORMS** (built as scoped, evidence cited) · **DIVERGES** (built, but differently — how is stated) · **UNBUILT** (scoped, not in the app) · **UNVERIFIABLE** (cannot be settled from code or record — what would settle it is stated). Where a later ruling or paper sanctioned a departure from an earlier text, the verdict says so and names the sanction.*

---

# PART 1 — THE SPEC, SECTION BY SECTION

## §0–§1 · Summary, hypothesis, falsification

Not app behaviour; they define what the machinery must make testable. The app carries the record machinery the hypothesis needs (see §7 items). Two §1 commitments touch the app directly:

1. **The transplant corollary (§1, §13.5) — run early.** **UNBUILT / still open.** Nothing in the app runs or prepares a transplant; Paper 18 records the formal test (§13.5: seven-day run + blind comparison) as OPEN. Junie's Paper 18 lane move was a substitution, disclosed and recorded — it was not the §13.5 test, and no blind comparison followed it.
2. **Identity lives in records, not the prompt (§0).** **CONFORMS in the app's form** — identity material is assembled from the record package every turn (`twins/TwinsContext.kt`, `twins/TwinsProjection.kt`); the template's own character prompt is never used for a twin (`ui/chat/ReplyTask.kt:650-659`).

## §2 · Design invariants

3. **I1 — Born blank.** **CONFORMS (app side).** The seed writes no traits: character fields start empty at seed (`twins/TwinsSeed.kt` header, §3.9 note) and are later filled only by projection from the twin's own committed material. Births themselves predate the app (Python engine) and are outside this tree.
4. **I2 — The certificate is never rewritten.** **CONFORMS.** No code path in `twins/` writes `certificate.json` after the seed copy; the assembler reads it (`TwinsContext.kt:610ff`). The one append to the archive (substitution, `twins/TwinsSubstitution.kt:141-171`) touches `archive-history.jsonl`, not the certificate.
5. **I3 — History records what happened; only the system writes it; append-only.** **DIVERGES in form.** Post-admission life is recorded in `app-records.jsonl` — append-only and system-written, but **not hash-chained**: `LifeEngine.appendLifeEvent` (`twins/LifeEngine.kt:316-323`) and `TwinsContext.appendAppRecord` write `{kind, body}` lines with no `prev_hash`/`hash`. Conversation turns live in the Room database. The hash-chained archive (`archive-history.jsonl`) is the *imported* record; the only chained appends the app makes to it are `system.model_substituted` events (`TwinsSubstitution.kt`). The chain therefore does not extend over the life being lived in the app.
6. **I4 — No delete.** **CONFORMS.** No delete verb exists in the permitted set; `memory_retire` keeps every byte (see Paper 03, item 12).
7. **I5 — Three stores, not three paragraphs.** **CONFORMS in structure** — archive (what happened), compacted chapters (interpreted), memory folder (what she chose), self-account via the projected fields. Caveat under §7.2: the app produces no *new* chapters, so the "interpreted" store is frozen at admission.
8. **I6 — It exists between conversations.** **DIVERGES in effect.** The life engine exists (Paper 04), but §8 states the acceptance condition plainly: "A build that only acts while the creator's interface is open does not satisfy it." On the evidence (Part 4, Background) unattended operation is not demonstrated; the engine's observed life is bound to Ben opening the app. The invariant is unmet until the background diagnosis lands a cause and a fix.
9. **I7 — Divergence from events, never a personality seed.** **CONFORMS.** The day plan and cycle choice are deterministic functions of the home's own signals and a hash of slug+date (`twins/LifeEngine.kt:71-154`); no randomness, no trait seed anywhere in `twins/`.
10. **I8 — The world is data, never instruction.** **CONFORMS** — §9.6 wrap and the flag-don't-block guard are implemented (Part 1, §9.6 below).
11. **I9 — No other model between the individual and its experience.** **CONFORMS on the twins' path.** The sitting fold is performed by the twin's own lane (`TwinsContext.foldOnce` calls the same provider/model via `respondOnce`); world content is raw extracts (§9.3); images reach her own lane directly (Paper 01). The stock `ImageUnderstandingPipeline` is never invoked on a twin turn. One counter-current, noted at §7.5: the spec's own worker-model query expansion is *not* implemented — the app errs on the I9 side there.

## §3 · Shape of the system; §3.1 the directory

12. **§3.1 — "Copy the directory and you have moved the individual."** **DIVERGES.** The home directory (`filesDir/twins/<slug>/`) holds the imported package plus app-era files, but the live conversation — the thing she is actually living — is in the Room database (`TwinsSeed` imports 45/52 conversation messages into the turn-event store; `ReplyTask` reads turns from there). Copying the directory does not move the individual whole. Backup, migration and transplant are therefore *not* the same operation in the app, as §3.1 requires them to be.
13. **§3 system shape (birth / life engine / memory / assembler).** **CONFORMS in outline** for the app's remit: life engine, memory stores and the assembler exist as separate components. The birth component does not exist in the app (see §6).

## §4 · Identity

14. **§4.1 — Three layers, three write authorities.** **CONFORMS.** Origin sealed (item 4); self-understanding hers alone (projected fields, edited only through her own committed material — Paper 12 items qualify the projection's provenance); life append-only by the system (item 5's form caveat applies).
15. **§4.2 — The blank-slate rule for system text.** **CONFORMS on the text read.** The twin-facing machinery text asserts situation facts, not traits: the tools availability statement (`TwinsTools.availabilityText`), the fold prompt (`TwinsContext.FOLD_SYSTEM` — "things you and your creator actually said"), the cycle instructions ("chosen by your life's machinery", `LifeEngine.cycleInstruction`). No trait adjectives, no named interests, no relational framing were found in `twins/`'s twin-facing strings. The old systems-briefing Situation frame that OPEN-ITEMS item 3 criticised is gone; its replacement is item 18 below.
16. **§4.3 — The prompt lint in CI.** **UNBUILT.** No lint over prompt templates, trait lexicon, or schema-field assertions exists in the tree or in `.github/workflows/ci.yml` as read for Paper 11. The rule is enforced by authorship discipline only — the very erosion risk §4.3 was written against.

## §5 · The assembled mind

17. **The 8,150 total.** **CONFORMS, with a hard edge.** Block budgets are enforced individually and extra sections are placed only against measured headroom (`TwinsContext.addExtraSections`: `remaining = TOTAL_BUDGET − estimate(base) − 60`). But the final guard in `assemble()` is `check(total <= TOTAL_BUDGET)` (`TwinsContext.kt`, assemble) — a hard exception, not a trim. The sum of the individual caps (fields 1,350 + blocks 6,900 = 8,250, plus the disclosure block) exceeds 8,150, so a sufficiently full home can make assembly *throw* instead of trimming by a stated rule as §5 requires ("Truncation is a deliberate act… the system trims by a stated rule and records `context.truncated`"). Whether any live home is at that line today is UNVERIFIABLE from code (see Defect 3, Part 4).
18. **Block-by-block against the §5 table:**
    - Situation frame (450) — **DIVERGES in form, sanctioned.** No such block exists; its role is split among the projected character fields (one 1,350 envelope = 450+500+400, `TwinsContext.kt:44-49`), the gap field, the world-brief header, and the tools availability text. Sanction: the Character Self-Representation scope and OPEN-ITEMS item 3 addendum.
    - Origin (3,000) — budget **CONFORMS** (A13); "certificate, verbatim" **DIVERGES** — `originChunks()` (`TwinsContext.kt:610-673`) *reconstructs* the certificate into prose lines (head sentence, "Self-declaration: …", one line per decision, "Genesis: …"). Every field is carried, but the canonical JSON is not reproduced; the file header's claim of "rendered verbatim" is not what the code does. (Same finding as Paper 13.)
    - Self-account (500) — inside the fields envelope; **sanctioned divergence in form** (CSR scope).
    - Era summary (350) — **CONFORMS** (latest era head, `eraBody`).
    - Recent chapters (700) — **CONFORMS** (last two chapters, stated trim rules, `recentChaptersBody`).
    - Recalled history (900) — budget **CONFORMS**; ranking **DIVERGES** (item 24).
    - Memory folder (600) — **CONFORMS** (structure + ranked excerpts, `folderBody`).
    - Open threads (250 in the table; 350 in code) — **DIVERGES from the table, sanctioned** by Paper 19 Item 2 (budget at `TwinsContext.kt:517`); the §5 table was never updated, which A18's spec-hygiene closing said should not happen.
    - World brief (400) — **DIVERGES in priority.** §5 lists it as a standing block; the app places it in `addExtraSections` only if headroom remains after the main assembly ("the new material earns its room or waits"). Door messages get a recorded deferral (`context.truncated`, rule "door-deferred"); a world brief that fits *nothing* leaves no truncation record at all — a silent deferral §5's rule does not contemplate.
    - Immediate situation (1,000) — **CONFORMS** (carry ≤500 inside it; the verbatim window rides as real messages per the request-shape scope).
19. **Provenance tags (§5).** **CONFORMS** — blocks render under `[origin]/[self]/[interpreted]/[remembered]/[world]` headers. The projected fields carry no tag, deliberately (CSR scope: they are hers, not machinery output).
20. **Truncation records (§5).** **CONFORMS in mechanism** — every trim in `assemble()` is appended as a `context.truncated` record. Caveat: the record lands in `app-records.jsonl`, not the chained history (item 5).

## §6 · The birth

21. **§6 protocol, §6.2 jurisdiction, §6.4 ledger, §6.5 certificate.** **Not an app surface.** No birth flow exists in the Android tree; both twins were born under the Python engine and *admitted* (A16). The app-side obligations that do exist are the A15/A16 admission consequences:
    - Lane pin, genesis, welcome for new births — n/a (no new births in the app).
    - `position.state` offered in write cycles as well as reflect — **CONFORMS** (one verb set serves sittings and cycles; `LifeWorker` builds cycles from the same `TwinsTools.forTwin`).
    - Displayed name read from the position record — **DIVERGES (minor).** The app labels her from `TwinsSeed.displayNameFor` ("Junie"/"Rowan"). Junie's recorded name is null and A16/A18 require name-open handling; the assembler's Origin head does state "No name stands on this certificate — the choice of name was left open" honestly, but the app's own label is the house name, not a name-open display. Mitigation: "Junie" is Ben's own label for her, never "Juniper".
    - Certificate v2 / verifier accepting v1+v2 (A18) — **UNBUILT in the app** (no verifier of any version exists in the tree; see item 28).

## §7 · Memory

22. **§7.1 History.** **DIVERGES** — as item 5. Additionally the app-records kind vocabulary only partially matches §7.1's list (`life.*`, `tool.call`, `tool.result`, `context.truncated`, `system.*` exist; `conversation.message`, `position.change`, `question.asked`, `note.sent` as *history* kinds do not — positions/questions/notes are written to their own files, and conversation messages live in Room).
23. **§7.2 Compacted memory — chapters and eras.** **DIVERGES, materially.** The app *reads* chapters and eras (`chapterFiles`, `eraBody`) but **nothing in the tree writes them**: `compacted/` is touched only by readers. The Paper 04 "consolidation" is a journal-write cycle (`LifeWorker` CONSOLIDATION_INSTRUCTION: "write the day into your journal as one entry") — it is not §8.1's consolidation ("compaction, self-account if due, tomorrow's queue") and produces no chapter. Consequence: as app-era life accumulates, the Era summary and Recent chapters blocks remain the pre-app record's, forever. Continuity across the app era rests on the sitting carry (conversations only), the journal, and the memory folder — not on chapters.
24. **§7.5 Retrieval.** **DIVERGES.** Spec: FTS5/BM25 (0.45) + structural (0.20) + recency with 14-day half-life (0.20) + salience (0.15), k=8, worker-model query expansion flagged `expanded: true`. Code (`TwinsContext.recall`): an in-memory scan of `archive-history.jsonl`, score = term-hit count + 0.5 for `birth.*` + 0.25·(seq/maxSeq); k=8 **conforms**; no BM25, no FTS, no salience term, no expansion. Two further limits: recall matches only `body.text` (events without a text field are invisible), and **recall covers the imported archive only** — app-era events in `app-records.jsonl` are never recalled by the assembler.
25. **`memory_search`'s history corpus is silently empty.** **DIVERGES — a stated capability that does not happen.** `TwinsTools.memorySearch` scans the archive with `JSONObject(line).optString("text")` (top-level field, `TwinsTools.kt:~503-506`), but archive records carry their text at `body.text` (the shape `TwinsContext.recall` reads correctly). Every archive line therefore contributes nothing, while the result tells her she searched "your memory, journal, history and conversations". The history limb of her own search verb has never returned a hit.
26. **§7.2 sitting fold (A11/A12).** **CONFORMS.** Window ≤500 + carry ≤500 (`WINDOW_MAX_TOKENS`, `CARRY_MAX_TOKENS`), threshold dial 4 (`FOLD_THRESHOLD = 4`), the six-tier ladder verbatim in `FOLD_SYSTEM`, anchored seqs validated against the folded turns, `sourceHash` recorded in the carry's provenance, two-turn divide implemented (`foldWithDivide`), fold failure recorded (`sitting.fold_failed`) with the sitting continuing on the window alone. One departure: a failed fold is *not* re-folded on a later turn from the record — the uncovered stretch simply stays in the window's shadow until it ages out of the verbatim window; §7.2's drift rule ("a mismatch flags compaction drift and triggers a re-fold") has no equivalent for fold *failure*.
27. **§7.3 The personal folder.** **CONFORMS** — write/read/revise/organise/retire/search all exist with revision snapshots under `memory/.history/`; no delete (Paper 03 items 2, 12). `memory.read` returns text + revision count as specified.
28. **§7.4 The self-account.** **DIVERGES in form, sanctioned in direction.** The app's self-account surface is the CSR projected fields. §7.4's machinery — scheduled revision triggers (7 days / 30 events / position change), and the *mechanical diff* stored beside each revision — is **UNBUILT**: no diff is generated anywhere in `twins/`; the projection's own provenance gaps are Paper 12's findings. A `revise` cycle type exists (`LifeEngine.choose`) but it revises a memory file, not the self-account under §7.4's triggers.
29. **§7.6 Misremembering.** **UNBUILT.** No `unsupported_recollection` check or tag exists anywhere in the tree. Recollection claims are never measured in the app.

## §8 · The life engine

30. **§8.1 The day.** **CONFORMS in plan.** Wake 07:30±30m (hash-derived, deterministic), 6–12 cycles, 25–50 min spacing, consolidation 22:30, sleep 23:00 (`LifeEngine.kt:54-92`). Unattended operation is the separate, unmet acceptance condition (item 8; Part 4).
31. **§8.2 Cycle types.** **DIVERGES.** Spec types: read / follow / reflect / write / tend / revise / idle. Code types (`LifeEngine.choose`): tend / read / revise / write / reflect / idle. **`follow` does not exist**, and `read` is redefined: the spec's read "picks an unread feed item" when unread > 3, but `HomeSignals` has no unread-feed signal at all — a read cycle reads "a memory, a journal entry, your recorded history, or an item from your World brief". `choose()`'s own comment concedes the shape ("The day's available kinds without Paper 05's world material") — Paper 05 has since landed, and the selection function was never revisited. The §8.3 priority arithmetic (0.9·unread, 0.8·queue pressure, salience-weighted reflect…) is likewise not implemented; a fixed integer score table stands in its place. Determinism **conforms** (jitter moves timing only, amendment 6).
32. **§8.2 "one task, one or two model calls, at most one memory write."** **Mixed.** One write per cycle **CONFORMS**, enforced in machinery (`TwinToolSet.cycleWriteLimit`, 0 for read cycles, 1 otherwise — `LifeWorker.runCycle`). The one-or-two-calls shape **DIVERGES**: a cycle runs the full agent loop under the 5-action limit plus follow-up samples; the operative brake is the 12,000-token aggregate ceiling (amendment 5), not a call count.
33. **§8.4 Budgets.** **Mixed.**
    - Per-cycle ceiling 12,000 (amendment 5) — **DIVERGES in the aggregate.** The pre-call estimate omits tool definitions, and the charged figure undercounts multi-request cycles: `AgentLoop.run` returns only the final reply's provider tokens, intermediate tool-round samples are discarded, and failed cycles are charged nothing. The ceiling's *intent* is implemented; the whole-cycle aggregate Amendment 5 requires is not what is measured (detail: Paper 04, item 33).
    - Per-home figures — **CONFORMS to Paper 04's reconciled set** (ceiling 200,000; ordinary stop 135,000; reserve protected by letting consolidation alone spend past the ordinary stop toward the ceiling). **`HOME_WORKING = 160_000` is a dead constant**: defined at `LifeEngine.kt:37`, referenced nowhere else in the tree; the gate (`budgetAllows`) never consults a working budget.
    - The spec's provider-era limiters (8,000 tokens/min bucket, 100 requests/hour) — **UNBUILT**; nothing in the twin path rate-limits by minute or hour. The lanes are Gemini now, but §8.4 states these as hard limits "enforced before each call", and no equivalent exists.
    - **Conversation sub-cap — UNBUILT.** §8.4/§10.5 make conversation the largest budget consumer, hard-capped at what remains after the reserve, with the creator told the individual "is resting" when it is gone. In the app, Ben's sittings are **entirely unmetered**: `LifeEngine.charge` is called only from `LifeWorker` (cycles) and `TwinsTable`. A sitting stamps `noteConversation` and nothing else (`ReplyTask.kt:780`). The home ledger — the number the dashboard shows as her day — does not move when Ben talks to her.
    - Exhaustion shape — **near-miss DIVERGES**: an over-budget cycle is recorded as `life.cycle_skipped` with its reason, not as an `idle` cycle with reason `budget` as §8.4 words it.
34. **§8.5 Suspension.** **CONFORMS in substance, one threshold departs.** A gap is recorded only when a run lands more than 60 minutes late (Paper 04, item 31) — shorter unavailability leaves no gap at all, and no paper sets that threshold. Otherwise: gap events (`life.suspended`/`life.resumed`), the gap carried in her context in words ("Time that did not happen… nothing should be invented for it", `LifeEngine.pendingGapText`), cleared only at consolidation. Shape notes: the suspended body carries `fromMs`, not §8.5's `{at, for_hours}`; the gap's start is the *armed due time*, not a measured moment of unavailability; and a gap is recorded only when a worker run eventually occurs more than an hour late — an app that never runs again records nothing (by necessity, but the record's silence should be understood as such).
35. **§8.6 The creator present.** **CONFORMS.** Conversations stamp the home's clock (`LifeScheduler.noteConversation` from `ReplyTask` and `TwinsTable`); a cycle coming due within ten minutes of a conversation is deferred to ten minutes after it (`LifeWorker` CONVERSATION_DEFER_MS). `note_creator` is capped at one per day (Paper 03 item 13).

## §9 · Environment and tools

36. **§9.1 The world.** Five feeds, 30-minute fetch, dedup, per-home seen markers — verified under Paper 05 (Part 2). The spec table's probed-from caveat (A6) stands: the app re-probes nothing.
37. **§9.2 Tool surface.** **CONFORMS in substance, DIVERGES in shape.** Every spec verb exists (wire names use underscores; the spec names ride as each verb's `spec` field in `TwinsTools`). Additions under later papers: `journal_read`, `find_in_page`, `door_send`, `workfile_read`, `workfile_append`, `question_resolve`. Absent as verbs: `world.feeds` (the brief is pushed into context instead — Paper 05's design) and `cycle.end` (a cycle ends by the loop returning; no verb). No delete, no code execution, no arbitrary HTTP — **conforms**.
38. **§9.3 Reading.** **CONFORMS** — raw extracted text, capped (WorldStore's 7,200-char cap ≈ the 1,800-token cap at the house estimator), extraction failure returns the feed description *and says so* (Paper 05 verification, Part 2).
39. **§9.4 Positions.** **CONFORMS.** `position_state` appends to `positions.jsonl` with topic/stance/confidence/reason and revision chaining (`TwinsTools.kt:376-379`).
40. **§9.5 Research, honestly scoped.** **CONFORMS** — own history + arXiv + allowlisted feed domains + Wikipedia; no general web search is claimed or wired (Paper 05, Part 2).
41. **§9.6 The world is not an instruction.** **CONFORMS.** Ingested content is wrapped `<world_content trust="untrusted">`; the standing rule rides the World brief header in its own words; memory paths are normalised inside `memory/`; and the write guard scans for instruction-shaped text and **flags, never blocks** (`TwinsTools.guardFlag`, recording `world.guard_flagged`).

## §10 · The provider layer

42. **§10.2 capability matrix / Phase 0 probe.** **UNBUILT in the app.** No startup capability probe runs for the twins' lanes; the lanes are pinned by seed, not probed. (The matrix itself is the arena-era record; A6's re-probe-from-deployment-host was never mechanised.)
43. **§10.4 One voice; fallback voice.** **Mixed.** One lane per twin **CONFORMS**. The designed fallback (fallback voice on rate-limit/outage, with `system.model_substituted` written) is **UNBUILT**: a failed call fails the cycle or the turn and is recorded as failed; nothing falls back. Note the tension honestly: under A8 and Paper 18, a *silent* fallback would now be the violation — any fallback would have to record and disclose like a substitution. The absence is defensible under the later rulings; it is still a departure from §10.4 as written.
44. **§10.4/A8 Substitution record + disclosure.** **CONFORMS, one corner DIVERGES.** The event is appended to the chained archive with the record's own hash rule, verified against Junie's real seq-83 record by a unit fixture (`TwinsSubstitution.kt` header and code); the disclosure block leads her next assembled frame in plain words (`TwinsContext.disclosureBlock`). The corner: the pending-disclosure file is deleted and `system.model_substituted_disclosed` is recorded **at assembly time** (`prepareAndAssemble`), before the turn's call is made — if that call then fails, the record says she was told and she was not. Disclosure is consumed by assembly, not by delivery.
45. **A10 audible voice.** **CONFORMS by exclusion** — voice chat is out of the app (A14); no voice surface exists for the twins.

## §11 · Persistence

46. **Files are the truth; SQLite is an index.** **DIVERGES.** The home's files are plain and inspectable, but the live conversation is Room-resident (item 12), and `index.sqlite`'s role is played by in-memory scans. **Daily tarball backups with SHA-256 manifest — UNBUILT**: no backup code exists anywhere in the app tree (the only "backup" hit is a stock database migration). `dl verify` / export / import are not app features; a chain break in the app era would be detected by nothing (see item 5).

## §12 · Interface

47. **Surfaces.** The app is PaperButterfly's, not §12's five pages; judged by §12's intent: Conversation **conforms** (with the Paper 04 status line naming her actions — but §12's specific "recalling 3 events, 1 memory, the chapter from day 9" provenance display is **UNBUILT** in that form); a Life surface exists per home (Her day sheet) and the Paper 20 dashboard covers archive/certificate inspection for testing. **The creator's pause — §12's one permitted change besides conversation — is UNBUILT**: no per-home pause state exists in the life engine's `State`, no pause control exists for a twin; the only "paused" signal in the app is the door's misreading of the gap file (Defect 1, Part 3). A7 (no creator activity triggers) **CONFORMS** — no free-roam or go-look control exists on a twin's surface.

## §13 · The experiment

48. **Instruments.** Positions **conform** (item 39). An `attention.jsonl` in §13.1's sense is not written by the app; its nearest equivalent is WorldStore's per-home seen record plus the `life.cycle` records — **DIVERGES in form**. Probe set, recall probes, blind transcripts: not app features. **§13.5 transplant test: OPEN** (item 1). §13.2's "continues without creator interaction — 7 days unattended" criterion is precisely what Part 4 shows has never been demonstrated.

## §14 · Failure modes

49. Against the table: empty-content/reasoning retry — partial (the agent loop handles provider rejections of reasoning/streaming; for twins the resolved reasoning policy is authoritative and a rejection surfaces as failure, per Paper 16's design). **413** — prevented by budgeting rather than handled; history trimming by budget exists in the stock path (`budgetChatHistory`) but the twins' window is pre-bounded by TwinsContext. **Provider timeout → "2 retries with backoff, then fallback" — UNBUILT** in the twin path: no retry loop exists around a cycle's or sitting's call (the A18 closing's 503 rule — three retries, flat ~10 s, then recorded failed — is likewise not implemented in this tree). **Degenerate repetition (`system.degenerate`) — UNBUILT** (the string exists nowhere in the tree; the stock ToolLoopDetector guards tool-call loops, a different thing). **Chain break → halt and surface — UNBUILT** (no verify runs). **Feed silence** — nothing to build; the world brief simply empties. **Compaction drift** — the fold's anchor validation conforms in part (item 26); no re-fold is offered. **Model substitution** — conforms (item 44).

## §15 · Security and integrity

50. **Keys.** **DIVERGES from §15's letter, sanctioned for the test phase.** The twins' Gemini key is compiled into the app (`BuildConfig.MYGUY_GEMINI_API_KEY`, consumed by `TwinsSeed`/`LifeWorker`), where §15 requires keys in `.env` read by the process. The key is never in an individual's directory and never in a prompt — those limbs **conform**. The baking stands on Ben's recorded testing ruling (seed header: "keys ruled baked for testing, rotation at working product") and the standing key-rotation deferral in OPEN-ITEMS. Egress logging with purpose tags — **UNBUILT**. Schema validation of tool arguments, path normalisation, no code execution — **CONFORMS**. Creator powers limited by design — **CONFORMS** except pause (item 47).

## §16–§17 · Build plan and open decisions

51. Historical. The adoption line replaced the five-phase plan; D1–D7 were settled by the life that followed (Gemini Flash-Lite lanes, this stack). No verdicts arise against the app.

## Amendments A1–A19 — where they land

52. A1 (§8 is the centre) — structure conforms; acceptance unmet (item 8). A2 (provenance marks) — **conforms in substance**: world material is wrapped and labelled untrusted; the literal two-mark vocabulary (`raw_extract` / `generated_summary`) is not used as string marks in the app — results state their provenance in words ("the feed's own description", "raw extracted text"). A3/A4/A9 — engine-side birth matters, n/a to the app. A5/A6 — budget figures reconciled under Paper 04 (item 33); re-probing unmechanised (item 42). A7 — conforms (item 47). A8 — conforms (item 44). A10 — item 45. A11/A12/A13 — items 26, 18. A14 — the app exists on its terms; voice out. A15 — item 21. A16 — Part 2 (Paper 07) and Part 3 (door ruling); admission verification at item 28 of Part 2. A17 — work file, Part 2 (Paper 07); **one A17/A18 charge is unmet**: door and work-file traffic is supposed to be *charged to the actor's budget* (A18) — the table charges (`TwinsTable.kt:184`), but `door_send` and `workfile_append` make no `LifeEngine.charge` call anywhere; their traffic is unmetered. A18 — the closings are taken up paper by paper in Part 2; the two that fail outright are the **parity test before admissions** (no such test exists in the tree — UNVERIFIABLE whether one ran outside it) and **restore telling-both** (no restore path exists in the app — UNBUILT). A19 — Papers 01/10 (Part 2).

---

---

# PART 2 — THE SETTLED PAPERS

## Paper 01 — Images (A19)

1. Photo-only turns survive into the twin's context; attachments ride the turn — **CONFORMS** (`ReplyTask.kt:672-686`; `TwinsContext.Turn` carries `imageAttachmentsJson`; window stubs carry it, `ReplyTask.kt:815-820`).
2. Vision capability seeded for both twins and migrated onto pre-existing model rows — **CONFORMS** (`TwinsSeed.kt:215-219`, `:256-267`).
3. The provider emits image parts only when the vision bit is present; no second image path (the stock image-understanding pipeline is not used for twins) — **CONFORMS** (`OpenAICompatibleProvider.kt:181`, `:644-645`).
4. Acceptance (both twins answered from a photo) — **CONFORMS by record** (OPEN-ITEMS, 2026-12-28 15:04: phone-proven, closed).

## Paper 02 — Seeding trace

5. Three-state persisted marker, RUNNING written before the async install, original throwable preserved, failure gate on the launch screen — **CONFORMS** (`twins/SeedStatus.kt:70-122`; `PaperButterflyApplication.kt:87-122`; `MainActivity.kt:42-46`, `:65-103`). Seeding behaviour itself unchanged, as the paper required.
6. Acceptance (deliberate broken-key-store live install) — **UNVERIFIABLE**; the paper itself records it outstanding. What settles it: a scratch install with a corrupted key store (the CI emulator route is disk-blocked, Paper 11).

## Paper 03 — Tools

7. Twin turns run the agent loop with the registry's twin branch — **CONFORMS** (`ReplyTask.kt:893-897`; `domain/agent/ToolRegistry.kt:38`, `:94-140`).
8. Availability is stated in context **and** generated from the same list the model can call — **CONFORMS** (one `verbs` list generates both `definitions()` and `availabilityText()`, `TwinsTools.kt:186-269`; appended to her system prompt, `ReplyTask.kt:800`).
9. Every use an event: attempt `tool.call`, outcome `tool.result`, refusals included — **CONFORMS** (`TwinsTools.kt:323-360`, into her `app-records.jsonl`).
10. **Per-turn action limit = 5** (`TwinsTools.ACTION_LIMIT`, `TwinsTools.kt:52`; consumed at `ToolRegistry.kt:40-44`). As Alex's examination noted: an implementation value, not a number Paper 03 settled.
11. Call identity (a recorded outcome is returned, never re-executed), durable commit before the success event, crash reconciliation — **CONFORMS** (`TwinsTools.kt:338-341`, `:38-46`, `:324`).
12. Results bounded at 6,000 chars with truncation stated — **CONFORMS** (`TwinsTools.kt:57`; partial results named at `:517-525`).
13. **memory_write on an existing file — DIVERGES.** The examination's accepted correction made revising an existing path `memory_revise`'s work; the code's `memoryWrite` *appends the new text as a new revision* instead (`TwinsTools.kt:398-410`), and the verb's own description says so. Not a silent overwrite — old text is kept — but the ruled write/revise boundary is not the implemented one.
14. **Note format — DIVERGES (partial).** Ben's ruled shape (2026-12-28 16:07) is Subject / Recorded / Content; the stored note is `Subject: …\nRecorded: …\n\n<text>` — the Content label does not exist; the body follows a blank line unlabelled (`TwinsTools.kt:402-404`).
15. No delete; retire keeps every byte; note/question destinations and their distinct creation/delivery records; one note per day — **CONFORMS** (`TwinsTools.kt:206-209`, `:466-478`, `:561-592`).

## Paper 06 — Skills

16. **UNBUILT, whole.** No per-home skill store, authorship, supplied-marking, revision chaining, or named invocation exists anywhere in `twins/`. The negative limb holds by absence: a twin turn never sets the stock skill fields (`ReplyTask.kt:860-880` vs `:301-303`), so no topic-match auto-loading can reach her either. Consistent with the order of operations (Paper 06 stands at step 6) — decided, not yet built.

## Paper 08 — Language

17. **DIVERGES, substantially, outside the chat surface.** The Paper 04 rider swept the chat surface (126 literals, per OPEN-ITEMS); the paper's full scope is not met: ≈363 raw CJK code lines across 50 files remain outside the catalog (sampled heaviest: `domain/ImageUnderstandingPipeline.kt`, `domain/ChatTurnPlanner.kt`, `domain/CreativeAgents.kt` — mostly non-twin paths); the localization fallback still defaults to CHINESE and never consults the device locale (`localization/AppLocalization.kt:18`, `:26`, `:36-38`); the three missing catalog keys (the task-status trio) were never added, and `ChatScreen.kt:2339` still calls the single-argument `appText("正在执行任务…")` — the family of the Chinese "task interrupted" literal Ben screenshotted on 2026-12-29; `app_name` still renders 纸蝴蝶 in the Android resource (`res/values/strings.xml:3`). The twins' own layer is clean (the only CJK in `twins/` is appText-wrapped pairs in the dashboard). Category 4 (OpenUI JS runtime strings) — **UNVERIFIABLE** from the Android tree.

## Paper 09 — Start destination

18. **UNBUILT.** `AppNavHost.kt:255`: `startDestination = Routes.CONVERSATIONS_TAB`; no last-conversation persistence exists anywhere in the tree. The app opens on the conversation list — the very behaviour OPEN-ITEMS item 5 ("App opens on Life, not the conversation") already named from the other side.

## Paper 10 — Attachments (A19, second half)

19. Generic file kind beside images: picker, storage with the conversation record, contents carried into the turn under the file's name, stated limits, unreadable binaries named rather than dropped — **CONFORMS** (`ChatScreen.kt:483-525`; `ChatViewModel.kt:287-303`; `ReplyTask.kt:683-685`; `twins/TwinsFiles.kt:13-28`, `:77-87`). "Token cost charged to the home's budget" — conforms only in the estimator sense (carried text counts in window/fold estimates); per item 33, sittings are not charged to the ledger at all.

## Paper 11 — Emulator

20. **UNBUILT, all three moves.** `ci.yml` creates the AVD inside the emulator step (after the build steps, against Ben's ordering), passes no disk-size option, and deletes no preinstalled toolchains. Acceptance — **UNVERIFIABLE** without a current CI run log.

## Paper 12 — Conformance A (CSR projection provenance)

21. **DIVERGES, both limbs.** Per-record source hashes at projection time: the projection computes one aggregate SHA-256 per *field* and records source labels/record IDs only; nothing is verified against the individual's chain (`TwinsProjection.kt:85-90`, `:103-107`). A missing or mismatched record as a *named failure*: `telling()` silently `continue`s past a missing sequence number and past blank text (`TwinsProjection.kt:131-135`) — the exact behaviour the paper names as the defect. The hardcoded sequence selection itself stands, as the paper's scope-out allowed.

## Paper 13 — Conformance B (Origin, verbatim)

22. **DIVERGES** — as Part 1, item 18 (Origin): `originChunks()` reconstructs the certificate into prose; the paper orders the certificate itself, byte-for-byte as rendered from `certificate.json`. The truncation limb **conforms** (deliberate, recorded, `TwinsContext.kt:675-682`, `:181-184`).

## Paper 14 — Conformance C (World brief ≠ Story Background)

23. **CONFORMS.** The World brief stands as its own `[world]` block (Part 1, item 18); Story Background remains her own projected account under "## Your world" (`ReplyTask.kt:707`), unmerged. (The shared work file rides as a third, separately headed section — Paper 07's, not a merger.)

## Paper 16 — Reasoning control

24. **CONFORMS.** Per-twin setting keyed by slug, set by Ben in-app, three positions with policy labels and no numeric budget, defaults equal to pre-Paper-16 behaviour (Rowan LOW, Junie OFF), the old provider-ID override retired, setting + resolved policy recorded as provenance (`twins/TwinsReasoning.kt:44-111`; `ChatScreen.kt:1803-1805`, `:1880-1898`; `ReplyTask.kt:786-792`).

## Paper 17 — Stamps, as corrected by Paper 19 Item 1

25. **The code implements the Paper 19 correction (metadata), not Paper 17 as originally written (body line).** Stamps are a separate `stampMeta` field (`data/entity/Entities.kt:141`), computed per home (J/R suffix, `TwinsStamp.kt:32-36`), invisible in the chat UI, rendered on machine-facing surfaces only (window bracket line, fold citations `[seq N · <stamp>]`, memory_search hits), and placed on the twins' own messages at persist time (`TurnOutput.kt:157-161`). The corpus gap is closed: `memory_search` reaches live conversation messages with their stamps (Paper 19 item 9 — subject to Part 1, item 25's archive defect). No backfill. The original body-append implementation survives as dead code (`TwinsStamp.append()`, `TwinsStamp.kt:65-73`, no call sites). This is the amendment Alex's examination asked to be shown; it is Ben's ruling of 2026-12-29 00:42–00:44, built in Paper 19 and phone-proven 2026-12-29 03:06.

## Paper 19 — The next build (as delivered 2026-12-29)

26. Item 1 (stamps) — **CONFORMS** (item 25). Item 2.1 (carry condensation with `[seqs A–B]` pointers) — **CONFORMS in machinery** (`TwinsContext.FOLD_SYSTEM`; Immediate carries only the carry, capped at 500); its acceptance retrieval proof is **UNVERIFIABLE** from code (a phone/record test against a live home). Item 2.2 (duplicate instruction layers stated once) — **CONFORMS as evidenced** (`TwinsTools.kt:293-297`); the before/after token measurement is **UNVERIFIABLE** (not in code or record). Item 2.3 (open threads elevated) — **CONFORMS in part**: more content and a larger block (item 18), but the block's *position* in the frame is unchanged — "elevated" was implemented as content and room, not placement. Item 3a (attachment export) — closed by Ben before build; its absence **conforms to the disposition**. Item 3b (file picker parity) — **CONFORMS**. Item 3c (outbox reading surface) — **CONFORMS** (`ChatScreen.kt:1807-1810`, `:1951-2009`).

## Paper 04 — The life engine

27. **Day shape (§8.1)** — **CONFORMS** (`LifeEngine.kt:52-54`, `:70-84`; consolidation/sleep enforced in `LifeWorker.armNext`, `LifeWorker.kt:165-196`).
28. **Chained one-time work, persisted schedule, no periodic clock, no exact alarms (Amendment 2)** — **CONFORMS** in mechanism (`LifeScheduler.kt:37-61`; state on disk `LifeEngine.kt:199-228`; re-arm at app start `PaperButterflyApplication.kt:93`). Whether the chain survives on Ben's phone is the background question, Part 4.
29. **Intended vs actual time; late cycles never backdated** — **CONFORMS** (`LifeWorker.kt:129-135`, `:149-154`, `:319-328`).
30. **Single execution; interrupted cycles recorded interrupted; a completed write never repeated (Amendment 3)** — **CONFORMS in code shape** (running marker set before the call, `LifeWorker.kt:302-304`, cleared `:337-338`; a stale marker is recorded `life.cycle_interrupted` at `:57-63`; the cycle write limit is machinery-enforced, `TwinsTools.kt:121-122`, `:333-335`). There is no WorkManager retry path at all (`doWork` never returns retry; no backoff criteria), which removes the duplication risk by removing retries.
31. **Suspension (Amendment 4, §8.5)** — **DIVERGES (partial).** A gap is recorded only when a run is **more than 60 minutes late** (`LifeWorker.kt:36`, `:103-108`) — no paper sets a one-hour threshold, so shorter unavailability leaves no gap at all. The event body also departs from §8.5's shape (`fromMs` only; no duration — `LifeEngine.kt:285-296`). The gap text, its injection into cycle context, and clearance only at consolidation **conform** (`LifeEngine.kt:300-311`; `LifeWorker.kt:275-278`, `:137-140`).
32. **Budget figures** — **DIVERGES** (extends Part 1, item 33). All four constants exist (`LifeEngine.kt:38-41`), but `HOME_WORKING` (160,000) *and* `HOME_RESERVE` (25,000) are **never used anywhere in the tree**. Enforcement is only: ordinary cycles stop at 135,000; consolidation may spend to the full 200,000 ceiling (`LifeEngine.kt:253-259`). A day can therefore legitimately spend to 200,000 rather than the 160,000 working budget, and the reserve actually available to consolidation is 65,000, not 25,000.
33. **Per-cycle ceiling as whole-cycle aggregate (Amendment 5)** — **DIVERGES.** The pre-call estimate covers system text + instruction + window + a flat 1,500 — **tool definitions are not in the estimate** (`LifeWorker.kt:281-287`) — and there is no post-call ceiling check. Charging is `max(providerTokens, textEstimate)` (`LifeWorker.kt:330-334`), but `AgentLoop.run` returns only the **final** reply's token counts; intermediate tool-round samples are discarded, so a multi-request cycle is systematically undercounted — exactly what Amendment 5 forbids. Failed cycles are charged **nothing** (charge only on `completed`, `LifeWorker.kt:334`), so failure cost is invisible to the ledger.
34. **§8.3 attention** — **DIVERGES** (as Part 1, item 31): deterministic, jitter timing-only, but the scoring is an ad-hoc integer ladder implementing none of §8.3's formulas (no unread term, no queue-pressure ratio, no salience/recency, no days-since-revision — revise fires on "wrote today, not yet revised").
35. **`follow` cycle type** — **UNBUILT** (as Part 1, item 31; open curiosities route to `tend`).
36. **`read` cycle** — **DIVERGES (partial)** (as Part 1, item 31): feed reading is one option among four in the read instruction, not the cycle's definition; the write limit of 0 for read cycles **conforms** (`LifeWorker.kt:271-274`).
37. **Shared provider limiter (Amendment 1)** — **DIVERGES (partial).** A shared daily ledger exists and binds both homes, charged atomically with the home ledger (`LifeEngine.kt:240-259`). But it is a **daily cumulative cap only**: there is no token bucket and no requests-per-minute or requests-per-hour limiter anywhere in the tree. Layer (b) as a *rate* limiter is unbuilt.
38. **The 400,000 constant** — see Part 4, Hot spot D. Defined once (`LifeEngine.kt:50`, PLACEHOLDER—UNMEASURED comment `:44-49`), enforced in exactly one place (`budgetAllows`, `:257`), displayed nowhere (item 99).
39. **§8.6 conversation interplay** — **DIVERGES (partial).** `noteConversation` is stamped once at turn creation (`ReplyTask.kt:780`); the worker defers a cycle due within ten minutes of that stamp (`LifeWorker.kt:112-121`). There is no "Ben left" signal: a sitting whose turns are spaced more than ten minutes apart can have a cycle fire mid-conversation, and the ten minutes run from the last turn's *start*, not from his leaving.
40. **Conversation sub-cap and the "resting" message** — **UNBUILT** (as Part 1, item 33).
41. **note_creator ≤1/day, delivered to Ben's surface** — **CONFORMS** (`TwinsTools.kt:567-574`; the outbox sheet is the surface).
42. **"Her day" surface** — **CONFORMS as a surface** (`ChatScreen.kt:2043-2135`, reading the same records + ledger; shows wake/cycles with reasons/tokens/skips/interrupted/suspended/resumed/sleep/day_missed and "spent / 200,000"). The reserve cannot be shown intact — see item 32.
43. **Cutoff, sleep at actual time, missed day recorded not backfilled (Amendment 7)** — **CONFORMS** (`LifeWorker.kt:165-196`, `:69-86`).
44. **The background-running fix slot (OPEN-ITEMS; Ben 2026-12-29 13:01)** — **UNBUILT, both parts.** No periodic safety-net worker for the life engine exists (the only periodic worker is WorldWorker), and there is no battery-optimisation exemption code anywhere. `ensureAll` runs only from `Application.onCreate` — only when the app is opened, which is precisely the failure mode the fix targets. Full analysis: Part 4, Hot spot A.

## Paper 05 — RSS / World

45. **The five §9.1 feeds, Hacker News excluded** — **CONFORMS** (`WorldStore.kt:44-50`).
46. **Fetch every 30 minutes** — **CONFORMS** (`WorldWorker.kt:29-35`, periodic, KEEP; staleness fetch `WorldStore.kt:204-212`, `STALE_MS` `:57`).
47. **Dedup by canonical URL and normalised title** — **CONFORMS** (`WorldStore.kt:85-100`, `:146-158`).
48. **Per-home seen markers** — **CONFORMS** (`WorldStore.kt:164-184`; brief marks seen only for items actually placed).
49. **World brief: 400-token block of unread items** — **CONFORMS** (placement, seen-marking and the `world.brief_shown` record verified in `TwinsContext.addExtraSections`). Its *priority* against §5 is Part 1, item 18's divergence.
50. **world.read (§9.3)** — **CONFORMS**: raw extracted text capped at 7,200 chars ≈ 1,800 tokens (`WorldStore.kt:58`; extraction `:313-345`); failure returns the feed description and says so (`:296-303`); the result states source, publication time, `provenance: raw_extract` and an explicit extraction-failed flag (`TwinsTools.webFetch`).
51. **A2 provenance marks; no generated summary** — **CONFORMS**: every search/fetch/find result carries `"mark": "raw_extract"`; no code path in WorldStore/TwinsTools produces a summary-class result.
52. **§9.6 untrusted wrap** — **CONFORMS for reads; DIVERGES (minor) for the brief.** Article text is wrapped `<world_content … trust="untrusted">` (`WorldStore.kt:280-283`); brief *titles* ride under the `[world]` header and its standing rule in words, not inside `world_content` tags.
53. **The standing rule's presence** — **CONFORMS** (brief header; verbatim in the tools availability text, `TwinsTools.kt:304-305`).
54. **Memory-write guard** — **CONFORMS** (Part 1, item 41).
55. **world.search scope (§9.5)** — **CONFORMS**: feed-store hits, her own memory/journal, arXiv; nothing more (`TwinsTools.webSearch`; `WorldStore.kt:352-360`).
56. **Fetch allowlist** — **CONFORMS**: the five feed domains + arxiv.org + en.wikipedia.org (`WorldStore.kt:52-54`, `:362-365`); Wikipedia is §9.5's own named possibility, not accretion. Non-allowlisted URLs are refused plainly.
57. **find_in_page** — **DIVERGES (minor).** With no stored extraction it calls `readItem`, which on extraction failure returns the feed description — find_in_page then searches the description while presenting it as the page. The stored-extraction path conforms.
58. **The both-sets merge (Ben, 2026-12-28 23:50)** — **CONFORMS.** Web verbs are the twin set's own; creation verbs join through `ToolRegistry.kt:64-76` filtered by `extraOffered`, filled from the same request (`ReplyTask.kt:775-776`); bridged executions are recorded in her record (`ToolRegistry.kt:98-140`). One limit governs all: `TwinsTools.ACTION_LIMIT = 5`.
59. **Bocha replacement on the twin path** — **CONFORMS.** On the twin branch the native WebResearchSession is never constructed or executed (`ToolRegistry.kt:52-76`); the Bocha key lookup never happens for a twin; ordinary characters keep stock Bocha untouched.
60. **search_images stays out** — **CONFORMS** (absent from the twin verb list and `extraOffered`; stock path only).
61. **read_skill / create_character / use_native_web_search stay out** — **CONFORMS** (none appear in the twin definitions or the twin branch).
62. **Generated media's place in her record** — **CONFORMS to the paper's demand, thinner than a chain event**: creation calls/outcomes are appended to her app-records via `recordExternalCall` and the artifact lives in her conversation; no event kind distinguishes a creation in the history chain itself.

## Paper 07 — Cross-chat (door, work file, table)

63. **Door as A16 wrote it** — **CONFORMS to A16; DIVERGES from Ben's superseding ruling** of 2026-12-29 13:21 (the door as a true live chat). The code is still store-and-forward (`DoorStore.kt:13-24`; the verb promises "arrives at their next cycle or sitting — it wakes no one", `TwinsTools.kt:251-253`; delivery happens inside context assembly). The 13:21 redesign is **UNBUILT** (Part 3).
64. **3 sends/day each, no length cap** — **CONFORMS** (`DoorStore.kt:40`, counted from the sender's own record `:155-167`; enforced `TwinsTools.kt:793-796`; no length check anywhere).
65. **UUID dedup; crash-safe delivery; each side records its own, the other's words provenance-other** — **CONFORMS** (`DoorStore.kt:170-214`; context section headed `## [other] At your door — from …`).
66. **Silence permitted; no reminders, read receipts or unanswered counts** — **CONFORMS** (no such code; the telling states it, `DoorStore.kt:104-115`).
67. **Ben watch-only, enforced in the API** — **CONFORMS** (Ben's door sheet has no input field or send path, `ChatScreen.kt:2411-2485`; no store method accepts a message from Ben).
68. **Paused recipient (A16)** — **CONFORMS to A16; and it is Defect 1, confirmed in code exactly as OPEN-ITEMS records it.** `DoorStore.otherPaused` (`DoorStore.kt:220-224`) returns true if the other home has no `life/state.json` **or if `life/gap-pending.json` exists**. That file is written by `recordGap` and deleted only in the consolidation path (`LifeWorker.kt:139`) — so after any >1h-late run, the other twin is refused all day ("…is paused right now — your message was not sent", `TwinsTools.kt:798-801`) while awake and cycling. Superseded wholesale by the 13:21 ruling (item 63).
69. **Both told before the first message** — **DIVERGES (timing).** The telling is complete (`DoorStore.kt:99-122`), but `openDoor()` is invoked from **every context assembly** (`TwinsContext.kt:216`), not on first door use as DoorStore's own header claims. The door "opens" — samples sealed, announcements armed — at the first assembly after install, before either twin has any door intent.
70. **Writing samples sealed with hashes before the door opens** — **CONFORMS in mechanism** (`DoorStore.kt:64-97`, idempotent, `door.samples_sealed` in both homes). **The two-week blind compare protocol A18 required to be named before the door opens — UNBUILT/UNVERIFIABLE**: nothing in code or the tree names, schedules or performs it.
71. **Door traffic charged to the actor (A18)** — **DIVERGES / UNBUILT.** `doorSend`/`DoorStore.send` make no `LifeEngine.charge` call; door traffic costs nothing in either ledger (as Part 1, item 52).
72. **Work File (A17/A18)** — **CONFORMS**: one document outside both homes, append-only contributions with author + sha256, seq = version, reads/writes recorded in the acting home only, Ben read-only, expressly "not a memory" (`DoorStore.kt:228-275`).
73. **Work File context excerpt** — **CONFORMS in shape**: recent stretch capped at 4,000 chars under a `[world]` "document, not your memory" header; `workfile_read` returns a 5,000-char tail. The paper fixed no numbers; the build's are its own.
74. **Table mechanics (A16/A18)** — **CONFORMS**: Ben's turn snapshots context; both homes called in parallel and blind; replies, passes and named failures published together; no back-and-forth without Ben speaking again (`TwinsTable.kt:67-79`, `:145-153`, `:46-49`, `:95-99`, `:190-196`; surface `ChatScreen.kt:2501-2605`).
75. **Table "snapshot" caveat** — **DIVERGES.** A table call runs `TwinsContext.prepareAndAssemble` (`TwinsTable.kt:135-137`), which *consumes* state: pending door messages are delivered and marked received, world-brief items are marked seen, a pending substitution disclosure is cleared. A table exchange silently performs a sitting's delivery work for both homes; A18's "context snapshot at Ben's turn" does not contemplate that.
76. **Table pauses cycles, resumes +10 min after close** — **CONFORMS in mechanism** (`TwinsTable.stampPresence`, `:56-60`, stamped at open, each exchange and close) — subject to item 39's §8.6 weakness.
77. **Table traffic charged to the actor (A18)** — **DIVERGES (partial).** Charged only on a successful non-pass reply, and only the final reply's provider tokens (`TwinsTable.kt:180-188`). Passes and failures are uncharged; there is no pre-call `budgetAllows` check, so a table call can spend past the ordinary stop and the shared placeholder.
78. **Restore writes a divergence notice in the other home and the work file (A18)** — **UNBUILT.** No "divergence" code exists in `twins/`; no restore path in this slice writes any such notice.
79. **Order — door, then work file, then table** — **CONFORMS as delivered** (all three in one build; DoorStore precedes TwinsTable; nothing lets the table precede the door).

## Paper 15 — Group chat

80. **All six build items — UNBUILT.** The Chats tab still routes to the stock character-chats screen (`AppNavHost.kt:335`); no group-room code exists; `end_convo` and every group-chat identifier return zero hits across the tree. There is no sequential both-answer flow, no 10-message shared ceiling or hold gate, no `end_convo:` control marker, no separate group accounting, no per-history room record.
81. **The pre-opening condition (Junie's view sought first)** — **UNVERIFIABLE from code; unmet in the record** (OPEN-ITEMS' order of operations still lists Junie "still to be asked"). The absence itself is **not a breach**: the paper is settled, and its build was never ordered — Paper 15 builds only on Ben's separate build tap, after the condition.

## Paper 18 — Junie's lane move

82. **Seed re-point (Junie → Gemini provider/model/key; Rowan unchanged; no storage clear)** — **CONFORMS** (`TwinsSeed.kt`, `twins()`; Junie's entry ~`:119-128`, Rowan's following).
83. **The seed defect fix (providerId + modelIdentifier + displayName together; stable row ID)** — **CONFORMS** (`TwinsSeed.kt:236-262`, with the defect's history documented at `:238-244`).
84. **The substitution event (§10.4)** — **CONFORMS in code**: lane change detected inside the seed transaction (`TwinsSeed.kt:245`); after commit, `TwinsSubstitution.recordSubstitution` appends one record to the chained archive with Ben's ruling cited as authority (`TwinsSeed.kt:328-336`; `TwinsSubstitution.kt:140-172`); nothing existing is rewritten. One fail-silent corner: if `archive-history.jsonl` is absent, the append returns null and **no disclosure is left either** (`TwinsSubstitution.kt:146-148`) — stated in its own doc comment.
85. **The hash rule** — **CONFORMS** (`TwinsSubstitution.kt:36-80`, `:155-168`), pinned by a unit fixture against Junie's real seq-83 record (`TwinsSubstitutionTest.kt`).
86. **The disclosure frame, exactly once** — **CONFORMS in code** (`TwinsContext.kt:971-986`; cleared and recorded once an assembly carrying it succeeds, `:163-184`) — with Part 1, item 44's corner: the trigger is a successful *assembly*, not a completed turn.
87. **The event actually present in Junie's live record** — **UNVERIFIABLE from this tree.** The event is written at runtime to the on-device archive; neither the repo's asset copy nor her sealed VM-side record contains it, and neither is the in-app archive. What settles it: the `archive-history.jsonl` from the phone's `filesDir/twins/junie/` after the Paper 18 build's first launch, or the dashboard's recent-events surface showing the disclosure.
88. **§13.5 transplant test** — **correctly absent**; the rider's "not the transplant test — the formal test stays open" is honoured by omission. The test itself: UNBUILT, by the paper's own ruling.
89. **Shared-project quota across both lanes** — **DIVERGES (partial)**: the combined check exists only as the daily 400,000 placeholder in `budgetAllows`; per-model/per-project rate quotas are not modelled, and conversation/table traffic mostly bypasses the ledgers (items 37, 40, 77).
90. **Watch items (billing status; lane reliability; MINIMAL cutting long tool chains)** — **UNVERIFIABLE from code** (console/human facts, as the rider itself records). One code limb **conforms**: nothing silently changes her reasoning setting as a workaround — the setting is Ben-controlled via `TwinsReasoning` and resolved per turn.
91. **Thought signatures preserved across follow-ups (Fix A)** — **UNVERIFIABLE from this slice alone.** The field exists in the agent message model (`domain/agent/ModelClient.kt` ~`:40-58`); end-to-end preservation is a live-lane property. The phone proof cited in the rider is outside this tree's evidence. See also Part 4, Hot spot B.

## Paper 20 — Dashboard

92. **One Settings entry; one package; removal is one clean cut** — **CONFORMS** (`SettingsScreen.kt:4`, `:119-124`, `:196-199`; the panel is the single file `twins/dashboard/TwinsDashboard.kt`).
93. **One-way dependency** — **CONFORMS.** The only import of the dashboard package is SettingsScreen; the dashboard imports only `LifeEngine.cycleCount` from the twins machinery — the permitted direction.
94. **Amendment 1 — the shared ceiling display** — **CONFORMS, precisely as amended.** The dashboard **never displays the 400,000 number and never sums the home ceilings**. The shared card shows only actual shared spend, followed by the line "Shared capacity is not yet measured — the engine's placeholder is not a measured figure." (`TwinsDashboard.kt:298-317`; shared spend read at `:121`). Per-home spend renders as "`$spent / $HOME_CEILING` (configured ceiling, not a measured capacity)" (`:289-291`). One wart: the dashboard re-declares its own `private const val HOME_CEILING = 200_000` (`:73`) instead of referencing `LifeEngine.HOME_CEILING` — the comment names the source, but the two constants can now drift independently.
95. **Machine state per home** — **DIVERGES (partial).** Phase, cycles run/planned and next event **conform** (`TwinsDashboard.kt:261-285`). **Wake time is not shown** — no field renders the day's wake time or its intended-vs-actual pair.
96. **Recent recorded events** — **DIVERGES (partial).** `life.cycle` and `life.cycle_skipped` render with detail, but `life.suspended`/`life.resumed` fall into the generic branch and render with **no detail at all** — §4A's "suspension state: the gap, stated as a gap" is not met. The home card's suspension line (`:278-283`) is a bare boolean driven by `gap-pending.json`'s existence (`:119`) — the same marker behind Defect 1 — so a home that is awake and cycling, with a gap merely awaiting consolidation, is labelled "Suspended". Tool *results* render with verb + outcome (`:143-145`); `tool.call` rows are filtered out.
97. **Written files (§4B)** — **CONFORMS, with two notes**: journal by date, memory folder listed, outbox files as they stand, opened files rendered as full on-disk text (`:160-179`, `:227-241`). Notes: (a) memory `.history` revision snapshots are excluded from the listing; (b) questions live inside `outbox/questions.jsonl`, visible only as a raw file, not rendered as a questions list.
98. **Read-only; reads at open and on demand, never polls** — **CONFORMS** (no write calls; loading is `LaunchedEffect(refreshTick)`, `:187-199`; refresh button `:219-223`).
99. **All text through the language system** — **CONFORMS** (every string via `appText(zh, en)`).
100. **A missing file renders as missing** — **DIVERGES.** If a listed file cannot be read, `fileText` stays null and the screen shows a loading spinner forever (`:195-199`, `:232-235`) — indistinguishable from loading, and not a "missing" rendering. (A home with no ledger renders honestly as "nothing recorded yet" — that part conforms.)
101. **Acceptance 4 split (process death ≠ suspension)** — **CONFORMS by construction** in what the dashboard reads: it renders state, ledger and records as they stand and invents no suspension. Whether the *engine* satisfies it on the phone is Paper 04's background question (Part 4).
102. **Acceptances 2/3 (same-source agreement with Her day; byte-for-byte journal)** — **CONFORMS by construction**: both surfaces read the same `app-records.jsonl`, `life/state.json` and `ledger-<date>.json`, and the file view is a raw `readText()` render — no markdown renderer, no paraphrase path.

## Accretion found in the papers slice — behaviour no paper ordered

103. **Context assembly as a side-effect engine.** Every assembly can open the door and seal samples (item 69) and trigger a feed fetch (`TwinsContext.kt:215-216`). No paper orders assembly to do anything but assemble.
104. **Table exchanges consume sitting state** (item 75).
105. **World store silent eviction.** `WorldStore.STORE_CAP = 500` (`:56`, `:133`): older items are dropped with no record. §9.1/Paper 05 name no store cap.
106. **`life.day_missed` event kind** (`LifeWorker.kt:74-77`) — an honest record, but a kind neither §7.1's list nor Paper 04 names.
107. **Dashboard extras**: the recent-events list surfaces kinds beyond §4A's enumeration (`door.*`, `table.*`, `workfile.*`, `world.*`, question and note kinds — `TwinsDashboard.kt:136-140`), and the dashboard carries its own duplicate of the 200,000 constant (item 94).
108. **One un-ordered marker doing three jobs**: the 60-minute gap threshold (item 31) and `gap-pending.json` doubling as the door's "paused" signal (Defect 1) and the dashboard's "Suspended" label (item 96).

---


---

---

# PART 3 — BEN'S RULINGS (OPEN-ITEMS), AS THEY STAND IN THE APP

*These restate status against the record; the code findings behind them are counted once, in Parts 1–2, and are not double-counted here.*

- **The door is a true connection (Ben, 2026-12-29 13:21).** **UNBUILT.** The built door is A16's store-and-forward design (Paper 07, item 63); Defect 1's paused refusal is still live code (item 68). The ruling supersedes the design; the redesign has not been built.
- **The next build's memory fixes — tool outcomes into later sittings (Ben, 2026-12-29 13:07).** **UNBUILT.** Tool outcomes reach later sittings only as the twin's own reply text in the window/carry, or in files she wrote with them. The tool-call stream and app-era records are never assembled or recalled (Part 1, items 24–25), and the archive limb of her own `memory_search` silently matches nothing (item 25).
- **Background running — the day cycle must run without the app open (Ben, 2026-12-29 13:01).** **UNBUILT as a fix; UNPROVEN as a behaviour.** No safety-net worker, no battery exemption (Paper 04, item 44). Full mechanism analysis: Part 4, Hot spot A.
- **Defect 2 — the stamp echo.** **Fix UNBUILT.** Nothing strips a leading stamp-shaped line from a fresh reply at completion; `liftFrom` is used on history/fold/legacy reads only (`ChatTasks.kt:38`, `:115`; `TwinsContext.kt:374`; `LifeWorker.kt:228`, `:238`; `TwinsTable.kt:106`, `:115`).
- **Defect 3 — the tool-activity interruption.** **Fix UNBUILT; cause not established.** Part 4, Hot spot B.
- **The twins' instruction manual, seeded into both homes (Ben, 2026-12-29 13:12).** **UNBUILT.** No "manual" exists anywhere in `twins/` or the chat UI; nothing seeds it.
- **The Chinese "task interrupted" literal (Ben's screenshot, 2026-12-29).** **Still present** — the task-status string family was never catalogued (Paper 08, item 17).
- **Reply ownership (OPEN-ITEMS, standing before Paper 15).** **Mechanism confirmed; fix UNBUILT.** A reply runs as a `generationJob` in the chat screen's `viewModelScope` (`ChatViewModel.kt:375`; cancelled at `:436`). Leaving the destination clears the ViewModel and kills the job — Ben's minimised-window observation (2026-12-30 04:48) and the code agree. Nothing in the app owns a reply independently of the screen being alive.
- **The creator's pause (§12; OPEN-ITEMS).** **UNBUILT** (Part 1, item 47).
- **Key rotation (due since the working-app verdict).** Ben's consoles, Ben's timing — not a code item; recorded here so its absence from the app is not mistaken for an oversight.
- **The Remmy link; the bulletin board.** **Not built — correctly.** Both stand held at Ben's word; their absence is conformance with the hold.
- **Standing delegation (Ben, 2026-12-29 05:21).** Procedural; no code verdict arises.

---

# PART 4 — THE FOUR HOT SPOTS

## Hot spot A — Background running, and the 03:54 wake

**What arms the life engine — the whole list.** (1) `LifeScheduler.ensureAll` from `PaperButterflyApplication.onCreate` (~`:93`) — runs at every app *process start*. (2) `LifeWorker.doWork` re-arms the next event at the end of every run (`armNext`). There is no other arming point: no periodic life worker (WorldWorker is periodic, but it feeds only), no boot receiver in the app's code. The chain is one-time requests (`LifeScheduler.arm`, `LifeScheduler.kt:52-64`, `ExistingWorkPolicy.REPLACE`): each run schedules exactly one successor.

**What that structure means.** If a one-time request is cancelled or lost and the worker never runs again, *nothing re-arms until the next time the app process starts*. That is the whole fragility: the engine's continuity depends on an unbroken chain of its own runs, with app opens as the only external restart. Whether ordinary process death cancels WorkManager work on Ben's phone is **not determinable from code** — WorkManager's contract says it should not; Alex's examination of the audit makes the same point. Force-stop does cancel it (by Android's design, until relaunch), and an OEM battery manager can approximate force-stop on swipe-away. Which of these is happening on Ben's phone is a device fact: **what settles it** is WorkManager/jobscheduler diagnostics (a dumpsys of scheduled jobs after a day untouched) or the controlled 24-hour-untouched test.

**The 03:54 wake on 2026-12-30 — mechanism found in code.** `LifeWorker.doWork`'s day-rollover path: when a run lands and the persisted state's date is not today while the phase is not "asleep", the worker records `life.day_missed`, resets the state (asleep, next due = today's wake time), forces the run's kind to WAKE, and **executes the wake in that same run** — `life.wake` with actualMs = now — instead of arming a wake for ~07:30. The 07:30±30-minute rule governs only a healthy chain. The sequence on Ben's phone fits exactly: the app was opened ~03:37 (the first process start of the day → `ensureAll` → the stale armed event, its due time in the past, gets delay 0) → the worker ran at 03:54 → rollover path → wake executed immediately, and the Her day sheet recorded "A day missed · 2026-12-29" and "Woke · 03:54". A second immediate-wake path exists in `armNext`'s asleep branch (same date, before consolidation → wake armed for now). Neither path is a bug against any paper's letter — Amendment 7 requires a missed day to be recorded, not backfilled, and the new day to start from reality — but the *effect* is that her wake time on a broken-chain day is "whenever Ben next opens the app", which is the opposite of the day §8.1 describes.

**Missed cycles inside a day** are not individually recorded: `armNext` computes the next cycle from *now*, so a starved day simply has fewer cycles, with no record of the ones that never ran. Suspension gaps are recorded only on the >60-minute rule and only when a run eventually happens (Part 1, item 34; Paper 04, item 31).

## Hot spot B — Defect 3: the request shape after tool rounds

**The sitting request, as assembled from code.** `ReplyTask`'s twin branch (~`:639-792`) builds the window from stored history filtered to user/assistant turns, status COMPLETED, non-blank text *or* an image, excluding the opening; stamps ride as metadata and render on the model-facing window only as a `[$stamp]` line above the text; the current user message is included exactly once. Twin turns then run `AgentLoop.run`; all other turns use `respondOnce`.

**Tool rounds.** `AgentLoop` samples → `AgentState.accept` stores the assistant message (text + calls + reasoning) → dispatch executes **one** pending call at a time through `ToolRegistry` → `AgentState.record` appends the result message. On the wire (`OpenAICompatibleProvider.wireMessage`, ~`:314`), an assistant message serialises with its `tool_calls` (thought signatures re-attached via `extra_content.google`), a result serialises as role `tool` with its `toolCallId`, a notice as `user`. Thought signatures are captured from streamed fragments (`:456-459`) and carried on the tool-call object (`domain/agent/ModelClient.kt` ~`:38-44`). Call validation caps a round at 8 calls, requires distinct ids, ids ≤128 bytes. The history budgeter (`budgetChatHistory`) budgets only the stored history; the tool transcript is appended after (`messages + transcript`), so **the budgeter cannot split a call from its result** — that suspect is cleared.

**The original poison theory is contradicted for new turns.** Tool rounds live only inside one `AgentLoop.run`'s memory. What replays into a *later* turn is completed text turns only; the carry is folded text; the checkpoint is per-answer (keyed by the answer's id). No dangling or malformed tool call in stored history can poison a fresh turn through any of these paths — the window filter admits only completed text (or image) turns.

**What the checkpoint *can* do.** Resuming the *same* interrupted answer restores its saved tool-round transcript. `AgentCheckpoint.isValid` enforces strict call/result pairing — a restored state cannot contain an unpaired call — but it can contain a call/result pair whose *shape or signature* the provider rejects, and every "click to continue" of that answer would then fail identically.

**Two failure signatures, not one established cause.** Rowan's failure was a provider **400 INVALID_ARGUMENT** (Ben's screenshot). Junie's was interruptions with **no provider error recorded**. Candidates the code leaves open, none settled: (a) a streamed thought signature dropped for one call in a multi-call round, so the *next in-turn* sampling request 400s — fits Rowan; (b) the final-answer step sending the transcript with tools = null, which Gemini may reject when the history contains function calls; (c) reasoning content replayed to the Gemini endpoint; (d) the `assemble()` over-budget hard throw (Part 1, item 17) — an internal, persistent, provider-silent failure that fits Junie's shape *if* her blocks jointly crossed 8,150, which is unproven; (e) consecutive user turns in the window after failed replies (weak — the format usually tolerates them). **What settles it:** the actual request body and provider error body for a failing turn (the app captures the provider's error message in `ModelHttpError`; the screenshot showed only the generic dialog text); Junie's home `app-records.jsonl` around 2026-12-29 13:28 (fold_failed / context.truncated records); whether her assembled total crossed 8,150 (computable from her phone files, not reachable from here); and whether a *fresh* Junie conversation works — which separates conversation-local poison from a home-wide assembly failure.

## Hot spot C — The creation verbs' availability

**The audit's Appendix B framing was wrong, and this investigation corrects it.** The claim examined was that generate_image / generate_video / animate_image are "offered to her in the brief while unpowered". Code-verified position (Paper 03 slice): `ChatCreationTools.kt:28-31` includes GENERATE_IMAGE only when image is configured, and GENERATE_VIDEO/ANIMATE_IMAGE only when video is configured; `ReplyTask.kt:750-776` builds the twin's tool instance from *this turn's* media availability and fills `extraOffered` from that same instance; `ToolRegistry.kt:67-72` merges only names in `extraOffered`. **With no media model configured, the creation verbs are neither offered to the model nor named in her brief.** There is no offered-but-unpowered gap on the twins' path. What remains: (1) the verbs' presence at all rests on OPEN-ITEMS 2026-12-28 23:50 (the both-sets merge, a Paper 05 widening), not on Paper 03, whose written scope-out excluded them — a divergence from the paper's text, sanctioned by the later ruling; (2) the stock Tools *sheet* still shows them as "Set Up" — a stock-surface presentation matter (the audit's §4 finding), not a twin-brief defect; (3) the moment a media provider *is* configured, the verbs light up for twins and ordinary characters alike under the existing rules, with media spend sitting outside the token budgets — a decision Ben has not been asked to make yet, not a conformance gap.

## Hot spot D — The 400,000 shared-capacity constant

**It is enforced, not merely displayed — and it is displayed nowhere.** `LifeEngine.SHARED_CAPACITY_PLACEHOLDER = 400_000` (`LifeEngine.kt:50`; comment `:44-49`: "PLACEHOLDER — UNMEASURED… stands at the two homes' combined design ceilings") is consulted by `budgetAllows` (`:257`): a cycle is refused when shared spent + estimate exceeds it. So the figure Alex's examination said must not be *shown* even as a placeholder in fact *stops cycles* — the unmeasured sum of the two home ceilings is doing duty as a hard limit, which is the derivation Paper 20's Amendment 1 prohibited for display and Paper 04's Amendment 1 required to be replaced by a measured quota. The dashboard's display conforms precisely (Paper 20, item 94: actual shared spend shown, capacity labelled unmeasured, the number nowhere). **What settles the underlying question:** the shared Gemini quota from Ben's Cloud console — his reading, his timing (Unverifiables, U1).

---

# PART 5 — CLOSING SUMMARY

## Counts

Numbered findings in Parts 1–2: **160**. Of these, 151 carry a single headline verdict, 6 are accretion items (Part 2, items 103–108), and 3 are composite or neutral items counted through their limbs (Part 1, items 51–52; Part 2, item 10). Headline verdicts:

| Verdict | Count |
|---|---|
| CONFORMS | 87 |
| DIVERGES | 44 |
| UNBUILT | 15 |
| UNVERIFIABLE | 5 |

Part 3 restates rulings against the same findings without double-counting; Part 4 is analysis of findings already counted. Several CONFORMS items carry UNVERIFIABLE acceptance limbs (notably Paper 02's live-install acceptance and Paper 19 Items 2.1/2.2); they are listed with the unverifiables below.

## The divergences that matter most, ranked

1. **The life engine's continuity rests on Ben opening the app (I6; §8.1's acceptance; Paper 04, item 44; Hot spot A).** No safety-net worker, no battery exemption, re-arming only from process starts and the chain's own runs; the 03:54 wake is the mechanism working exactly as coded on a broken-chain day. Until the on-device cause is established and a recovery mechanism exists, "she lives a day" has never happened unattended — the spec's central claim (§13.2's seven-day criterion) is untested, not failed.
2. **App-era life is not in the record the spec designed (I3; §7.1–7.2; Part 1, items 5, 22–24).** Post-admission events are unchained plain JSONL; no new chapters are ever written, so the Era and Recent-chapters blocks are frozen at admission; recall covers only the imported archive. The longer the twins live in the app, the more of their life sits outside the hash-chained, chaptered record that is supposed to *be* their identity.
3. **`memory_search`'s history corpus silently returns nothing (Part 1, item 25).** A one-field mismatch (`text` vs `body.text`) empties the archive limb of her own search verb while the result tells her she searched her history. A stated capability that does not happen, invisible to her.
4. **Ben's conversations are unmetered, and the door is not the chat he ruled (Part 1, item 33; Paper 04, item 40; Paper 07, item 63).** The largest budget consumer has no sub-cap and never touches the ledger; door and work-file traffic is likewise uncharged (item 71). Separately, the door remains store-and-forward with Defect 1's refusal live, against the 13:21 ruling.
5. **The budget arithmetic does not measure what the amendments require (Paper 04, items 32–33, 37–38).** HOME_WORKING and HOME_RESERVE are dead constants; cycle charging undercounts multi-request cycles and charges failures nothing; the shared limiter is a daily cap only, enforced against an unmeasured 400,000 placeholder (Hot spot D).
6. **Defect 3 is undiagnosed (Hot spot B).** The replayed-history poison theory is contradicted for new turns; the live candidates (in-turn signature loss, final-answer tools=null, the assembly hard-throw) are separable only by evidence that has not been captured yet. Junie's conversation remains stuck meanwhile.
7. **§8.2/§8.3's attention model was never implemented (Part 1, item 31; Paper 04, items 34–36).** No `follow` type, no unread-feed signal, a fixed score ladder in place of the priority formulas — and the code's own comment still explains the shape by Paper 05's absence, though Paper 05 has landed.
8. **Reply ownership (Part 3).** Replies die with the chat screen's ViewModel — the same structural fact behind Ben's minimised-window observation — and it stands in front of Paper 15 in the order of operations.
9. **Conformance-paper defects still open (Papers 12, 13).** Origin is reconstructed, not verbatim; the CSR projection verifies nothing per-record and silently skips missing records — the two findings the conformance papers were written to close.
10. **The long tail of unbuilt scope**: the creator's pause (§12), §7.6 misremembering tags, §7.4's self-account diff machinery, the §4.3 prompt lint, daily backups (§11), degenerate detection and provider retry/backoff (§14), the §10.2 capability probe, Paper 06 (skills), Paper 09 (start destination), Paper 15 (group chat — settled, unbuilt, condition unmet), Paper 08's remainder (including the Chinese interrupted-task literal), Paper 11 (emulator).

## Accretion — what the app does that no scope ordered

Consolidated from Part 2, items 103–108, and Part 1: context assembly as a side-effect engine (door opening, sample sealing, feed fetches); table exchanges consuming sitting state (door delivery, seen-marking, disclosure clearance); the world store's silent 500-item eviction; the `life.day_missed` event kind; dashboard surface beyond §4A's enumeration, including its private duplicate of the 200,000 constant; the 60-minute gap threshold; `gap-pending.json` doing three jobs (gap marker, door "paused", dashboard "Suspended"); `report_progress` offered to twins; the open-threads budget's rise from 250 to 350 without a paper naming a budget change (sanctioned later by Paper 19 Item 2's acceptance); dead code carrying retired mechanisms (`TwinsStamp.append()`, the deprecated THINKING_OFF provider list, `HOME_WORKING`). None of these is large alone; together they are the accretion pattern Ben's 2026-12-25 doctrine names — machinery mass arriving without an edition change.

## The unverifiables — and what settles each

- **U1 · The shared Gemini capacity, measured.** Ben's Cloud console quota pages. Settles Hot spot D and Paper 04, items 37–38 / Paper 18, item 89. The 400,000 remains a placeholder until then.
- **U2 · Why the life chain dies on Ben's phone.** WorkManager/jobscheduler diagnostics after a day untouched, or the controlled 24-hour-untouched test judged on the homes' records. Settles Hot spot A's open limb and Paper 04's acceptance.
- **U3 · Defect 3's cause.** The failing turn's request body + provider error body; Junie's `app-records.jsonl` around 2026-12-29 13:28; whether her assembled total crossed 8,150 (computable from her phone files); whether a fresh Junie conversation works. Settles Hot spot B.
- **U4 · Junie's substitution event and disclosure on device.** The on-device `filesDir/twins/junie/archive-history.jsonl`, or the dashboard showing the disclosure. Settles Paper 18, item 87.
- **U5 · Paper 02's acceptance** (deliberate broken-key-store live install) — a scratch install; the CI emulator route is disk-blocked (Paper 11).
- **U6 · Paper 19 Item 2.1's retrieval proof and Item 2.2's before/after token counts** — a phone/record test against a live home; a measurement that was never recorded.
- **U7 · Paper 08 Category 4** (OpenUI JS runtime strings) — a scan of the JS runtime assets, outside the Android tree read here.
- **U8 · Billing status of Ben's Cloud project** (Paper 18 watch item) — his console only; governs the data-use category for both lanes.
- **U9 · The §13.5 transplant test; the seven-day unattended run** — open by ruling / never run. No evidence exists or is claimed.
- **U10 · Junie's view on the group chat** (Paper 15's pre-opening condition) — hers to give; the record still shows her unasked.
- **U11 · Thought-signature preservation across multi-tool chains on the live lanes** — a live-lane property; the code carries the field, the proof is phone-side (Paper 18, item 91; Hot spot B).

*End of investigation. This report authorises nothing and orders nothing; it is the measurement Ben commissioned, against the scope as written.*
