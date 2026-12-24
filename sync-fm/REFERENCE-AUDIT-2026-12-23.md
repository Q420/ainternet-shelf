# REFERENCE-AND-MECHANISM AUDIT — sync fm places, stores and phone mechanisms · 2026-12-23

**Auditor:** subagent for coordinator Remmy, at Ben's order (SYNC-FM-LISTS 21:08–21:17).
**Read-only** except this file. No external model lanes used; all findings are first-hand reading.
**Bodies audited:** (1) `SCOPE-FULL-LOOP-TEST-APP-2026-12-23.md` (as corrected through the 21:15 corrections package);
(2) the desk papers and other papers at `~/workspace/night-service/*.md` — principally the v0.2 reconciled set
(`THE-CHAIN-IN-WRITING-DRAFT`, `MACHINERY-PASSAGES-DRAFT`, `COMMON-CORE-DRAFT`, `PRODUCER-DESK-DRAFT`,
`SCOUT-DESK-DRAFT`, `WRITER-DESK-DRAFT`, `HANDOFF-CONTRACTS-DRAFT`, all 2026-12-23), `SYNC-FM-MACHINERY-2026-12-21.md`,
`WHAT-SYNC-FM-IS.md`, `BREAKDOWN-2026-12-23-FOURTH-EDITION.md`; `SYNC-FM-LISTS.md` read for place-name usage in
rulings only (it is a log — no edit to its history is proposed anywhere in this audit);
(3) `PIPELINE-MERMAID-2026-12-22.mmd` (the flow, redrawn 2026-12-23, recycling road amended 21:05);
(4) the app tree `syncfm-rebuild/` — principally the live 9.1.1 package `java/ca/mrnight/syncfm911/`,
`build_rebuild.py`, and asset names. The 9.0/9.1.0 packages (`syncfm90`, `syncfm910`, `syncfm801`) were spot-checked
only where a name carries across versions.

**Settled record used as the yardstick** (given in the brief; verified against SYNC-FM-LISTS 4524–4528):
the **main gallery** = the catalog — the stock of material to browse and pick, kept by Kip the Keeper, picked from
by Scout or Gabe. The **master buffer** = the playback-side holder of what is loaded and queued — Ben's model
(21:10): *"The gallery is a video store and the master buffer is the VCR."* They are **distinct places** and must
never be merged (Ben, 2026-12-23 21:09–21:10).

**Judgements:** CONSISTENT · WRONG-IN-PAPER (exact replacement wording proposed) · CODE/DESIGN ITEM (named for
Ben; no change proposed) · PHANTOM · SHARED NAME.

---

## A · THE MAP — every distinct place, its settled name, and where each name for it appears

### A1. The main gallery = the catalog (keeper-side stock of material to browse and pick)
- **Settled name:** the (main) gallery / the catalog. Keeper: **Kip** (flow) = "a catalog keeper" / "Kip the Keeper".
- **Appears as:** "THE CATALOG — the main gallery" with pools NP/BP/SB/EG and Kip + the source registry —
  `PIPELINE-MERMAID-2026-12-22.mmd`, CATALOG subgraph. "one catalog — the desks' own little internet: a source
  registry, a catalog gate worked by a keeper with rejection authority" — scope §3.7 (line 96). "the catalog…
  the deep shelf" — `COMMON-CORE-DRAFT` §5 (line 61). "Supply — the keepers and the catalog" —
  `THE-CHAIN-IN-WRITING-DRAFT` §2. "a stocked library the station calls its catalog" — `WHAT-SYNC-FM-IS`,
  "How a block gets made". Supply-side in scope §§3.4/3.7, Scout/Producer desk papers (shop/checkout language).
- **In code:** **no such place exists** — no `catalog`, `gallery`, `Kip` or `Gabe` identifier anywhere in
  `syncfm911` (grep: zero hits). See CODE/DESIGN ITEM D1/D4.

### A2. The master buffer (playback-side holder — what is loaded and queued)
- **Settled name:** the master buffer. Ben's VCR (LISTS 4528). **Not** the gallery, **not** the final folder.
- **Appears as:** the destination of the §3.5 recycling lifecycle in scope §3.5 (line 83), scope §5 item 15
  (line 208), fourth edition §§1/16 (lines 49, 68, 286), `SYNC-FM-CHANGELOG` line 34, LISTS 4488 — in every one
  of those texts as the place *written-but-unrendered blocks return to*, which is the gallery's road in the flow
  (see WRONG-IN-PAPER W2/W5). Equated with the final folder in scope §3.1 (line 55) and fourth edition §16
  (line 286) — see W1/W4. Correctly **distinguished** from the master unit in fourth edition §5 (line 96):
  "the two are kin, not the same store, and this edition does not merge them."
- **In code:** **no such place exists** — no `master`, `buffer` (as a place), `gallery` identifier in `syncfm911`.
  The nearest code reality is `rendered-chunks/<absHour>/` + `programme-queue.txt` under `Store` — i.e. what is
  rendered/loaded and what is queued — but no paper and no code line names that pair "master buffer". Mapping is
  Ben's to settle (Undetermined U2).

