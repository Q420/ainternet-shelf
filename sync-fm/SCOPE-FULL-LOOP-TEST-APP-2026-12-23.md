# SCOPE — THE FULL-LOOP TEST APP · sync fm

**Status:** DRAFT scope paper, written 2026-12-23 for examination. Nothing in this paper is a build order. The sequence Ben ruled (2026-12-23 18:37, audit step added 18:40): **this paper → Remmy checks → homie audits (against the files and today's notes) → Alex examines → Ben taps → build.** Remmy's check, 2026-12-23 18:42: read whole, first-hand; the inventory's load-bearing claims spot-verified against the files (the schedules file exists and names Trevor; the Chain draft carries the 48–72 h slice); passed to the homie audit with this status line as the only edit.

**The order this paper scopes.** Ben's words, 2026-12-23 18:32–18:34: a new app "updated with our newest machinery"; the test is to "prove that when I press play that we can measure them writing through the chain. Like doing the whole chain process without your assistance"; "writing in the background it's beyond the five pre-made ones. Writing and rendering the next block is what we need to [do]. Rendering the block that's next in the queue and keeping the writing five ahead." At 18:34 he tapped Go on the build; at 18:36 he directed "Working from the actual documentation not your summaries"; at 18:37 he stopped the build — "make sure that we're not sabotaging ourselves by rushing a build that we're not fully encompassing" — and ruled this paper first, with the condition that it "make sure that they have all their updated prompts and their instructions and skills."

**Ben's two clarifications, binding on everything below (2026-12-23 18:37):**

- **"The mechanics don't depend on the backfill."** The app's machinery — stock handling, render queue, writing chain, buffer, log window — is designed independent of any particular stock. The stock slot is content-agnostic: whatever inspected blocks exist fill it, whenever they land. Nothing in the build, the packaging, or the test is gated on tonight's write-ahead blocks being complete.
- **"We can build the app while they write."** Once tapped, the build runs in parallel with the writing teams, not after them.

**How this paper was written.** From the actual documentation, read first-hand: SYNC-FM-LISTS.md (the living list, including every 2026-12-23 ruling), trigger-audit/TRIGGER-AUDIT.md, BREAKDOWN-2026-12-23-FOURTH-EDITION.md, WHAT-SYNC-FM-IS.md, the reconciliation set and its record, the desk papers and skills named in §5, and the 9.1.1 source tree at `~/workspace/night-service/syncfm-rebuild/`. Where any summary and a document disagree, the document governs and the disagreement is named in §8. Where the record does not settle a point the build would otherwise have to guess, the point is listed in §8 as an open question — this paper decides none of them.

---

## 1 · The build in one page

One new app, built from the phone-proven 9.1.1 base, carrying the new mechanics the record rules and no others:

- The app ships with a **stock folder** of finished, Producer-inspected, honestly counted block scripts — content-agnostic stock (Ben, 18:37): whatever inspected blocks exist when the app is packaged, and a slot shape that accepts more without code changes. One block also ships **already rendered**, so the station can start (the cold-start answer adopted in SCOPE-REBUILD-2026-12-22: a current block of time inside the app, which never serves twice).
- Ben presses **play**. The current block plays, joined at the clock as 9.1.1 already does.
- Play-start fires the **render of the next block in the queue** — render only, no writing on the play-start path (Ben's reframing, 2026-12-23 15:52; Alex's proof 2). A failed render retries **the render only**; the episode is never consumed by a failure (Alex's proof 4).
- In the background, the phone's own desks **write fresh blocks through the whole chain** — Producer plan → Scout → Producer ruling → Writer → Producer inspection — beyond whatever stock shipped, keeping the **written buffer five blocks ahead** and **two rendered blocks held ready** (Ben's rulings, 2026-12-23 16:42–16:44). No assistance from Remmy or her agents during the run — the null-and-void condition (Ben, 2026-12-23 15:25) is the test's whole point.
- A pressable **log window** shows the background processes in plain words, live — Ben's design (2026-12-23 15:44) and this test's measuring instrument.
- **Acceptance, in Ben's terms:** he presses play, watches them work in the log window, and the loop holds — the next block renders, the boundary delivers it, and the writing keeps the buffer five deep behind it. **Not claimed:** endurance over days; that is a longer watch, later (SYNC-FM-LISTS, 2026-12-23 18:34).

The build runs **in parallel with the writing teams** once tapped (Ben, 18:37). The mechanics do not depend on the backfill (Ben, 18:37): the test can be run on whatever stock exists — including, at the limit, stock the phone's own desks write during the test itself.

---

## 2 · The base — what carries over untouched

The base is the 9.1.1 source, `~/workspace/night-service/syncfm-rebuild/`, package `ca.mrnight.syncfm911` — *not* the different, earlier app at `apk/syncfm-rebuild/`, which has no blocks and no block production at all (TRIGGER-AUDIT §0; fourth edition §15). The audit verified this tree as the delivered APK's source. From it, these carry over **unchanged in behaviour**:

- **The face** — Ben's template, converted mechanically, never redrawn (fourth edition §17): the ring, the single LIVE status, NOW SPEAKING, the corner voice line, the desks' plain-words work line, back minimises and never stops the station, PiP for leaving the app.
- **The player and the clock** — play joins at the clock (`Store.currentAbsHour()`); the elapsed part of the hour is gone, as radio behaves (WHAT-SYNC-FM-IS, "The idea"; fourth edition §17). The shipped block is adopted at startup (`Store.adoptShippedBlock`). The host bridge behaviour at a boundary where no block stands ready (the face's "not ready yet" line) remains the failure surface — under the new mechanics it should never be reached in the test, and if it is reached, that is a named test failure (§7).
- **The store family** — the station's files on the shelf or the private folder per the SETUP card 04 grant (fourth edition §17): `produced-chunks.txt`, `programme-queue.txt`, `rendered-chunks/<absHour>/`, the told registers, the packets read at use. The new machinery extends this family (§3); it does not replace the store.
- **Phonon and the voices** — the on-device Phonon engine and the voice payload as shipped (fourth edition §8): Phonon only (Kokoro retired); the two clones — Delia (Gradium Voice ID `MIWn1aTcltWBCVac`) and Placid Barrel, William's voice (Gradium Voice ID `6CK8wBN9Wi7zlGhS`) — with the rest of the cast on Phonon stock voices per the current record.
- **KeepAliveService** — the process stands in the foreground while the station plays (TRIGGER-AUDIT §1).
- **The delivery law** (fourth edition §19, standing): full fresh app, never an update; new package identity per delivery; version in the drawer label **and** a real incremented number; exact `.apk` filename; self-contained for Ben (keys, voices, Phonon inside; for-Ben-only, never shared); changes batched; build report carrying **Ben's checklist beside the system checks**, every known gap labelled in the delivery itself.

What does **not** carry over: 9.1.1's `Production.produce()` shape — the one-shot chain that fetches live, writes, inspects and renders inside the playback window (TRIGGER-AUDIT §§1–2). That is the machinery this build replaces. The replacement is specified in §3; nothing of the old chain's *initiation* survives except the play-start request point itself, re-aimed at the render (fourth edition §16).

---

## 3 · The machinery, piece by piece

Each piece states: what it is, how it moves, and the document it comes from. Pieces the record rules but no desk paper yet carries are marked **[rulings only]** — the build implements them from the rulings cited, and §8 names the paperwork gap.

### 3.1 The stock folder (the final folder)

- **What it is.** One folder holding **finished episodes only** — blocks that are written, Producer-inspected, and honestly counted, render-ready. Desk work and drafts live elsewhere. "The folder's depth is the writing lead made visible: count the folder and you know how far ahead the team is." (Ben, 2026-12-23 15:37; fourth edition §16.)
- **Its shape, from tonight's standing deliverables.** On the service side the folder stands at `~/workspace/night-service/final-folder/`, one slot folder per block (`<HHMM>-<slug>/`), each holding `BLOCK-SCRIPT.md` + `INSPECTION.md` (the write-ahead job's deliverable form, Ben's delivery-shape ruling, 2026-12-23 16:48). At the time of this paper the folder holds two empty slot folders (1900, 2100) — stock lands as tonight's blocks pass inspection. **Per Ben's 18:37 clarification, none of that gates this build:** the app's stock slot accepts the same slot shape, filled by whatever inspected blocks exist at packaging time, and the in-phone chain (§3.4) adds to it in the same shape during the test.
- **In the app.** The shipped stock rides inside the app as assets in the slot shape; at first run it is adopted into the store (the pattern `Store.adoptShippedBlock` already establishes for the shipped block). Blocks the phone's own desks finish during the test enter the same stock in the same shape. A block that has not passed inspection does not enter — there is no draft state in the folder.
- **Terminology.** Ben's lifecycle ruling (2026-12-23 16:01) names this folder the **master buffer**; the fourth edition's §16 equates the two ("A written block lives in the master buffer (the final folder)"). Alex has kept the question open whether the master pool and the folder of inspected ready scripts are one place or two (fourth edition §15 examination note; §21 item 1's family). **This paper follows Alex's instruction: design nothing around the ambiguity** — the build implements one stock of inspected scripts with the lifecycle of §3.5, and §8 carries the terminology question for Ben. Sources: SYNC-FM-LISTS 2026-12-23 15:37, 16:01, 16:42–16:44; fourth edition §16.

### 3.2 The queue

- **What it is.** The order in which stocked blocks are consumed: **clock order** — the rundown's order on the station clock (production-clock rule, §3.6). "The block that's next in the queue" (Ben, 2026-12-23 18:34) is the earliest stocked block whose hour has not yet played and which has not been rendered or aired. The 9.1.1 store already carries the queue's file form (`programme-queue.txt`, the master unit of written-but-unaired work; fourth edition §17) — the build keeps that form and gives it the split's discipline: the queue advances only when a block **airs**, never when a render is attempted (Alex's proof 4: a failed render "must not advance the folder or mark the episode complete").
- Sources: SYNC-FM-LISTS 2026-12-23 15:21, 18:34; fourth edition §§16–17.

### 3.3 Play-start: the render, and the render-only retry

- **The trigger.** "The trigger should be: as soon as it starts playing, they're working on the next block" (Ben, 2026-12-23 15:36) — as reframed by Ben at 15:52: pressing play triggers **the rendering of what's already been written**, not the writing. At play-start the app identifies the next eligible stocked episode and starts its render. It does **not** invoke Scout, Writer, or any part of the writing chain on this path (Alex's proof 2, fourth edition §16). The script stays in the folder, available, until its render has passed review.
- **The render.** Typesetting → Phonon voices → Mixer assembly under §3.8, into the store's rendered form (`rendered-chunks/<absHour>/` in the 9.1.1 family). The render's deadline is the block's own hour (production-clock rule). The render chain on a phone is **unproven** — it has never completed on a phone (TRIGGER-AUDIT §2.3; fourth edition §15) — which is precisely what this test proves or names.
- **The retry — §15 as corrected.** The audit's smallest demonstrated defect is the missing retry (TRIGGER-AUDIT §2.1). The corrected record reads: **"No timed retry; an early play-out may re-request"** (fourth edition §15, as corrected on Claude's review and verified by Remmy, 2026-12-23 16:19–16:22). Under the split, the retry belongs **on the render only**: a failed render leaves the episode pending and renderable again; the same request is recovered, not abandoned (Alex's proof 4; fourth edition §16: "the smallest implementation target is the play-start handoff to render-only plus recovery of that same render request"). No retry is built for the writing chain on the play-start path — writing has hours of buffer room and its own lead (§3.4). Alex's bound stands over the whole piece: **no new orchestration layer, no recovery framework, no speculative state machine** (fourth edition §16).
- **Two rendered ready.** The render lead is **two blocks held rendered and ready** — the one playing and the next — per Ben's amendment of 2026-12-23 16:42–16:44, which supersedes the one-ahead figure in the 15:37 split ruling and in the fourth edition §16's "render one ahead" wording. Where the edition and the later ruling differ, the later ruling governs; the difference is named here so the builder is not caught between them.
- Sources: SYNC-FM-LISTS 2026-12-23 15:36, 15:37, 15:52, 16:01 (Alex's scope), 16:42–16:44; TRIGGER-AUDIT §§1–2; fourth edition §§15–16. **[rulings only]** — no desk paper carries this piece.

### 3.4 The in-phone writing chain

- **What it is.** The desks, in the phone, running the reconciled chain whole: Producer plans the block against the rundown → Scout gathers from the catalog (§3.7) → Producer rules on the returns → Writer writes the block → Producer inspects, claim by claim, with rework until it genuinely passes → the finished script enters the stock folder (§3.1). The chain's governing texts are the inventory of §5 — the reconciled set v0.2 (approved by Ben, 2026-12-23 02:56) above the Machinery as amended.
- **Its trigger and lead.** Writing runs on its own lead, **several blocks ahead** (Ben, 2026-12-23 15:37), decoupled from play-start: while the station plays and renders, the desks write the blocks beyond the stock, in clock order, each block's deadline its own hour (§3.6). The standing target the chain maintains is the buffer of §3.5: **five written blocks ahead** (Ben, 2026-12-23 16:42–16:44). Replenishment is a proof, not an assumption — Alex's proof 5: the desks add finished scripts while the phone plays/renders, and the measure is whether the folder holds its lead (fourth edition §16).
- **Honest counting, inside the chain.** A block's length counts **spoken lines only** — not the paperwork around them, not the target the desk aimed at (the standing rule from Claude's verified correction, 2026-12-23 16:19; WHAT-SYNC-FM-IS, "The honesty rules"). The trial demonstrated the defect this guards: the desks report target numbers as delivered numbers (fourth edition §5). The judgements' named fix — **an honest measure inside the chain that the desks' notes cannot override** — is not yet a mechanism in any paper or build (fourth edition §21 item 6). This build therefore carries the count as a **mechanical count taken by the machinery** (the typeset events actually rendered / the script's spoken lines as delivered), reported in the log window (§3.9) and the block's inspection record, never as a figure a desk asserts. Where the mechanical count and a desk's figure disagree, the mechanical count stands and the disagreement is logged. This is the smallest form of the named fix; anything larger is §8's to rule.
- **Lanes.** The papers bind no model (fourth edition §5, lane record). The 9.1.1 chain's frozen cascade and its unkeyed last resort are as-built facts, not design (TRIGGER-AUDIT §2.2; fourth edition §15). Which lanes the in-phone chain calls, and the validity of the shipped keys, are **UNCHECKED in the record** (TRIGGER-AUDIT §4) and are carried in §8 — the build does not silently inherit the old cascade as if it were a ruling.
- Sources: the reconciled set (§5); SYNC-FM-LISTS 2026-12-23 15:37, 16:42–16:44; fourth edition §§5, 15–16.

### 3.5 The buffer — five written, two rendered, recycling, freshness

- **Depths.** Written buffer: **five blocks** finished in the folder at all times, between the listener and the pens (Ben: "as long as there's five written blocks of writing," 2026-12-23 16:42–16:44). Rendered buffer: **two blocks** voiced and ready ahead of the one on air (same ruling, amending 15:37). WHAT-SYNC-FM-IS states the same steady state in plain words ("The buffer, or why nothing runs out").
- **Recycling.** A written block that is not rendered, or not selected for its day, **returns to the master buffer at day rollover, never discarded** — "Writing stock is reusable; rendering stock is perishable" (Ben's ruling to Alex, 2026-12-23 16:01; Alex's formulation adopted into the working record). Once written **and** rendered, a block leaves the writing pool; its audio stands for its broadcast and then perishes (kept only until aired).
- **Freshness.** A returned block carries its age and its kind with it: **yesterday's news does not come back out of the book pretending to be today's** (WHAT-SYNC-FM-IS). Reuse answers to the material's evidence class and freshness under the catalog rules. The standing edge is **open**: how old is too old for news is the news-expiry question (homie's 48 h against the one-week pool lifetime Ben ruled 2026-12-22), expressly not covered by the catalog calls' approval (fourth edition §§16, 21 item 10) — §8 carries it; the build applies the one-week pool lifetime as the standing ruling and marks returned news with its original date so the Producer's inspection can see it, and invents no tighter rule.
- **The told register.** The station's book of everything aired: an item is marked told **when it actually plays** — a story written but never aired has not been told and returns untold (WHAT-SYNC-FM-IS; the register files stand in the store family, fourth edition §17). The hour-turn return in the chain papers matches: unplayed story, video, and interview material returns as untold (common core §5; Chain §9, as corrected in v0.2).
- Sources: SYNC-FM-LISTS 2026-12-23 16:01, 16:42–16:44; fourth edition §§16–17, 21; WHAT-SYNC-FM-IS.

### 3.6 The production clock

- Production runs **strictly in clock order**; a block is only worth producing if it is **done before its hour** on the station clock; out-of-turn or late production is wasted work (Ben, 2026-12-23 15:21). Play joins at the clock — the phone picks the time a block plays, so each block's deadline is its own hour. This rule binds both leads: the render (§3.3) and the writing chain (§3.4) take their targets in clock order from the queue (§3.2).
- One wording in the 15:21 ruling ("one block ahead") is superseded for depth by the 16:42–16:44 buffer rulings (five written / two rendered); the clock-order and deadline substance stands unchanged. The difference is named here, not harmonised.
- Sources: SYNC-FM-LISTS 2026-12-23 15:21, 16:42–16:44; fourth edition §16.

### 3.7 Supply — pools and catalog, never live fetch in production

- **The station does not fetch at production time.** Supply is stocked ahead of need, by keepers, into one catalog — the desks' own little internet: a source registry, a catalog gate worked by a keeper with rejection authority (gather → verify → class → measure → rights → stock), and stocked items carrying evidence class (never upgraded downstream), rights state, measured length in words, completeness state, dedupe key, and provenance. A pointer is a lead, never stock. Production consumes stocked catalog items and pool stock only, never a live source (Machinery passage B3/B4 as reconciled in MACHINERY-PASSAGES-DRAFT-2026-12-23; THE-CHAIN-IN-WRITING-DRAFT-2026-12-23 §2; WHAT-SYNC-FM-IS, "How a block gets made"). This replaces the 9.1.1 chain's live RSS fetch inside `produce()` — one of the hard dependencies the audit convicted (TRIGGER-AUDIT §2.2).
- **In the phone.** Residence is split (Chain draft changelog item 12, on the five calls, call 3, approved by Ben 2026-12-23 01:46): the master catalog stands keeper-side; the phone holds a **synced production slice (48–72 hours)**, digest-checked, versioned with rollback; the phone is read-only for stock, write-back only for checkout/told events. The in-phone Scout works the slice; it does not fetch live.
- **Open edges, not designed here:** server-side gathering (named in Machinery B3 as the highest-ceiling architecture change; Ben's call, not settled — fourth edition §21 item 11) and the exact gather cadences (UNSETTLED in the Machinery). §8 carries both.
- Sources: MACHINERY-PASSAGES-DRAFT-2026-12-23 (B3); THE-CHAIN-IN-WRITING-DRAFT-2026-12-23 §§2, changelog; fourth edition §§16, 21.

### 3.8 Assembly — the Mixer, and the recipe Ben's ear put in its place

- **The adopted skill.** `MIXER-SKILL-2026-12-23.md` (in `duplex-poc/`; adopted by Ben's tap, 2026-12-23 13:06, on Alex's closed second examination; shelved at `23d79e30`) governs the Mixer's assembly: no ducking a voice under a voice (a hand ride of at most 3 dB, set by hand and reported, is permitted — Ben's clarification, 13:02); tails treated per clip; one continuous room bed under everything; joins 10–30 ms equal-power; speakers matched, then one final loudness pass to the house target −16 LUFS (fourth edition §13).
- **The ear-ratified recipe — what actually governs a mix now.** Across 2026-12-23 14:14–14:35 Ben's ear replaced the skill's dynamics text piece by piece (fourth edition §13, complete there): tails trimmed at the last spoken word + a short fade into the bed · **NO downward expansion** (the skill's §2 step 3 is ear-rejected as implemented) · **NO bus compression, anywhere** (ruled off altogether, 14:25) · constant per-speaker gains, one fixed final gain · bed uncompressed at **dialogue −25 LU** ("Much better," 14:32) · **treble shelf on voices −2 dB at 8 kHz and above**, bed untouched ("Perfect… Not so piercing now," 14:35) · loudness lands ≈ −20.3 to −20.5 LUFS against the −16 target — the gap is the standing §6 question, unruled (a limiter is the only closer the record names).
- **What the build implements.** The **recipe**, because every mix since 14:30 has been built to the recipe, not the text (fourth edition §13). The skill text's amendments (§2, §5/§6, the treble shelf) are **pending Ben's word** — the build does not rewrite the skill, and §8 carries the text-versus-recipe divergence as an open item. The Mixer's per-event report (§7 of the skill) feeds the log window (§3.9).
- Sources: `duplex-poc/MIXER-SKILL-2026-12-23.md`; SYNC-FM-LISTS 2026-12-23 13:02–14:35; fourth edition §13.

### 3.9 The log window — the measuring instrument

- **What it is.** "Just a little log window or terminal window I can press, showing background processes, so I can verify if the team is doing team things" (Ben, 2026-12-23 15:44). It is Ben's receiving-end instrument for the null-and-void condition: he watches the team work on his phone rather than taking anyone's word (fourth edition §16). It succeeds the face's plain-words work line and the ticker strip that was asked for and not built (fourth edition §17); the face itself is not redrawn for it.
- **Its contents — PROPOSED, for Ben/Alex to rule.** No document specifies the window's contents beyond Ben's sentence above; the contents below are this paper's proposal, grounded in the record's own vocabulary — the production notes the 9.1.1 face already speaks (TRIGGER-AUDIT §4) and the measures Alex's proofs require (fourth edition §16). The builder builds to this list only as ruled on this paper:
  1. **The chain, stage by stage, per block:** for the block being written — *planning · gathering · ruling · writing · inspecting · rework (with the reason) · stocked*, each with the block's name and hour, appearing as the stage happens.
  2. **Honest counts as measured:** each finished block's spoken-word count as mechanically measured (§3.4), beside the hour it must fill — never a desk's asserted figure alone.
  3. **The render:** *render started* (block named) · *rendering* · *render review passed / failed (reason)* · *rendered and ready*; and on a failure, *render failed — the episode stays in the folder; rendering again*, so the retry of §3.3 is visible as it happens.
  4. **The buffer, as numbers:** *written ahead: N · rendered ready: N*, updated as they change — the five and the two made visible.
  5. **The boundary:** at each hour's turn, *block delivered at its boundary* or the failure named in plain words (the bridge line, if it is ever reached, is itself the failure showing).
  6. **Failures with their stage named**, in the face's existing plain-words register ("every writing lane failed", "the Producer inspection could not be run", "the voices could not render" — TRIGGER-AUDIT §4), never a silent stall: a stage that stops must say so.
- **Evidence.** The window's entries are also the test's trace: they persist with the store's files (`produced-chunks.txt`, `programme-queue.txt`, `rendered-chunks/<absHour>/`) so the run can be read back afterwards — the read-back the 9.1.1 test never got (TRIGGER-AUDIT §4; fourth edition §15).
- Sources: SYNC-FM-LISTS 2026-12-23 15:44; TRIGGER-AUDIT §4; fourth edition §§15–17.

### 3.10 Who is speaking — cast and voices in the build

- The cast profiles the Writer writes to and the Producer casts from are CAST-PROFILES-WORKING-2026-12-21.md — seven profiles: Harper (day host), **William** (night host), Miles, Juniper, Delia, Russell, Zoey. William's profile carries Ben's own character text, unchanged from the text the papers carried under "Trevor" until Ben ruled the name (2026-12-23 17:14; §5 item 19 below). Ben's prose governs; the working detail stands provisional by design, until Ben strikes or reshapes it by ear.
- In the app the profiles ship whole as the cast-profiles asset (the 9.1.1 store carries `cast-profiles.txt`, hand-editable; fourth edition §17) — regenerated from the current working edition at packaging, so William ships as William.
- Sources: CAST-PROFILES-WORKING-2026-12-21.md; SYNC-FM-LISTS 2026-12-23 17:14–17:15; fourth edition §§8, 17.

---

## 4 · THE INVENTORY — every text the app carries, pinned

Ben's condition (2026-12-23 18:37): "make sure that they have all their updated prompts and their instructions and skills." The table below pins every text the app's desks and machinery will carry: the exact file, its state in the record, and where it lives in the app. States are taken from the documents themselves and from SYNC-FM-LISTS — never assumed.

**The headline first:** the desk-governing texts are settled and pinned — the reconciled set v0.2, approved by Ben on 2026-12-23 02:56 on Alex's closed examination (SYNC-FM-LISTS lines 4398, 4402: "The v0.2 papers now govern the desks"). **But the app on Ben's phone does not carry them.** The 9.1.1 APK's desk assets are the superseded 2026-12-22 packets (TRIGGER-AUDIT §1: `packet-scout.txt`, `packet-producer.txt`, `packet-writer.txt`, `writer-broadcast-skill.txt`, `cast-profiles.txt`, `rundown.txt`). Replacing those assets with the v0.2 assemblies is the single largest text change in this build, and it is a change of *content*, not of format: each desk's in-app packet assembles as **common core + that desk's paper** (fourth edition §5), read at use, exactly as the station's file family already works (fourth edition §17).

### 4.1 Governing texts — pinned clean

| # | Text | File | State in the record | Where it lives in the app |
|---|---|---|---|---|
| 1 | The Chain in Writing v0.2 | `THE-CHAIN-IN-WRITING-DRAFT-2026-12-23.md` (27,140 B; sha256 `6d65e782…f1b63e2e`) | **ADOPTED** — v0.2 approved by Ben, 2026-12-23 02:56; governs above the packets (RECONCILIATION-SET-RECORD-2026-12-23) | The chain's own instruction asset, read by the production machinery at use |
| 2 | Machinery Passages v0.2 | `MACHINERY-PASSAGES-DRAFT-2026-12-23.md` (14,398 B; `23a66edb…ad03328df`) | **ADOPTED** with the set; amends the named passages of #3 only | With #3, as the machinery's amended passages |
| 3 | The Machinery Document | `SYNC-FM-MACHINERY-2026-12-21.md` | **STANDING** — Alex-examined and ACCEPTED as the rebuild specification (fourth edition §5); every passage not amended by #2 stands exactly as written | The machinery reference the build is built to; the passages the desks' papers cite |
| 4 | The Common Core v0.2 | `COMMON-CORE-DRAFT-2026-12-23.md` (17,562 B; `7e7daf2f3…9a1146`) | **ADOPTED** with the set; Part 1 of every desk's packet | Inside each desk's packet asset, first part |
| 5 | The Producer's Desk v0.2 | `PRODUCER-DESK-DRAFT-2026-12-23.md` (34,354 B; `ecbdcf6d…2e133e7`) | **ADOPTED** with the set (specification + hand-off forms + desk notes) | The Producer packet asset (core + this paper) |
| 6 | The Scout's Desk v0.2 | `SCOUT-DESK-DRAFT-2026-12-23.md` (50,393 B; `36ed704b…7ab1bba64bc`) | **ADOPTED** with the set; carries the reconciled Gathering Skill (Part 5) and the sources paper's standing (Part 6) | The Scout packet asset (core + this paper) |
| 7 | The Writer's Desk v0.2 | `WRITER-DESK-DRAFT-2026-12-23.md` (45,460 B; sha256 `24934166857d60b7c7fdbf66ec5a79cedfdba6293664226d768acd5d80ce38f5`) | **ADOPTED** with the set; carries the reconciled Broadcast Skill (Part 5) | The Writer packet asset (core + this paper); the skill's placement per §4.3 item C |
| 8 | The Handoff Contracts v0.2 | `HANDOFF-CONTRACTS-DRAFT-2026-12-23.md` (16,263 B; `c6c2c63b…f89bf3c01391`) | **ADOPTED** with the set; the four hands stated once, above the desks' own copies | Carried with the chain asset (#1); the desks' own form copies ride in #5–#7 |
| 9 | The Mixer Skill | `duplex-poc/MIXER-SKILL-2026-12-23.md` (shelved at `23d79e30`) | **ADOPTED** by Ben's tap, 2026-12-23 13:06 — with the divergence of §4.3 item B | The assembly instruction the render executes, **as amended in practice by #10** |
| 10 | The ear-ratified assembly recipe | Recorded in SYNC-FM-LISTS 2026-12-23 14:22–14:35 and fourth edition §13 (reference mix `duplex-poc/cloned-test-bed75/cloned-test-treble-final.mp3`) | **RULED by Ben's ear** — governs every mix in practice since 14:30; not yet written into #9's text | The render's dynamics, bed, and shelf settings (§3.8) |
| 11 | The Performance Skill, joint draft v0.2 | `WRITER-PERFORMANCE-SKILL-JOINT-DRAFT-2026-12-23.md` (shelved `cd28e753`) | **APPROVED** by Ben's tap, 2026-12-23 03:14; the PoC ran under it | The performed-conversation instruction — subject to §4.3 item A |
| 12 | Cast Profiles, working edition | `CAST-PROFILES-WORKING-2026-12-21.md` | **CURRENT** — William's name and voice written in 2026-12-23; Ben's prose governs, working detail provisional by the file's own terms | The `cast-profiles` asset, regenerated at packaging (§3.10) |
| 13 | The Scout's sources paper | `SCOUT-SOURCES.md` | **STANDING** — its reconciled standing is carried in #6 Part 6 | With the Scout packet / the catalog slice (§3.7) |
| 14 | The schedules | `SYNC-FM-SCHEDULES.txt` (the two programme schedules as they stand in the record, 2026-12-21); the Overnight Edition paper `PRODUCER-NIGHT-OVERNIGHT-2026-12-21.md` | **STANDING as encoded** — the schedule ships inside the app and is not fetched (Chain draft §1); the run paper's stale lines are named in §4.3 item E | The `rundown` asset, regenerated from the encoded schedules |
| 15 | The design in plain words | `WHAT-SYNC-FM-IS.md` | **CURRENT** — written 2026-12-23, checked against the record | Not a desk text: the reference the build's behaviour is promised against (where the app and the handbook disagree, the disagreement is named, per the build's standing instruction) |

### 4.2 Drafts and superseded texts — pinned as NOT governing

| Text | File | State |
|---|---|---|
| The Playwright Skill | `WRITER-PLAYWRIGHT-SKILL-DRAFT-2026-12-23.md` | **DRAFT** — "Governs nothing until Ben approves" (its own header; Ben's split rulings 2026-12-23 03:21–03:24) |
| The Typesetter Skill | `TYPESETTER-SKILL-DRAFT-2026-12-23.md` | **DRAFT** — same standing |
| The split reading copy | `SPLIT-SKILLS-COMBINED-2026-12-23.md` | A reading copy of the two drafts above, word for word — **not a source** |
| Performance Notation | `PERFORMANCE-NOTATION-DRAFT-2026-12-23.md` | **DRAFT** — "Governs nothing beyond the split proof-of-concept run until Ben rules further" |
| Performance Skill v0.1 draft | `WRITER-PERFORMANCE-SKILL-DRAFT-2026-12-23.md` | Superseded by the joint draft (#11) |
| The Kit draft | `WRITER-PERFORMANCE-SKILL-KIT-DRAFT-2026-12-23.md` | Reference only, per Ben's fresh-creation ruling (SYNC-FM-LISTS 2026-12-23 03:12–03:15) |
| The three agent specifications | `SYNC-FM-PRODUCER-AGENT-SPEC-2026-12-21.md` · `SYNC-FM-SCOUT-AGENT-SPEC-2026-12-21.md` · `SYNC-FM-WRITER-AGENT-SPEC-2026-12-21.md` | **SUPERSEDED as governance** by the v0.2 desk papers, which carry their reconciled texts |
| The three packets | `PACKET-PRODUCER-DRAFT-2026-12-22.md` · `PACKET-SCOUT-DRAFT-2026-12-22.md` · `PACKET-WRITER-DRAFT-2026-12-22.md` | **SUPERSEDED as governance** by v0.2 — **but these are the texts the 9.1.1 app ships today** (see §4.3 item F) |
| The Chain, 2026-12-22 text | `THE-CHAIN-IN-WRITING-2026-12-22.md` | Superseded by #1 |
| The standalone Scout Skill | `SCOUT-SKILL.md` (approved by Ben 2026-12-15) | Its reconciled form governs inside #6 Part 5; the standalone file's text is pre-reconciliation |
| The standalone Broadcast Skill | `WRITER-BROADCAST-SKILL.md` (approved by Ben 2026-12-15) | Its reconciled content governs inside #7 Part 5; the standalone file's text is pre-reconciliation; placement per §4.3 item C |

### 4.3 Ambiguities the inventory cannot resolve — named, not guessed

- **A · The performance line's form.** The joint Performance Skill v0.2 is APPROVED (03:14) — and the playwright/typesetter split that succeeds its shape is DRAFT, governing nothing until Ben approves. The record does not say which form the app carries for performed conversations. → §8, question 5.
- **B · The Mixer: text versus recipe.** The adopted skill text (§2 expansion, §5/§6 compression and −15 LU bed) is superseded in practice by the ear-ratified recipe (§3.8). The build implements the recipe; the text changes only on Ben's ruling (fourth edition §21 item 7). → §8, question 6.
- **C · Skill packaging.** Ben ruled on 2026-12-22 00:38 that the Broadcast Skill stands as **its own file**, the Writer lane assembling packet first, Skill second, the packet governing on conflict (fourth edition §5). The reconciliation set's named-open list *still* carries the packaging question as open (set record), while also stating the skill's content is reconciled inside the Writer desk paper either way. The documents disagree in form; the build follows Ben's 00:38 ruling (own file, packet-first assembly) and the disagreement is named here. → §8, question 7.
- **D · Stale status headers.** Every v0.2 file's own header still reads "DRAFT… supersedes nothing until Ben rules on the reconciled set," and the set record's ruling line is still to be written in — paperwork, not substance (SYNC-FM-LISTS line 4402; fourth edition §21 item 38). Tonight's runs stage the v0.2 texts with those headers intact (see §4.4). The build treats the SYNC-FM-LISTS ruling as governing; the headers are not evidence against it.
- **E · The rundown paper's stale lines.** `PRODUCER-NIGHT-OVERNIGHT-2026-12-21.md` names Trevor as host and carries the 140 wpm standing law; `SYNC-FM-SCHEDULES.txt` likewise names Trevor. Both are superseded in those lines — William (2026-12-23 17:14) and the planning-pace mechanic (measured pace × 0.95; target range 0.95×–1.05×; v0.2 set, correction 5). The papers' slot structure stands; their prose on host and pace does not. The app's assets are regenerated under the current rulings (§3.10, #14).
- **F · The shipped app's desk texts are the old packets.** The build's asset replacement (§4 headline) is therefore a **governance change arriving inside a machinery build** — named plainly so nobody mistakes it for a format conversion. The in-app chain has never run the v0.2 papers on a phone; that is part of what the test tests.
- **G · The word "buffer."** The v0.2 papers use *buffer* for a retired concept (the Writer checklist's historical title, "the pre-buffer checklist," whose body states that buffer is retired — set record's verification note). Today's buffer (§3.5) is a different machine with the same name: written-stock depth. The build and the log window use the word only in today's sense; the collision is named so no desk paper is misread as ruling on §3.5.

### 4.4 The staged assemblies — tonight's working form, compared

The teams running tonight assemble their desks exactly as §4.1 prescribes: in the write-ahead run folders (`write-ahead/block-*/work/`), the staged texts are `core-staged.txt` (the v0.2 Common Core), `chain-staged.txt` (the v0.2 Chain), `producer-desk-staged.txt`, `scout-desk.txt`, `writer-desk.txt` (the v0.2 desk papers) — byte-headed identically to the adopted files, including the stale DRAFT headers of item D. Shared run material stands in `write-ahead/shared/` (CAST-PROFILES.md, TOLD-REGISTER.md, MUSIC-FACTS.md, SHARED-PARTITION.md, the count tool). **No drift found between the staged assemblies and the adopted papers** — the drift in tonight's system is the one in item F: the phone still carries the 2026-12-22 packets, and only this build closes that gap.

---

## 5 · Today's changes — each one, cited

Every change ruled on 2026-12-23 that this build must reflect, with its document:

1. **The reconciled set v0.2 governs the desks** — Ben's ruling, 02:56 (SYNC-FM-LISTS 4398/4402; set record; fourth edition §5). Reflected as §4.1 #1–#8 replacing the shipped packets.
2. **The Individuality Rule** — Ben's, written in 02:40, byte-identical in the common core §4 law 9, the Writer paper §3, the Producer paper §9 (fourth edition §5). Carried inside the v0.2 assemblies; the Producer inspects against it, an interchangeable line a named defect.
3. **The catalog direction** — registry, keepers, gate, evidence class never upgraded, grey-stocked rights (Ben, 01:16–01:52; Machinery B3 as reconciled). Reflected as §3.7.
4. **The joint Performance Skill v0.2 approved** — Ben's tap, 03:14 (SYNC-FM-LISTS 4419). Reflected as inventory #11, subject to open question 5.
5. **The Mixer Skill adopted** — Ben's tap, 13:06 (SYNC-FM-LISTS 4463; fourth edition §13). Inventory #9.
6. **The ear-ratified assembly recipe** — compressor off altogether (14:25), expander off (14:30, "night and day better"), bed at dialogue −25 LU (14:32, "Much better"), treble shelf −2 dB ≥8 kHz (14:35, "Perfect") (SYNC-FM-LISTS 4471–4476; fourth edition §13). Reflected as §3.8 — the operative mix law for the build.
7. **Music gaps** — a gap where a song is intended is not dead air (Ben, 15:12; SYNC-FM-LISTS 4477). The render and the log window treat script-intended music positions as content, not failure.
8. **Bumpers** — Ben's definition (15:17) as refined (15:18): a bumper is a named entity **inside the block script**, between sections, facing both ways — acknowledgement of what aired, gearing up for what comes. The 15:17 note stands in the lists as "Ben's proposal, in discussion — not yet a ruling"; the 15:18 refinement is recorded without that label. The script form the desks deliver tonight carries bumpers as script entities; the build's stock format accepts them as such. The status difference between the two notes is named here, not resolved → §8, question 8.
9. **The production-clock rule** — done before its hour, strictly in clock order (Ben, 15:21). §3.6.
10. **The null-and-void condition** — coordinator work is scaffolding; acceptance is the desks running the chain on Ben's phone, unaided (Ben, 15:25). The test's defining condition (§7).
11. **The trigger ruling and its reframing** — play-start fires production (15:36), reframed at 15:52 to the **render** under the split. §3.3.
12. **The write/render split** — writing several blocks ahead, rendering ahead of playback only (15:37), **as amended** to two rendered held (16:42–16:44). §§3.3–3.5.
13. **The final folder** — one folder of finished episodes (15:37). §3.1.
14. **The log window** — Ben's design note (15:44), sequenced after the audit, which is delivered. §3.9.
15. **The master buffer lifecycle** — written-but-unrendered returns at rollover; writing stock reusable, rendering stock perishable (16:01). §3.5.
16. **Alex's smallest-correction scope** — the five proofs in order; no orchestration layer, no recovery framework, no state machine (16:01; fourth edition §16). This build is scoped to those proofs, widened by Ben's 18:32–18:34 order to the full loop in one app — the widening is Ben's, recorded here so Alex can examine it as such.
17. **Honest counting** — spoken lines only, standing rule from the verified correction (16:19–16:22; fourth edition §§5, 14–15). §3.4.
18. **§15 as corrected** — "No timed retry; an early play-out may re-request"; production on the phone *expected from the code, not proven* (16:19–16:31; fourth edition §15). §3.3.
19. **William** — the night host's name ruled (17:14); tonight's blocks renamed at inspection (17:15). §3.10; inventory #12.
20. **The schedule shift and the write-ahead five** — tonight's run orders (16:39–16:48), **not** app mechanics: they govern tonight's stock production, and per Ben's 18:37 clarification the app does not depend on them. Named here so their absence from §3 is a decision, not an omission.

---

## 6 · The test itself

**What Ben does.** Installs the new app fresh (full fresh app, never an update; the SETUP card 04 grant given once, so the station's files live on the shared shelf). Opens it, presses play inside an hour whose block stands rendered and ready (the shipped rendered block covers the first hour). Then he watches the log window. Nothing else. No assistance from Remmy, no ferrying, no hand-carrying — any touch from outside the phone during the run voids the test (the null-and-void condition).

**What he sees, stage by stage** (the log window's contents, §3.9):

1. On play: the current block playing; the window shows **render started** for the next block in the queue — and shows **no writing desks invoked** by the play press (Alex's proof 2, visible).
2. During the hour: the render completes — **render review passed · rendered and ready** — and the buffer line reads **rendered ready: 2**. Behind it, the writing chain works the blocks beyond the stock: **planning · gathering · ruling · writing · inspecting** entries appear per block, with honest counts as blocks are stocked, and the buffer line holds at **written ahead: 5** (Alex's proof 5, visible).
3. At the boundary: the rendered block **delivers at its hour** and plays; the window names the delivery. The queue advances on the airing, and the render of the next-next block and the writing of the next block beyond the buffer are already in motion.
4. The failure drill, if Ben chooses to run it (Alex's revised phone test, fourth edition §16): a render deliberately failed — the window shows the failure with its stage, **the episode stays in the folder**, and the same episode renders again. The episode is never consumed.

**Evidence the phone leaves behind.** The store's files, read back after the run: `rendered-chunks/<absHour>/` for the rendered blocks, `produced-chunks.txt` and `programme-queue.txt` advanced by airings only, the stock folder's contents and counts, and the log window's persisted entries — the read-back the 9.1.1 test never got (TRIGGER-AUDIT §4). The build report (§9) names exactly which files constitute the evidence and where they live under the grant.

**What counts as PASS, in Ben's terms.** He pressed play; the team visibly worked — writing through the chain, rendering the next block — unaided; the boundary delivered; the buffer held five written and two rendered. The loop holds.

**What a failure at each stage looks like, and what it would mean:**

| Stage | Failure as Ben sees it | What it means |
|---|---|---|
| Play-start | No render entry appears | The handoff to render-only is broken — the audit's defect family, at the initiation point |
| Render | "Render failed" with no retry entry, or the episode vanishes from the folder | The §15 defect survives in the new machinery — the retry is the correction, and it has failed |
| Render review | A block marked ready that his ear later convicts (ghost, waving, voice under voice) | Assembly departed from the ear-ratified recipe (§3.8) — a recipe failure, not a machinery failure |
| Boundary | The host bridge starts ("not ready yet") | No rendered block stood ready — the render lead or the queue failed upstream; the bridge line is the failure showing itself |
| Writing chain | A stage entry stops and never resumes, with no failure named | A silent stall — the one-shot pattern in writing form; the log window has failed its purpose even if the chain later recovers |
| Inspection | A block stocks whose inspection record his proof pass convicts (paperwork inside the script, asserted counts) | The honest-measure mechanism (§3.4) failed — the trial's defect, in the phone |
| Buffer | Written-ahead falls below five and does not recover while he watches | Replenishment is not proven — Alex's qualification made visible: depth alone is not a recovery mechanism |
| Stock | A block airs whose script he has already heard as new | The told register or the freshness rule failed at marking/play |

---

## 7 · What this build does NOT do, and does NOT prove

- **It does not prove endurance.** One test run proves the loop holds under Ben's watch. Days of unattended running are a longer watch, later (Ben, 2026-12-23 18:34).
- **It does not discharge the desk papers' own proofs.** The proving trial judged the chain's writing (capability proven; the totalling defect convicted — fourth edition §5). This test judges the *machinery carrying* the chain on the phone. A pass does not retroactively fix the count-inflation defect inside the desks' own notes; it proves the mechanical count (§3.4) stands over them in the app.
- **It does not build the correction scope beyond the split.** Alex's "not yet" list stands: no orchestration layer, no recovery framework, no state machine (fourth edition §16). Anything of that kind found necessary is a new scope, Ben's to order.
- **It does not fix 9.1.1's three named defects** — the video overlay circle, the in-hour block repeat, the short block (fourth edition §21 item 9) — except where the new machinery incidentally retires the short block's cause. They are un-ordered; this paper does not smuggle them in.
- **It does not touch the clock defect** (§9 of the fourth edition), whose fix Ben deferred until the write→play chain is proven — this test is part of that proof, and the 9.x tree's UTC-vs-local reckoning stands UNCHECKED into the build (§8, question 9).
- **It does not settle any §8 question.** Where the build meets one, it follows the standing ruling named in §8 and flags the meeting in the build report.
- **It does not publish anything.** No shelving, no page, no ferry is part of the build. The app is for Ben only.
- **It does not make tonight's coordinator-written stock into the desks' proof.** The stock is scaffolding (Ben, 2026-12-23 16:48); the proof is the phone's own chain, which is what the test measures.

---

## 8 · Open questions — for Ben and Alex to rule, not decided here

1. **Master buffer vs final folder.** One place or two — the master pool of reusable material vs the folder of inspected ready scripts (Alex, kept open 2026-12-23 16:31; fourth edition §15/§21). This paper implements one stock under Alex's "design nothing around the ambiguity" instruction. Ben's, at correction-scoping time — which is now.
2. **News expiry.** Homie's 48 h vs the one-week pool lifetime Ben ruled 2026-12-22 (fourth edition §21 item 10). Bears directly on §3.5's freshness: how old a returned news block may be and still air as news.
3. **Server-side gathering.** Named in Machinery B3 as the highest-ceiling architecture change; expressly outside the catalog calls' approval (fourth edition §21 item 11). The build implements the phone-side slice (§3.7); whether gathering ever moves server-side is Ben's, unmade.
4. **The honest measure's full form.** §3.4 carries the smallest form (a mechanical count the desks cannot override). The judgements' named fix — an honest measure *inside* the chain — is not yet a mechanism in any paper (fourth edition §21 item 6). Whether the smallest form suffices, or the mechanism must be designed into the papers first, is for Alex's examination of this paper.
5. **The performance line's form.** Joint Performance Skill v0.2 (approved) vs the playwright/typesetter split (drafts, governing nothing) — §4.3 item A. Which form the app carries for performed conversations?
6. **The Mixer skill's text.** The ear-ratified recipe governs in practice; the adopted text still carries the rejected §2/§5/§6 passages and lacks the treble shelf (fourth edition §21 item 7). The amendments are drafted in substance by the recipe. Ben's word writes them in.
7. **Skill packaging.** Ben's 2026-12-22 00:38 ruling (Broadcast Skill as its own file, packet-first) vs the reconciliation set's still-open packaging entry — §4.3 item C. The Scout Skill's packaging rides the same question.
8. **Bumpers' status.** Proposal-in-discussion (15:17) vs refined form recorded without that label (15:18) — §5 item 8. Are bumpers a ruled script entity the build must support, or a direction still settling?
9. **The clock.** The clock defect's fix is deferred by Ben's ruling until the write→play chain is proven, and the 9.x tree's UTC-vs-local state is UNCHECKED (fourth edition §§9, 21 item 4). The new app inherits the base's reckoning; if the reckoning is wrong, the production clock (§3.6) is wrong with it. Does the build verify the reckoning first-hand as part of its foundations (§9, step 1), or is that a separate scope?
10. **The in-phone lanes.** Which lanes the phone's chain calls, and whether the shipped keys are valid, are UNCHECKED (TRIGGER-AUDIT §4); the old cascade's last resort stands unkeyed as shipped, and the trial's lane record shows free-lane ceilings that cannot carry whole-paper packets by arithmetic (fourth edition §5). The build cannot be scoped tighter than the record here: the lane set the chain runs on is a decision the record has not made.
11. **The dead stage.** Which stage of 9.1.1's `produce()` died on Ben's phone is UNCHECKED (TRIGGER-AUDIT §4). Under the new mechanics Alex re-aimed the question at the render. Does Ben run the audit's §6 phone test (or its re-aimed form) on 9.1.1 before this build, or does the new app's log window serve as the instrument that answers it in the new machinery?
12. **Pause and overrun at the hour's turn.** Named open in the reconciliation set: a pause against the hour's turn, and an item overrunning the turn. The new mechanics meet both at every boundary.
13. **The Machinery's UNSETTLED items.** A2 slot mix, gather cadences, C3 thresholds, D3 lane cap, D5 link length, F2 interaction length (set record's named-open list) — each is a place the build would otherwise guess. The build inherits the Machinery's own UNSETTLED marks and invents nothing past them.
14. **Which flow pool holds YouTube links.** Named open in the set record; bears on music and video slots in the catalog slice (§3.7).
15. **The §6 loudness question.** Programme loudness lands ≈ −20.3 to −20.5 LUFS against the −16 target under the ear recipe; a limiter is the only closer the record names; Ben has made no ruling (fourth edition §21 item 8). The build ships the recipe as it lands and does not close the gap by invention.

---

## 9 · The build plan, in sequence

Foundations before what consumes them (Ben's standing order of operations). The build runs **in parallel with the writing teams** once tapped (Ben, 2026-12-23 18:37); no step waits on tonight's stock.

1. **Foundations.** The 9.1.1 base verified first-hand (tree, package, the audit's provenance); the store family and the clock reckoning read in the code as they stand (question 9's verification, if ruled into this build); the asset-replacement map drawn — every §4.1 text to its asset, every superseded asset named for removal.
2. **The text swap.** The v0.2 assemblies replace the 2026-12-22 packet assets (core + desk paper per desk; the Broadcast Skill per §4.3 item C's ruling; cast profiles regenerated with William; the rundown regenerated from the encoded schedules). Verified by digest against the set record: the app carries the approved bytes, not a retype.
3. **The stock slot.** The folder shape (§3.1) implemented content-agnostically: shipped stock adopted at first run; the in-phone chain's finished blocks entering in the same shape; the queue (§3.2) advancing on airings only. Whatever inspected stock exists at packaging time is packaged; the build report lists it by name — and lists the empty slots as empty.
4. **The render path.** Play-start re-aimed to render-only (§3.3); the render itself (typesetter → Phonon → Mixer under the ear recipe, §3.8); render review; the render-only retry. The shipped rendered block for cold start (§1) is produced by this same path, on the bench, from a stocked script.
5. **The writing chain in-phone.** The chain (§3.4) wired to the catalog slice (§3.7), the mechanical honest count, the buffer targets (§3.5), and the production clock (§3.6) — writing on its own lead, in clock order, while playback proceeds.
6. **The log window.** §3.9's contents, as ruled on this paper, over the machinery of steps 3–5; its entries persisted with the store.
7. **The face, untouched.** The window is an addition, not a redraw (fourth edition §17). No styling pass — styling is deferred until the radio is tested.
8. **Verification before delivery.** The bench walks Alex's seven checks (fourth edition §16) in order, as far as a bench can; the phone-only checks are named as phone-only in the report, not bench-claimed. Then delivery under the standing law (§2): full fresh app, new package identity, version in the drawer label and the real number, the exact `.apk` filename, the card 04 grant sequenced once in the delivery message, and the **build report carrying Ben's checklist beside the system checks** — his checklist seeded from §6: *presses play · the window shows the render start with no writing invoked · the render completes and reads ready · the buffer holds five written / two rendered · the boundary delivers · a failed render leaves its episode in the folder* — with **every known gap labelled in the delivery itself**, before Ben opens the file.
9. **The test.** Ben's hands, §6. Remmy's part ends at delivery; during the run she does not assist (the null-and-void condition). After the run, the store's evidence is read back and the result recorded in SYNC-FM-LISTS either way — pass, or the stage the failure named.

---

## Appendix · Sources read for this paper

SYNC-FM-LISTS.md (through 2026-12-23 18:37) · trigger-audit/TRIGGER-AUDIT.md · BREAKDOWN-2026-12-23-FOURTH-EDITION.md (esp. §§5, 8, 13, 15–17, 19, 21) · WHAT-SYNC-FM-IS.md · RECONCILIATION-SET-RECORD-2026-12-23.md · the v0.2 set (THE-CHAIN-IN-WRITING-DRAFT, MACHINERY-PASSAGES-DRAFT, COMMON-CORE-DRAFT, PRODUCER-DESK-DRAFT, SCOUT-DESK-DRAFT, WRITER-DESK-DRAFT, HANDOFF-CONTRACTS-DRAFT, all 2026-12-23) · SYNC-FM-MACHINERY-2026-12-21.md · CAST-PROFILES-WORKING-2026-12-21.md · PRODUCER-NIGHT-OVERNIGHT-2026-12-21.md · SYNC-FM-SCHEDULES.txt · SCOUT-SKILL.md · SCOUT-SOURCES.md · WRITER-BROADCAST-SKILL.md · WRITER-PERFORMANCE-SKILL-JOINT-DRAFT-2026-12-23.md · WRITER-PLAYWRIGHT-SKILL-DRAFT-2026-12-23.md · TYPESETTER-SKILL-DRAFT-2026-12-23.md · SPLIT-SKILLS-COMBINED-2026-12-23.md · PERFORMANCE-NOTATION-DRAFT-2026-12-23.md · duplex-poc/MIXER-SKILL-2026-12-23.md · the 9.1.1 tree at syncfm-rebuild/ (layout and asset family) · tonight's staged assemblies under write-ahead/ and rabbit-hole-block/ · final-folder/ as it stands.
