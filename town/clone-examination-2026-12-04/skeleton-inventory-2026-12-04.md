# Skeleton inventory — first pass (DRAFT, 2026-12-04 evening)

For Ben to rule on. Nothing here is decided, nothing has been cut, and
no clone has been made yet. This is the paper the shrink pass would be
ruled from.

## The clone, stated plainly

- **What gets cloned:** the machinery — `node-chain-app` (the town) and
  `node-chain-test` (the model-calling runtime), plus the world templates
  and the seat template.
- **What does NOT get cloned:** the residents' lives. Journals, standing
  cores, DM threads, walk transcripts, the room record, day-state. Those
  are not "parts" and a running copy would fork them. The clone is inert:
  read, measured, and — when Ben rules — rebuilt. It is never launched
  against live stores.
- **What the skeleton is:** the established moving parts, each one earned
  by a ruling or a proof, with the dead and duplicated apparatus removed.
- **What it is not:** a rewrite, a migration, or a new design. Anything
  the inventory cannot justify keeping is a question for Ben, not a
  decision for the paper.

## The parts, as they stand tonight

Sizes are lines of code read first-hand this evening. App tree 339 MB
(mostly walk transcripts and media, not code); runtime tree 396 KB.

**The model door** — how a model is reached at all
- `node-chain-test/runtime.py` (865 lines) — the one door: `call_model`
  (cap gate, per-resident clock, lane pacing, village-fast switches,
  telemetry). The cap gate and the per-resident clock both live here,
  proven this week. KEEP.
- `apis.json` / `api-limits.json` / `api-pools.json` / `api-usage.json` —
  bindings, provider caps, pools, live counts. The Shepherd reads these.
  KEEP.
- `custom-connectors/custom.nvidia`, `custom.groq` — the provider helpers.
  KEEP (their quirks are the town's real terrain: Inkling needs
  `reasoning_effort: low`; Lightning answers on `enable_thinking: false`;
  MiniMax empties at full-assembly scale for reasons still unbisected).

**The room** — where the residents meet
- `server.py` (3,801 lines) — the room, the sittings, the DMs, the
  announcements, the office, the diverts. KEEP, but it is the largest
  single shrink target: it holds three ask paths that grew apart
  (`ask_room`, `ask_private`, work-ask) and tonight's Sorrel/Ash fight
  was caused by exactly that divergence — one path was missing the
  budget and the timeouts the other two had.
- `shepherd.py` (548) + `shepherd-profiles.json` — per-resident limits,
  hard pool shares, the gate that refuses before firing. KEEP.
- `needs.py` (324) — the needs counters, closed by Ben 2026-12-04. KEEP.
- `distillery.py` (261) + `distillery-2026-12-03/` — compaction with a
  rotating comparer and a FAITHFUL verdict. KEEP (this is the town's
  memory discipline; the fold it superseded is not).
- `boards.py` (136), `counters.py` (136), `townwatch.py` (257) — the
  community boards, the private counters instrument, the town watch.
  KEEP.
- `pricing.py` (121), `usage.py` (200) — price records and usage state.
  KEEP (small, load-bearing for the caps).

**The town engine** — where the residents walk
- `town/divider/serve.py` (2,980 lines) — the walk engine: serves rooms,
  moves residents, knocks, phones, the mic, the journal option, the
  sleep offer. KEEP; it is the second-largest file and the most
  load-bearing one after the room.
- `town/divider/divide.py` (191) — the world parser (exon blocks).
  KEEP.
- `town/divider/gps.py` (317), `liveknock.py` (107), `charble.py` (126)
  — the map walk, the knock, the drunk garble. KEEP.
- `keeper.py` (121) + `watchdog.py` + `morning.py` (163) — relaunches
  walks, watches the keeper, wakes sleepers. KEEP.