### A3. The final folder (service-side folder of finished, inspected block scripts)
- **Settled name:** the final folder; in the scope paper also "the stock folder" (§3.1 heading: "The stock
  folder (the final folder)").
- **Real place:** `~/workspace/night-service/final-folder/` — verified on disk at audit time: five slot folders
  (`1800-the-archive`, `1900-curious-minds`, `2000-first-light`, `2100-the-morning-frequency`,
  `2200-the-daily-briefing`), holding `BLOCK-SCRIPT.md`, and for 1900/2100 also `PRODUCER-INSPECTION.md` and
  `DELIVERY-NOTE.md`.
- **Appears as:** "one final folder full of finished episodes" — fourth edition §§1/16 (lines 15, 23, 49);
  scope §§1, 3.1, 5 item 13, 6, 9; `WHAT-SYNC-FM-IS` ("The finished script goes into the folder… a single
  stocked folder of finished episodes — the only place finished work lives").
- **In code:** **does not exist** — the app has no final/stock folder, no slot folders, no script adoption
  (see D2). The service-side folder and the in-app "stock folder" of scope §3.1 are the same *shape* in the
  paper and two different *places* in reality today (one on disk, one not built).

### A4. The stock folder in the app (shipped stock adopted at first run)
- **Settled name:** the stock folder / stock slot (scope §§1, 3.1).
- **Appears as:** scope line 20 ("ships with a stock folder of finished, Producer-inspected… block scripts"),
  §3.1 "In the app" (line 54: shipped stock rides as assets in slot shape, adopted into the store at first run).
- **In code:** **does not exist in that form.** What ships is `assets/block/` — **one already-rendered block**
  (`block.txt` + WAVs), copied by `build_rebuild.py` (CONFIG_911 branch) from the 9.1.1 production render dir,
  plus `assets/story-bank/`. `Store.adoptShippedBlock()` (`Store.java:151ff`) adopts that **rendered** block into
  `rendered-chunks/<absHour>/` and appends its hour to `produced-chunks.txt`. No script, no slot folder, and no
  stock count is adopted. Scope §3.1's claim that `adoptShippedBlock` "already establishes the pattern" for
  script-stock adoption overstates the code: the pattern it establishes is for a rendered block. See D2.

### A5. The phone store — `syncfm-shelf` (on-device store family)
- **Settled name:** the phone store; its folder name is `syncfm-shelf`.
- **Real place (code):** `Store.java:50–67` — base is `Environment.getExternalStorageDirectory()/syncfm-shelf`
  when the all-files grant stands (`shelfBase=true`, `shelfInForce()`), else the app's private external files
  dir. Seeded file family (`Store.seed()`, `Store.java:96–110`): `rendered-chunks/`, `topics.txt`, `pools.txt`,
  `programme-queue.txt`, `produced-chunks.txt`, `told-register.txt`, `programme-told.txt`, `context.txt`,
  `reddit-bank.md` (seeded from asset `story-bank/REDDIT-BANK.md`), `cast-profiles.txt`, `airport_lounge.mp3`,
  plus `greeting.wav` written by adoption.
- **Appears as:** flow STORE subgraph ("6 · THE PHONE STORE — syncfm-shelf, survives close and reinstall");
  Chain §6 ("The phone store — syncfm-shelf"); Machinery H1 "The essentials shelf" (`MACHINERY-PASSAGES-DRAFT`);
  fourth edition §17 ("/storage/emulated/0/syncfm-shelf — the folder that survives a fresh package", with the
  full file table); scope §2 (line 37, "the store family") and §6 evidence list (line 242 in the paper's
  numbering: `rendered-chunks/<absHour>/`, `produced-chunks.txt`, `programme-queue.txt`).
- **User-facing in code:** `SetupDrawer.java:417–425` — "The shared shelf… in the syncfm-shelf folder";
  `SetupCards.historyMeta` — "shelf linked / shelf not linked". Consistent with the papers.

### A6. The catalog's pools (inside A1, keeper/flow side)
- **Settled names:** news pool (refreshed 3× a day), bulletin pool (short cycle), story bank (keeper-stocked
  shelves), evergreen pool (weekly). Entry lifetime ONE WEEK (Ben, 2026-12-22); flow caps 12 / ≤4 per source.
- **Appears as:** flow CATALOG subgraph (NP/BP/SB/EG) and GATHER subgraph (Gabe "writes to the pools and
  nowhere else"); Chain §§2–3 (flow pools vs catalog stock separated; "the bulletin shelf" in
  `BENS-COMPILED-SUGGESTIONS` line 166 is the bulletin pool under a shelf name — see S2); Common Core §5;
  scope §3.7.
- **In code:** **no pools exist as places.** There is one flat file, `pools.txt`, rewritten whole by
  `Production.scoutSupply()` (`Production.java:421–478`) from **live RSS fetches** plus the Reddit bank, holding
  mixed NEWS/VIDEO rows. It is not Kip-kept, not tiered, and not the catalog's pools. See D4.

### A7. The master catalog vs the phone's synced production slice
- **Settled names:** the master catalog (keeper-side); the (synced) production slice, 48–72 hours (phone-side).
- **Appears as:** Chain §3 (line 116–125) and changelog item 12 (line 356) — call 3 of the five calls, approved
  by Ben 2026-12-23 01:46; Machinery B3/B4 and H1 (`MACHINERY-PASSAGES-DRAFT` line 65: "The master catalog
  itself stands keeper-side; what the shelf holds is the phone's slice of it"); scope §3.7 (line 98); fourth
  edition §1 (line 39, call 3).
- **In code:** **neither exists** — no slice, no sync, no digest/version/rollback, no checkout write-back.
  The phone's only stock-like files are `pools.txt` (A6) and `reddit-bank.md`. See D4.

### A8. The told registers / books
- **Settled names:** the Producer's Book (told news/stories) and the Programme Register (told bank/video);
  together, for checkout purposes, the told ledger (Chain §9). Plus the three-day context beside them.
- **Real files (code and papers agree):** `told-register.txt` = the Producer's Book (`ProducersBook.java:41`
  reads it; fourth edition §17 table); `programme-told.txt` = the programme register
  (`DrawerRoom.Register`, `DrawerRoom.java:56–67`; fourth edition §17 table); `context.txt` = the three-day
  context (`Store.seed()`).
- **Appears as:** flow REG subgraph (BOOKA/BOOKB/CTX, "TOLD = EXPIRED"); Chain §9; Common Core §5; scope §3.5
  ("The told register", singular, for the family); `BlockManifest` TOLD rows typed `BOOK|REGISTER`
  (`BlockManifest.java:12,20–26`).
- **Timing discrepancy in code:** see D3.

### A9. The master unit = `programme-queue.txt`
- **Settled name:** the master unit — written-but-unaired work, settled at the hour's turn (unplayed NEWS
  deleted; unplayed STORY/VIDEO/INTERVIEW deposited whole and untold).
- **Appears as:** Machinery §E2 / round-6 ruling (`SYNC-FM-MACHINERY-2026-12-21` line 222); Common Core §5
  (line 62, "The master unit"); Producer desk (lines 325, 344); Chain §9 (line 304: "back into the catalog
  stock or the master unit"); fourth edition §17 table ("`programme-queue.txt` | The master unit"); scope §3.2
  (line 59: "the queue's file form (`programme-queue.txt`, the master unit of written-but-unaired work)").
- **In code:** the file exists, but its behaviour is not the master unit's: `Production.produce()` **overwrites**
  it with the single just-produced hour (`Production.java:303–305`, `writeText`), and nothing in `syncfm911`
  deposits unplayed items into it at a turn, deletes unplayed news from it, or draws a standing item from it.
  See D5.

### A10. The story bank / Reddit bank
- **Settled names:** the story bank (a catalog pool, A6); its phone copy is `reddit-bank.md`.
- **Appears as:** flow SB; Chain §§2–3; build assets `story-bank/{REDDIT-BANK.md,INDEX.md,STOCK.md,FORMAT.md}`
  copied by `build_rebuild.py:188` from the service-side bank; `Store.seed()` seeds only `REDDIT-BANK.md` into
  the store as `reddit-bank.md`, read by `Production.scoutSupply()` (`Production.java:485ff`).
- **Also on disk, a different place with the same word:** `~/workspace/night-service/bank/` — a legacy folder of
  `seg-001.mp3`…`seg-034.mp3` + `manifest.json` (2026-12-15). No current paper's "bank" means this folder.
  See SHARED NAME S3.

### A11. The rendered chunks (playback-side rendered stock)
- **Settled name:** `rendered-chunks/<absHour>/` in the phone store; in the flow, "THE RENDERED — three in hand"
  (STORE subgraph, RSTOCK) under Ben's 19:49 count (playing + two ready).
- **In code:** `Store.renderedDir(absHour)` (`Store.java:87`); written by `Production.produce()`; read by
  `BlockPlayer.loadBlock()`; deleted at eviction by `BlockPlayer` (`Store.deleteTree(store.renderedDir(...))`,
  `BlockPlayer.java:523`). The **count** the code actually holds is at most current + next (see Mechanism M4).

### A12. The bridge folder (host-bridge speech sections, in the phone store)
- **Appears in code only:** `BlockPlayer.runBridgeCycle()` (`BlockPlayer.java:714–715`) reads WAVs from
  `store.file("bridge")` — "sections the Writer keeps ready on the store". No paper in the audited set names
  this folder, `Store.seed()` never creates it, and no asset or build step populates it. See PHANTOM P2.

### A13. "The shelf" as the papers' transport (NOT a station place)
- The GitHub shelf — Q420/ainternet-shelf — is where papers are shelved for Alex/homie (e.g. fourth edition
  §15/§21 item 14: the Machinery paper "exists locally and is absent from the Shelf"). It is a different thing
  from `syncfm-shelf` (A5) in every occurrence checked; no audited paper confuses the two in a load-bearing
  sentence, but the bare word "shelf" is used for both, and for two more things besides. See SHARED NAME S2.

---

## B · FINDINGS

### CONSISTENT

- **C1 — Gallery = catalog, in the flow and the v0.2 set.** Flow CATALOG subgraph ("THE CATALOG — the main
  gallery"), Chain §2, Common Core §5, Scout desk (catalog shelves/matrix/checkout) all name one place with one
  referent, matching Ben's 21:10 model. The flow's recycling road lands on **KIP** in the CATALOG subgraph —
  consistent with the brief's settled record.
- **C2 — Master catalog keeper-side / production slice phone-side** is stated identically in Chain §3,
  Machinery H1, scope §3.7 and fourth edition §1 (call 3). (Existence in code is a separate matter — D4.)
- **C3 — The two told books and their files** agree across flow REG, Chain §9, fourth edition §17 and the code
  (`told-register.txt`, `programme-told.txt`, `context.txt`). The books "do NOT catch each other's repeats" in
  both the flow and `Production.toldIds()` usage.
- **C4 — `syncfm-shelf` as the phone store's folder name** agrees across flow STORE, Chain §6, Machinery H1,
  fourth edition §17, `Store.java` and the SetupDrawer user text. No station paper uses `syncfm-shelf` for the
  GitHub shelf or vice versa.
- **C5 — The master unit is distinguished from the master buffer** in fourth edition §5 (line 96) — the one
  place in the papers where the two "master" places are explicitly kept apart. Model wording for the fixes in
  W1/W4.
- **C6 — The catalog pools' names and lifetimes** (news 3×/day, bulletin short cycle, evergreen weekly, story
  bank, one-week entry lifetime) agree across flow, Chain §3, Common Core §5 and scope §3.7.
- **C7 — Scope §4.3 item G correctly names the retired-"buffer" collision** between the v0.2 papers and §3.5's
  buffer — as far as it goes. It does not go far enough: see S1 (the master buffer is a third "buffer").

### WRONG-IN-PAPER — exact replacement wording proposed

- **W1 — Scope §3.1, "Terminology" bullet (line 55)** names the final folder the master buffer, on the 16:01
  lifecycle ruling. Under Ben's 21:09–21:10 ruling the master buffer is the playback-side holder, a different
  kind of thing from a folder of scripts.
  **Replace the bullet with:** *"**Terminology.** This folder is the **final folder** (in this paper, the stock
  folder). It is not the **master buffer**: the master buffer is the playback-side holder of what is loaded and
  queued (Ben, 2026-12-23 21:10 — 'The gallery is a video store and the master buffer is the VCR'). It is also
  not the **main gallery** (the catalog, A1). Three places, three names; this paper's build implements the
  final folder only."*
- **W2 — Scope §3.5, "Recycling" bullet (line 83)** sends an unrendered/unselected written block back "to the
  master buffer at day rollover". The flow's recycling road (the drawn record of the same ruling) lands on the
  gallery/catalog, and Ben's 21:10 model says an unlistened block's material returns to the gallery "to be
  picked again".
  **Replace with:** *"**Recycling.** A written block that is not rendered, or not selected for its day,
  **returns to the main gallery (the catalog) at day rollover, never discarded** — 'Writing stock is reusable;
  rendering stock is perishable' (Ben's ruling to Alex, 2026-12-23 16:01; Alex's formulation adopted into the
  working record). It returns as material to be picked again by Scout or Gabe, carrying its age and its kind
  (see Freshness). Once written **and** rendered, a block leaves the writing pool; its audio stands for its
  broadcast and then perishes (kept only until aired)."*
  (Note the tension this exposes in the correction itself — LISTS 4527's parenthetical still ties the return to
  §3.5's master-buffer wording. See Undetermined U1. The log is not edited; the scope paper is the place to fix.)
- **W3 — Scope §8, question 1 (line 263)** still carries "Master buffer vs final folder — one place or two" as
  open for Ben. Ben settled it at 21:09–21:10 (distinct places; neither is the gallery).
  **Replace question 1 with:** *"1. **Master buffer, final folder, main gallery — SETTLED (Ben, 2026-12-23
  21:09–21:10).** Three distinct places: the main gallery is the catalog; the final folder is the folder of
  inspected ready scripts (§3.1); the master buffer is the playback-side holder of what is loaded and queued.
  This paper implements the final folder and the rendered/queued holding in the phone store (§§3.1–3.3, 3.5);
  which code structure carries the name 'master buffer' in the build is a build-time naming question under
  this ruling, not a terminology question."*
  The same closure applies to scope §3.1's "Alex has kept the question open…" sentence (removed by W1's
  replacement) and to CORRECTION-PASS-REPORT line 65 ("Master buffer vs final folder — untouched by this pass"),
  which is a report of a past pass and needs no edit.
