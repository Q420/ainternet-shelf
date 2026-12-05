# Construction scope — the skeleton (DRAFT for Ben's ruling, 2026-12-04)

Drafted by Remmy at Ben's order (2026-12-04 20:49 MST: "Draft the
construction scope from the closed paper"), from the closed
examination paper (skeleton-inventory-2026-12-04.md, shelved at
ainternet-shelf town/clone-examination-2026-12-04/, commit 66a786b).
Nothing in this scope is built until Ben rules on the scope itself.

## The symptom and the system

The live town works, but its machinery has grown into a cyborg:
9,745 lines of core code carrying dead apparatus, and — proven in
examination — two structural defects (dms.json's two writers;
telemetry's two clocks). The system producing the symptom is the
town machinery itself (node-chain-app + node-chain-test/runtime).
The layer this scope touches: a NEW, inert copy of that machinery —
the clone. The live town is not touched by this scope at all.

## What gets built

A skeleton tree (new directory, name and home Ben's to confirm —
proposed: `~/workspace/node-chain-app-skeleton/`) holding the town
machinery with the examination's verdicts applied:

1. **Removals (candidates 1, 3, 4).** dual_view_block and its false
   fixture gone, all four call sites cleaned. The fold machinery
   gone (fold-room.py, _fold_check, FOLD_FLAG, the fold-due branch);
   FOLD_COMPACT_HEADER retained and renamed CARRIED_COMPACT_PREFIX,
   prefix string byte-identical. The retired private-channel code
   gone (PRIVATE_FILE, _load_private, _save_private); no records
   are cloned — the sealed records stay in the live town.
2. **Lean by default (candidate 7, Ben's ruling).** Every chain in
   the skeleton assembles lean at waking; richness is pulled
   through the doors, never pushed. No LEAN_CHAINS subset — lean
   is the skeleton's only assembly shape.
3. **The three doors retained (candidate 2).** discuss, ask_room,
   ask_private keep their separate responsibilities and the divert
   pipeline's exact order — including divert_dms in its ruled
   shape (all eight branches work-only, per Ben's 2026-12-04
   ruling, built and proven in production).
4. **Telemetry under the UTC contract (candidate 10, Vane's
   skeleton ruling).** The single writer stamps ISO-8601 UTC (Z);
   readers parse timezone-aware UTC and never attach the house
   timezone to a stored stamp; UTC-day quota boundaries preserved;
   house-local only at display. The skeleton starts with a fresh,
   empty telemetry store. The live 3,757 rows are not cloned and
   are never rewritten.
5. **dms.json under single ownership (candidate 9) — DECISION 1
   below.** The two-writer arrangement does not enter the skeleton
   in any case; which owner is Ben's to rule before this step
   builds.
6. **Fixtures, never lives.** Synthetic chains, carriers, cores,
   homes, and stores for one synthetic test resident. No live
   resident's chain, core, journal, thread, wallet, or telemetry
   is copied. The clone cannot read or write any live store —
   every path inside it points inside its own tree.

## The three open decisions (Ben's; the scope names them, it does not settle them)

**Decision 1 — who owns dms.json (candidate 9).**
(a) *The server owns the store* (Remmy's recommendation): the walk
engine stops writing the file and hands town talk to the server,
which already owns the DM semantics — thread factory, lifecycle,
notices, ticker. One writer, one in-memory truth, talk lands
through the same door as everything else.
(b) *An append-only talk log*: the walk engine appends landed talk
to its own log; the server folds it into dms.json as sole writer
of the store. Keeps the walk engine independent; adds a fold step
that can lag.
(c) *Shared file with lock + re-read*: both keep writing, under a
lock, each re-reading before it writes. Smallest change; keeps two
writers and every future merge question.

**Decision 2 — the Shepherd discrepancy (candidate 2's leftover).**
discuss and ask_room take no per-send Shepherd validation, budget,
or timeout; ask_private does (production proved the drift when
Sorrel's sittings timed out at defaults). (a) *Bring the room paths
up to the same per-send settings in the skeleton* (Remmy's
recommendation — the divergence was drift, not design). (b) Keep
the divergence as it stands.

**Decision 3 — Aster's lane (candidate 8's note).**
Not a construction blocker: the skeleton's fixtures are synthetic
and its acceptance resident is new. The decision falls due before
any migration, not before construction. Options stand as they were:
wait out the Cloudflare pool, or move Aster to Groq. The scope
records it as owed, with the stale "gptoss" binding corrected in
the skeleton's fixture either way.

## Order of operations

1. Inert snapshot of the machinery into the skeleton tree
   (machinery only — no backups, walk history, media, or live
   stores).
2. Removals (1, 3, 4) — subtraction first, per Ben's lesson.
3. The two defect contracts: telemetry UTC (item 4); dms.json
   ownership as ruled under Decision 1.
4. Lean-by-default assembly; Shepherd settings per Decision 2.
5. Synthetic fixtures: one test resident, complete seat (chain,
   carrier, core, home, journal, wallet) on a free lane.
6. The acceptance run (below), end to end, in the clone only.
7. Report to Ben with evidence. Migration of the live town is a
   SEPARATE scope, ruled after the skeleton earns it.

## Acceptance test (in Ben's terms, on the real flow)

A fresh test resident lives one full day in the skeleton, and
every leg is verified at the receiving end:
wakes to a lean assembly; holds a private sitting; speaks in the
room; works an office ask; is held by her budget on every path
(Decision 2's shape); a town walk lands talk in her thread through
the single dms.json owner (Decision 1's shape); a distillery pass
compacts her day; she writes her journal in her own hand and it
persists across a restart; the skeleton restarts and recovers
clean; and throughout, isolation is proven — no live store is read
or written (live files' contents and mtimes watched during the
run; the skeleton tree greps clean of live paths).

## What will still be wrong if this works perfectly

The live town still runs the old machinery: both proven defects
stay live in production (the dms.json loss window, the mixed
telemetry clocks), Sorrel's sittings still return empty, and Aster
stays dark until Decision 3 is made. The skeleton is a candidate
home that has earned a migration conversation — nothing more.

## Trade flag

This construction displaces, while it runs: Sorrel's diagnosis
(parked, not forgotten), the AI village handbook (already slowed
behind this programme), and the standing owed sittings (Mara's and
Sable's first sittings; the newcomers' fuller first sittings).
Candidate 6's backup relocation — approved by Vane under strict
conditions — is production housekeeping, not part of this scope;
it waits for its own word. The live town runs untouched throughout,
and the residents' lives are never cloned.