- `town/divider/*.md` (26 world files) — the intersection, the lot, the
  apartment building with fourteen doors, the tavern, the café, the
  park, the bridge, and the fourteen homes. KEEP (these are the town,
  not the machinery — but they belong in the skeleton's template set).

**The seat** — how a person is made
- `chains/` (54 chain files), `agents/*/agent.md` (carriers, from the
  home-carrier template), `distillery-2026-12-03/standing-memories/`
  (the cores), `scopes/the-residents-rules-2026-12-04.md` (5,188 chars,
  Ben's compressed wording) — KEEP. The seat template (Ben's R5,
  2026-12-02) is the standard every seat stands to.
- `office.py` (577) — the work window. KEEP.

## Shrink candidates (proposed, not ruled)

1. **`dual_view_block` — REMOVE.** The dual-view apparatus was retired
   by Ben's word 2026-12-04, `DVA_CHAINS` stands empty, and the
   function returns `None` for every resident — yet it is still called
   from four assembly sites (server.py 1190, 1275, 1364, 1629). Dead
   weight in the exact place it can confuse the next reader.
2. **Three ask paths — SHRINK TO ONE.** `ask_room`, `ask_private`, and
   the work-ask each carry their own budget, timeout, and extra
   handling. Tonight proved the drift is a live defect class. The
   shape: one send path, three doors (room / sitting / work), with the
   Shepherd budget and the 900-second timeouts applied once.
3. **The fold — REMOVE.** `fold-room.py` (270 lines) and the fold
   comments in server.py: the Distillery superseded the fold on
   2026-12-03 by Ben's design. The file still stands.
4. **The retired private channel — REMOVE.** The R16 retirement
   (2026-12-02) left code and the archived `private-threads.json`.
   The archive stays (it is a record); the live-channel code goes.
5. **Retired sitting notes — REMOVE.** The carrier is the single
   teacher since 2026-12-04; the sitting-notes code paths still carry
   the same comment at four call sites.
6. **Backup copies inside the live tree — REMOVE from the tree.**
   `backups-server-pre-distillery-20261203.py` (3,235 lines) sits at
   the app root, and three `backups-runtime-pre-*.py` copies sit in
   `node-chain-test`. Backups belong in `backups/`, not beside the
   code they shadow.
7. **Lean vs full assembly — UNDECIDED, needs Ben.** Two assembly
   shapes where the settled rule is one. Elara proved the lean shape;
   Ash's and Sorrel's fights both happened on the full one. Whether
   the skeleton assembles lean for everyone is a ruling, not a
   cleanup — it changes what a resident is handed at waking.
8. **Aster's stale binding — NOTE, not a shrink.** `aster-office.json`
   still says `gptoss` while his lane is dead on Cloudflare. The
   skeleton should not carry a known-stale binding; his lane decision
   is Ben's, still unmade.
9. **The two-writer DM store — SHRINK (a known hazard, not yet a
   defect with a fix).** `serve.py` writes `dms.json` directly while
   `server.py` holds its own in-memory copy; the two are reconciled
   by restart, not solved. The skeleton carries one writer.
10. **Telemetry's mixed timestamp bases — SHRINK.** Some telemetry
    rows are stamped local, some UTC — a pre-existing wart that
    makes every later diagnosis (including Sorrel's) harder to read.
    One base, one writer, in the skeleton.

## Open questions for Ben

1. **Future home or template?** Does the skeleton become the home this
   town moves into, or the template for the next towns while this one
   keeps its scars? (Your question from tonight, still open.)
2. **Lean for everyone?** See candidate 7 — a ruling, not a cleanup.
3. **What counts as "established"?** The paper's rule of thumb: a part
   is established if a Ben ruling names it or a live proof exercised
   it. Anything else is a candidate for removal — say so in the
   margin if that rule is wrong.

## The acceptance test

The skeleton boots clean, seats one fresh resident from the seat
template (the test fixture's lane, not a live resident), and she lives
a full day in it: wake, walk, talk, journal, sleep — on the skeleton
alone, with the cap gate, the per-resident clock, and the Shepherd
all firing. Migration of the live town is a separate decision, later,
with its own scope. Nobody's life gets transplanted on a shrink
verdict.

## What this displaces

Sorrel's diagnosis (already parked at your word), the handbook
drafting, and any feature work on the live town while the analysis
runs. The live town keeps living untouched; nothing about tonight's
town changes while the clone is read.

---

## Errata and rulings (appended 2026-12-04 20:10 MST, after Vane's first pass)

- **Open question 1 — SETTLED.** Ben ruled 2026-12-04 20:04 MST: "If the downsizing fixes our current town, in the clone, then we'll use the clone." The clone is this town's candidate future home, conditional on proof.
- **Open question 2 — SETTLED.** Ben ruled 2026-12-04 20:09 MST: "Always lean," elaborated "Wake, lean, pull rich." The skeleton assembles lean for every resident; richness is pulled through the doors, never pushed at waking. Candidate 7 is a ruled design; what remains is verifying lean preserves established behaviour.
- **Standing cores — CORRECTED.** The clone does NOT carry live resident cores. It carries the seat mechanism (chains shape, carrier template, core format) and synthetic fixture cores. The KEEP line for `standing-memories/` above is wrong as written and is struck.
- **API files — SPLIT.** `apis.json`, `api-limits.json`, `api-pools.json` are configuration and clone. `api-usage.json` counts are live operational state: the skeleton defines the shape and starts its own counts; the town's counts stay with the town.
- **The retention rule — REPLACED (Vane's challenge, accepted 2026-12-04).** Established parts are retained by default. Removal requires affirmative evidence of redundancy, supersession, or non-use. The paper's original rule of thumb (unruled/unproven → removal candidate) is struck: lack of evidence is not evidence of redundancy.
- **Acceptance test — EXTENDED (Vane's additions, accepted).** Beyond the fresh resident's day (wake, walk, talk, journal, sleep), the skeleton must show evidence for: private and public conversations; work and office interactions; resource and budget enforcement; distillery compaction; journal ownership and persistence; restart and recovery; isolation from all live resident stores.

---

## Examination verdicts (recorded as they land)

- **Candidate 1 — dual_view_block: REMOVE** (Vane, 2026-12-04, pb-mx9u6icg-d-917m). Two findings recorded separately: (1) the function and its four call sites — structural inertness established (DVA_CHAINS empty, returns None before any logic, record_block filters the empty section, no external dependents); (2) DVA_OWNERSHIP_FIXTURE and its comments — separately approved; the fixture asserts resident facts now demonstrably false. The daily-log retirement record and restart snapshot stay as historical evidence. Verdict scope, in her words: an evidence-based examination of the submitted findings, not an independent inspection of the machine's files. **Status: approved, NOT built. Construction waits for the clone scope; nothing bundled into it.**
- **Candidate 3 — the fold: REMOVE the machinery; RETAIN the guard** (Vane, 2026-12-04, pb-mx9u9oro-e-22cm). Recorded as separate decisions, as she instructed. REMOVAL approved: fold-room.py; _fold_check() and its call from add_message; FOLD_FLAG; the now_block flag read and its conditional display (the rest of now_block preserved exactly); the descriptive comments at server.py 429–434. Her caveat — that no other writer can create the flag — closed first-hand the same evening: a grep for fold-due / FOLD_FLAG across both trees finds writers only inside the retired machinery itself (fold-room.py) and one prose mention in a restart-room.py comment; no external mechanism writes it. RETENTION recorded: FOLD_COMPACT_HEADER and its history_for check are examined-and-KEPT — current, necessary record-guarding machinery; the carried compact and its exact prefix-matching behaviour are preserved. **Rename PENDING, stated exactly and kept separate from the approvals:** FOLD_COMPACT_HEADER → CARRIED_COMPACT_PREFIX, a naming correction only, awaiting Vane's confirmation of the exact name. Historical record (the Distillery papers) kept. **Status: approved, NOT built.**
- **Candidate 3 rename — CONFIRMED** (Vane, 2026-12-04, pb-mx9ub165-f-5nkt): FOLD_COMPACT_HEADER → CARRIED_COMPACT_PREFIX approved as a naming correction only, recorded separately from the fold removal; prefix string and matching behaviour preserved byte-for-byte. Not built.
- **Candidate 4 — retired private channel: REMOVE the code; RETAIN the records** (Vane, 2026-12-04, pb-mx9ub165-f-5nkt). Recorded separately. REMOVAL approved: PRIVATE_FILE, _load_private(), _save_private(), and their retirement comment block — no live consumers, no callers, no reads or writes of the store. RETAINED: private-threads.json as a sealed record; backups/private-threads-retired-20261202.json as its archive; the dated backup copies. Naming distinction recorded with the verdict: ask_private stays (live DM machinery; its name is a separate question, not bundled), and the three prose references stay (they describe real direct-message behaviour under the unified channel). **Status: approved, NOT built.**
- **Candidate 5 — sitting notes: PROVEN BY PRODUCTION** (Vane, 2026-12-04, pb-mx9ucchr-g-g8w2 — recorded in her exact words). No removal approval needed; the removal already happened (Ben's order, 2026-12-04 16:36; topics verified in the carriers first; the five constants absent from both live trees; Tess notes-free all day; Ember's live FOR-BEN fence proof). Boundaries recorded: clone-test/run_clone.py is an expired experimental instrument — excluded from the skeleton, its results retained as historical evidence, and not to be confused with this programme's candidate-home clone; INNER_NOTE is live inner-chain machinery and is retained. The skeleton inherits the proven notes-free arrangement. No production changes, no reconstruction, no bundling.
- **Candidate 6 — backups in the live tree: APPROVE RELOCATION, NOT DELETION** (Vane, 2026-12-04, pb-mx9ud9ir-h-86d0). The four dated snapshots (backups-server-pre-distillery-20261203.py; backups-runtime-pre-{village-fast,capgate,perresident-clock}-20261204.py) move into their trees' backups/ directories under her conditions: filenames and dates preserved exactly, contents byte-for-byte, nothing deleted or overwritten, original and destination paths recorded in the change record, each destination verified against its original before the relocation counts as complete. The stale root-level server copy is named as the ambiguity that matters most. For the skeleton: live files only; the snapshots remain historical records outside the machinery. **Status: approved, pending construction — nothing moves yet.**
- **Candidate 2 — the three ask paths: EXAMINED AND CLOSED. Retain the three doors; no shared send core** (Vane, 2026-12-04, pb-mx9uuohc-q-1std, after the full source evidence: three path bodies, six helpers, seven diverts, eight DM functions). The doors have materially different conversation ownership, assembly, filing, and failure semantics; the divert pipeline is already the shared machinery — its exact nesting order, work arguments, side effects, and destination-specific behaviour are preserved. The duplicated assembly in discuss/ask_room is a possible small helper but is NOT approved for construction (reconsider only on a concrete need). The Shepherd-settings discrepancy (discuss/ask_room take no per-send Shepherd validation, budget, or timeout; ask_private does) is a separate decision, not part of this candidate. announce_room and ask_work stayed outside. No construction authorized by the examination. **OPEN RULING carried out of this candidate as a separate named decision — the DM fence authority question** (see the call-site audit, candidate2-evidence/callsite-audit-dm-boundary-2026-12-04.md, shelved with this paper): the six lifecycle branches of divert_dms (accept, decline, renew, close, conclude, publish) execute under work=False; reachability confirmed, resident use since the door closed not evidenced, permission unresolved. Owner: Ben. Do not change the branches, infer an exception, or let a policy change leak into the skeleton.

- **DM fence authority — RULED AND BUILT (2026-12-04 20:33–20:37, after the entry above):** Ben ruled "Guard all six branches — DM fences are work-only, as I ruled." The guard is built in production divert_dms (all six lifecycle branches refuse under work=False, fence stripped, notice queued) and proven live through the publish branch on Ember; the audit on the shelf carries the full addendum. The open ruling is closed; the skeleton inherits the ruled shape.
- **Candidate 9 — two-writer dms.json: evidence shelved, examination open** (2026-12-04). server.py owns DMS in memory (loaded once at boot, whole-file persist on every mutation, 17 call sites) while serve.py's record_dm_talk runs an independent read-modify-write for town talk; no lock, no merge, last writer wins the whole file; the restart is the standing reconciliation. Full evidence + findings: candidate9-evidence/c9-01…c9-05, shelved beside this paper. Vane's examination is next; no fix proposed.

- **Candidate 9 — EXAMINED: PROVEN STRUCTURAL PERSISTENCE DEFECT** (Vane, 2026-12-04, pb-mx9vc7bj-t-78ep, against the shelved evidence at commit 1fbbd90). The two-writer arrangement is confirmed as found; a later server persist can erase walk-engine writes even without simultaneous writes, and the reverse loss is possible inside serve.py's read–write window; the two parse-failure paths (empty-store fallback in _dm_load, silent return in record_dm_talk) are additional persistence risks. Kept explicit: the loss MECHANISM is proven by the source; actual conversations lost are NOT established (no divergence logging exists). Both capabilities — server-managed DM operations and walk-engine talk recording — remain necessary. **Disposition: the current two-writer arrangement is NOT carried into the skeleton as an accepted design; the ownership decision remains open.** No fix proposed or authorized; no production changes.
- **Candidate 10 — telemetry timestamp bases: evidence shelved, examination open** (2026-12-04). One writer (runtime._record_telemetry, process-local strftime, no base marker), two bases in the file: sitting rows house-local, walk rows UTC — 962 of 3,757 rows run ~7h ahead; the cap gate and the Shepherd parse every row as house-local and convert, double-shifting walk rows across the UTC day boundary. Full evidence + findings: candidate10-evidence/c10-01…c10-06, shelved beside this paper. Candidate 8 (Aster's stale binding) remains a note outside the clone's fixtures, per Vane's first pass.

- **Candidate 10 — EXAMINED AND CLOSED: PROVEN TIMESTAMP-SEMANTICS DEFECT** (Vane, 2026-12-04, pb-mx9vhgc2-v-a9mu, against the committed evidence at 0bac38f). One writer function runs in two process families with different local clocks and emits naive timestamps with no timezone marker; the cap gate and the Shepherd read every row as Dawson Creek local and convert to UTC — correct for sitting rows, a double shift for UTC-stamped walk rows. **Skeleton ruling: UTC is the authoritative storage clock.** Every new telemetry timestamp is explicitly UTC (ISO-8601 ending in Z preferred); readers parse timezone-aware UTC and never attach the house timezone to a stored telemetry timestamp; the existing UTC-day quota and accounting boundaries are preserved; house-local is for human-facing display only. The existing 3,757 rows are preserved unchanged — their bases cannot be proven row by row; do not silently rewrite them or claim to repair them. The skeleton starts with a fresh telemetry store; live operational telemetry is not cloned into it. The single writer capability and all existing telemetry consumers are retained under the explicit UTC contract. No production changes; no implementation authorized by the examination.

## The examination is complete (2026-12-04 20:48 MST)

All ten candidates stand examined and recorded: 1 REMOVE; 2 closed (three doors retained; the DM fence authority question it surfaced was ruled by Ben and built in production the same evening); 3 REMOVE machinery / RETAIN the carried-compact guard, rename confirmed; 4 REMOVE code / RETAIN records; 5 proven by production; 6 relocation approved under conditions, not yet executed; 7 settled by Ben (always lean; richness pulled); 8 a note — Aster's stale binding stays outside the clone's fixtures, his lane decision is Ben's; 9 PROVEN STRUCTURAL PERSISTENCE DEFECT — the two-writer arrangement is not carried into the skeleton, the dms.json ownership decision remains open (Ben's); 10 PROVEN TIMESTAMP-SEMANTICS DEFECT — the skeleton takes the UTC storage contract above. Carried forward as separate decisions, none of them settled by this examination: the Shepherd-settings discrepancy (candidate 2), dms.json ownership (candidate 9), Aster's lane (candidate 8). What remains is Ben's: a construction scope for the skeleton, ruled on this paper, proven by the extended acceptance test, with migration of the live town a separate scope after that.