- **W4 — Fourth edition §16 (line 286):** "A written block lives in the master buffer (the final folder)".
  The parenthetical equates two distinct places.
  **Replace with:** *"A written block lives in the **final folder**; written-but-unrendered, or not selected
  for the day's schedule, its material **returns to the main gallery (the catalog)** at day rollover — never
  discarded. (The master buffer is neither place: it is the playback-side holder of what is loaded and queued —
  Ben, 2026-12-23 21:10.)"*
- **W5 — Fourth edition §§1/16 recycling wording (lines 49, 68)** — "go back into the master buffer to be
  reused the next day" / "returns to the **master buffer** at day rollover".
  **In line 49, replace** *"go back into the master buffer to be reused the next day"* **with** *"return to the
  main gallery (the catalog) to be picked again on a later day"*. **In line 68, replace** *"returns to the
  **master buffer** at day rollover"* **with** *"its material returns to the **main gallery (the catalog)** at
  day rollover"*. (Ben's quoted 16:01 words in line 286/49 are a quotation and stand as spoken; it is the
  edition's own gloss around them that misnames the destination.)
- **W6 — `WHAT-SYNC-FM-IS`, "The buffer, or why nothing runs out":** "it goes back into the book, into the
  stocked folder's pool, to be drawn on another day" — this lands the returned block in the final folder's pool,
  merging the gallery return (A1) with the final folder (A3), and "the book" here is neither told book (A8).
  **Replace with:** *"it goes back to the catalog — the gallery the desks pick from — to be drawn on another
  day. Writing is reusable."* (The rest of the paragraph, including the freshness sentence, stands.)
- **W7 — Scope §3.1, "Its shape" bullet (line 53) is factually stale against the folder it describes.** It says
  the folder "holds two empty slot folders (1900, 2100)" each holding "`BLOCK-SCRIPT.md` + `INSPECTION.md`".
  At audit time the folder holds **five** slot folders, none empty, and the inspection file is named
  `PRODUCER-INSPECTION.md` (with `DELIVERY-NOTE.md` beside it in 1900/2100).
  **Replace the two sentences with:** *"On the service side the folder stands at
  `~/workspace/night-service/final-folder/`, one slot folder per block (`<HHMM>-<slug>/`), each holding
  `BLOCK-SCRIPT.md` + `PRODUCER-INSPECTION.md` (the write-ahead job's deliverable form, Ben's delivery-shape
  ruling, 2026-12-23 16:48). At the time of this paper the folder holds five slot folders (1800, 1900, 2000,
  2100, 2200) with scripts landed in all five and Producer inspections in two — stock lands as tonight's
  blocks pass inspection."* (Contents move nightly; the filename correction is the durable part.)
- **W8 — `SYNC-FM-MACHINERY-2026-12-21`, §E1 (line 136):** "WHERE IT MOVES: From the buffer to the listener,
  live" — a surviving reference to the buffer Ben retired in that same document's round-6 ruling (line 123:
  "THERE IS NO STANDING BUFFER of written work between chunks"; line 222 records the retirement).
  **Replace with:** *"WHERE IT MOVES: From the chunk to the listener, live — nothing pre-rendered, nothing
  banked."* (The Machinery passages draft already supersedes this passage's model; the stale word stands in
  the 2026-12-21 original.)
- **W9 — In the log (no edit proposed; recorded so no later reader treats it as settled):** LISTS 4524 glosses
  the recycling destination as "the main gallery (the catalog / master buffer)", equating the two places, and
  LISTS 4526 records a "one place" settlement of "master buffer vs final folder". LISTS 4527 **strikes 4526 as
  WRONG** and 4528 gives Ben's two-place model. The log's own correction stands as the record; the wrong
  wordings are listed here only because the brief asked for every misidentification to be named with evidence.

### CODE/DESIGN ITEMS — named for Ben; no change proposed in this audit

- **D1 — No gallery, catalog, master buffer, Kip or Gabe exists in the app code.** Grep over `syncfm911`
  (and the whole `syncfm-rebuild/java` tree): zero hits for `gallery`, `master buffer`, `catalog`, `Kip`,
  `Gabe`. The only place abstraction in the app is `Store`. Whether the new build names a code structure
  "master buffer" (and which one — see U2) is Ben's naming decision under LISTS 4526/4528, not a paper fix.
- **D2 — The in-app stock folder does not exist; the shipped-block pattern is a rendered block, not scripts.**
  Evidence at A4: `build_rebuild.py` CONFIG_911 copies `assets/block/` (one rendered block) + `assets/story-bank/`;
  `Store.adoptShippedBlock()` adopts rendered audio into `rendered-chunks/`. Scope §3.1's stock slot in slot
  shape is scoped-not-built. Building it changes packaging and first-run behaviour — Ben's tap territory.
- **D3 — Told marking in code fires at item START, not at play completion.** `BlockPlayer.java:42–44` (class
  comment) and `writeTold()` (`BlockPlayer.java:577–584`, called from line 542): "when an item STARTS airing,
  its TOLD rows are written to their books". The settled papers say the opposite: scope §3.5 ("marked told
  **when its play completes**… a play interrupted writes nothing"), Chain §9 ("written to its book at air, when
  it finishes playing"), Common Core §5 / Machinery C2. An interrupted item is therefore told in the current
  code and untold in the papers. Fixing it changes air behaviour — a named item for Ben.
- **D4 — Production fetches live and there is no catalog, slice, keeper or sync in the phone.** Evidence at
  A6/A7: `Production.scoutSupply()` fetches the four `FEEDS` RSS URLs live on the production thread
  (`Production.java:56–66, 437ff`), writes the single `pools.txt`, and reads `reddit-bank.md`. Scope §3.7
  already names this as the dependency the new build replaces; it is listed here because every paper reference
  to "the phone's synced production slice" currently points at machinery that is not there.
- **D5 — `programme-queue.txt` does not behave as the master unit.** Evidence at A9: overwritten per produce
  (`Production.java:303–305`); no hour-turn settle, no deposit, no draw-down anywhere in the tree. The papers'
  master-unit lifecycle (Machinery round 6; Common Core §5; Chain §9) is unimplemented, not misnamed.
- **D6 — The flow draws a free stream and a dial the settled record removed.** Flow LISTEN subgraph: "free
  stream: the DIAL governs… the dial does NOT affect the programme", and `SKIPN` "skip works ONLY in live-room
  free roam". Chain ("The station is programme-only. There is no free stream and no dial (both removed by
  Ben's ruling, 2026-12-22)"), Machinery G2 ("The dial is REMOVED") and fourth edition §17 (dial control
  removed in 9.1.0) say the opposite. The flow's own header claims "Settled record only" — the dial/free-stream
  boxes are not. Redrawing the flow is a design act; named here, not proposed.

### PHANTOM

- **P1 — "The master pool".** Scope §3.1 (line 55) and §8 Q1 (line 263) — "whether the master pool and the
  folder of inspected ready scripts are one place or two", "the master pool of reusable material" — following
  Alex's examination note (LISTS 4494). **No place named "master pool" is defined, ruled, or implemented
  anywhere else in the audited bodies**: not in the fourth edition's own text, not in the v0.2 set, not in the
  flow, not in code. It is a hypothetical in a question, carried as if it were a candidate place. W1/W3's
  replacements remove it.
- **P2 — The `bridge` folder in the phone store.** `BlockPlayer.java:714–715` reads host-bridge WAVs from
  `store.file("bridge")`. Nothing creates, seeds, ships or documents it: not `Store.seed()`, not
  `build_rebuild.py`, not any audited paper. On any install where no external hand has created it,
  `dir.listFiles(...)` returns null and the bridge silently falls through to the carried track — the folder is
  a reference to a place that does not exist in the system as built.
- **P3 — The in-app stock folder, as a present-tense place.** Scope §1 (line 20) speaks of the app shipping
  with it in the build's present tense. As a *scoped* place it is legitimate; as a description of the current
  tree it points at nothing (see D2). Listed here so the summary counts do not double-claim it: the judgement
  carried is D2, and P3 is the same fact seen from the reference side.

### SHARED NAME — one name, two or more places

- **S1 — "buffer" (four referents).** (a) The **retired** standing buffer of written work — Machinery §E
  (lines 120–136, 222), the Writer desk's historical title "the pre-buffer checklist" (`WRITER-DESK-DRAFT`
  line 427; its body and the Scout desk changelog, line 532, both state the buffer was retired 2026-12-21), and
  scope §4.3 item G. (b) Today's **written/rendered depth** — scope §3.5, `WHAT-SYNC-FM-IS` ("The buffer, or
  why nothing runs out"), flow STORE subgraph. (c) The **master buffer** — Ben's playback-side holder (A2),
  a different machine from (b): §3.5's depth is a *count of scripts in a folder*; the master buffer *holds what
  is loaded and queued*. Scope §4.3 G names the (a)/(b) collision and misses (c). (d) In code, `ByteBuffer` /
  `AudioTrack.getMinBufferSize` — audio plumbing, not a place; noted only so a grep does not mistake it.
- **S2 — "shelf" (four referents).** (a) `syncfm-shelf`, the phone store folder (A5). (b) The **GitHub shelf**
  (Q420/ainternet-shelf), the papers' transport (A13) — e.g. fourth edition §15 "absent from the Shelf".
  (c) The catalog as "**the deep shelf**" and its internal "**shelves**" — Common Core §5 (line 61), Scout desk
  (lines 363–370, 432, 492: "the Reddit shelves", "a quiet shelf is a fact"), Chain §3 ("The catalog stock is
  the deep shelf"). (d) The **bulletin shelf** = the bulletin pool (`BENS-COMPILED-SUGGESTIONS` line 166).
  Uses (c) and (d) are metaphorical in context and caused no load-bearing confusion in the passages read, but
  any bare instruction to "put it on the shelf" is ambiguous between (a) and (b) — the two real, different
  stores.
- **S3 — "bank" (three referents).** (a) The **story bank**, a catalog pool (A6/A10). (b) `reddit-bank.md`,
  the phone store's seeded copy of the Reddit bank, and the service-side `story-bank/` asset folder it ships
  from. (c) `~/workspace/night-service/bank/`, the legacy 2026-12-15 segment folder (A10) — no current paper
  means it, but the folder still stands on disk under the same name. Chain line 116 ("The master catalog and
  the bank stand keeper-side") means (a)/(b)'s source, not (c).
- **S4 — "master —" (four places, one prefix).** Master **buffer** (A2, playback holder), master **catalog**
  (A7, keeper-side), master **unit** (A9, `programme-queue.txt`), master **pool** (P1, phantom). The prefix
  invites exactly the merges Ben's 21:09 ruling forbids; fourth edition §5 (C5) is the only passage that
  actively separates two of them.
- **S5 — "register" (two files, plus a class that swaps the everyday word).** `told-register.txt` is the
  **Producer's Book**, not "the register"; `programme-told.txt` is the **Programme Register**. In code,
  `ProducersBook` reads the first and `DrawerRoom.Register` reads the second — correct files, but any bare
  reference to "the register" (e.g. scope §3.5's singular "The told register" for the family; Machinery H1's
  "the register lives in the app's private folder") is ambiguous between the two books and the family.

---

## C · MECHANISM AUDIT — what the current code actually does (syncfm911, read first-hand)

One line per mechanism the scope paper assigns to the phone, with file/method anchors. "The scope paper" below
is `SCOPE-FULL-LOOP-TEST-APP-2026-12-23.md` as corrected.

- **M1 · Render — EXISTS, but fused to writing; the scope's render-only path DOES NOT EXIST.**
  `Production.produce()` (`Production.java:142ff`) runs brief → Scout supply → Writer → inspection → render in
  one call, per hour; the render step (`Production.java:255–292`) calls `PhononRenderer.renderSection(...)`
  per section into `store.renderedDir(absHour)` and then runs `renderReview()` (completeness only:
  file present, ≥1000 bytes, `wavDurationMs ≥ 1000`). There is no code path that renders a pre-written stocked
  script without first writing it in the same call — scope §3.3's play-start render-only split is not in the tree.
- **M2 · Assemble / Mix — DOES NOT EXIST. THE MIXER GAP (verified first-hand).**
  `PhononRenderer.renderSection()` (`PhononRenderer.java:195–230`) synthesises each line via
  `PhononNative.speak(handle, text)`, concatenates the raw PCM parts with a fixed silence join —
  `JOIN_SAMPLES = RATE * 300 / 1000` (line 36), inserted as `new float[JOIN_SAMPLES]` between lines — and
  `writeWav()` (lines 232–275) writes them out with sample clamping only (`Math.max(-32768, Math.min(32767,
  …))`). A grep of the whole `syncfm911` tree (and `syncfm910`, `tools/`, `build_rebuild.py`) for
  bed / LUFS / loudness / gain / fade / duck / compressor / expander / limiter / ffmpeg / mix / tail / ride
  returns **no mixing machinery at all**: the only hits are Android audio-focus constants
  (`AUDIOFOCUS_GAIN`; `AUDIOFOCUS_LOSS_TRANSIENT_CAN_DUCK`, with `BlockPlayer.java:260`'s own comment "this
  build has no duck-volume machinery") and the carried track (`airport_lounge.mp3`, played by `BlockPlayer`
  as a separate item, never layered under speech). So: **no room bed, no level ride, no tail trimming or
  fades, no treble shelf, no loudness pass, no layering — in the app, none of scope §3.8's ear-ratified
  recipe (bed at dialogue −25 LU, tails at the last spoken word, −2 dB treble shelf, ≈−20 LUFS landing) is
  implemented anywhere in the tree.** All mixing to date is workshop-side, outside the app. This is a named
  decision for Ben; this audit proposes no resolution.
- **M3 · The writing trigger — EXISTS in the old form; the scope's trigger DOES NOT EXIST.**
  Current code: writing is triggered by **play and by the hour's turn**, for the full produce (writing
  included) — `BlockPlayer.startStation()` (`BlockPlayer.java:396–415`) requests the current hour and
  `now + 1` ("one chunk ahead, never more"); the same pair of requests stands at `onSequenceExhausted()`
  (lines 479–488) and `switchHour()` (lines 494–510). `Production.request()` (`Production.java:89–110`)
  dedupes and short-circuits if `rendered-chunks/<absHour>/block.txt` already stands. Scope §3.4's drafted
  mechanism — chain starts **with the app**, replenishes whenever **written-stock depth falls below five**,
  idles when full — has **no counterpart in code**: nothing counts written stock, nothing starts production
  at app start (`MainActivity.onCreate` constructs `Store`/`Production`/`BlockPlayer` and requests nothing),
  and play-start invokes the writing chain, which §3.3 forbids on the new path.
- **M4 · The rendered buffer — NO BUFFER EXISTS as a counted place; the held count is current + next, not
  playing + two ready.** There is no buffer object, depth counter or eviction-by-count in `Store` or
  `Production`: rendered blocks are simply per-hour folders under `rendered-chunks/`, production is capped at
  one chunk ahead (M3), and a played block's folder is deleted at its turn (`BlockPlayer.java:523`). The
  steady state the code can hold is therefore **one playing + at most one rendered ready** — one short of
  Ben's 19:49 ruling (scope §3.5: two rendered ready beside the one playing, three in hand), and the written
  buffer of five (§3.5) likewise has no code existence (no scripts are stored at all — see D2).
- **M5 · The lane cascade — EXISTS in the inherited four-lane form; the scope's widened registry DOES NOT
  EXIST in code.** `LaneClient.CALL`/`call()` (`LaneClient.java:47–60, 118–130`): a frozen cascade of four —
  NVIDIA `nvidia/nemotron-3-ultra-550b-a55b` → NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` → Groq
  `openai/gpt-oss-120b` → OpenRouter `nvidia/nemotron-3-ultra-550b-a55b:free` — 3200-token ceiling, keys
  parsed from the `embedded-keys.txt` asset for the labels `nvidia`/`groq`/`openrouter` only, unkeyed lanes
  skipped, `null` when every lane fails (no fake fallback). It is used for **both** the Writer call and the
  Producer-inspection call in `produce()`. Scope §3.4's ruled configuration — the twenty-entry village-app
  registry across five provider families (Cloudflare, Groq, NVIDIA, OpenRouter, Gemini) with Z.AI as a
  further connector — appears nowhere in the tree: no registry file is read, and Cloudflare/Gemini/Z.AI key
  labels are not even parsed.
- **M6 · The log window — DOES NOT EXIST.** There is no pressable window, panel, persisted log or stage list
  anywhere in `syncfm911`. The only live trace is the face's single **work line**: `Production.Listener
  .onProductionNote(...)` → `MainActivity` (line 168) → `BlockPlayer.onProductionNote()` (`BlockPlayer.java:
  386–390`, forwarded to `face.workLine(text)` only while playing or bridging) → `MainActivity.workLine()`
  (line 693). It carries one transient line at a time (the failure notes at `Production.java:146, 219, 239,
  286, 308, 319`), is not pressable, shows no stage entries, no honest counts and no buffer line, and
  **persists nothing** — none of scope §3.9's six contents and none of §6's read-back evidence exists in code.
  The nearest other surface, `SetupDrawer`'s card-04 register/diagnostics view, is a settings drawer, not the
  log window.

---

## D · WHAT COULD NOT BE DETERMINED

- **U1 — Whole block or material?** Ben's 21:10 model (LISTS 4528) says an unlistened block's **material**
  returns to the gallery to be picked again; the flow's recycling edge is labelled for the **written block**
  travelling with its age and kind; LISTS 4527's parenthetical still describes the master buffer as "where
  unlistened written blocks return, §3.5". W2's wording follows 4528 (material, to the gallery), but whether
  the returning unit is the block-as-written or its constituent material is not settled in the record read.
- **U2 — What, in code, the master buffer is.** No paper or code line maps the name onto a structure. The
  plausible candidates in the current tree are `rendered-chunks/` (what is loaded) + `programme-queue.txt`
  (what is queued), but naming either — or a new structure in the next build — is Ben's under the 21:08
  one-place-one-name principle. This audit does not assign it.
- **U3 — Whether `FLOW-REDRAWN-2026-12-23.html`/`.png` match the audited `.mmd`.** The redrawn HTML embeds its
  diagram as an image; equivalence with `PIPELINE-MERMAID-2026-12-22.mmd` was not text-verifiable in this
  audit. All flow findings cite the `.mmd` source.
- **U4 — Which pool holds YouTube links.** Carried open in Chain's named-open list (item 4) and scope §8
  (question 14); it bears on A6's pool map and on the slice's contents, and no audited text settles it.
- **U5 — News expiry (48 h vs the one-week pool lifetime)** is open in every body that touches it (scope §8
  Q2; fourth edition §21 item 10; Chain named-open 1). It changes how long recycled gallery material may
  stand, so W2's wording deliberately carries age/kind rather than a lifetime.
- **U6 — The final folder's contents are moving.** The folder changed during the audit window itself
  (timestamps 2026-12-24 03:30–03:36 UTC on the slot folders). W7's replacement wording was true at reading
  time; its durable correction is the inspection filename, not the count.

---

*End of audit. No file other than this report was written or edited. SYNC-FM-LISTS.md was read only; no edit
to the log is proposed (see W9).*
