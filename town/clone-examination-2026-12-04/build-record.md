# Skeleton build record (from the approved construction scope, 2026-12-04)

Scope: construction-scope-draft-2026-12-04.md (Ben's approval, 2026-12-04
20:51 MST, including Decision 1 = server owns dms.json, Decision 2 =
Shepherd parity for the room paths; Decision 3, Aster's lane, owed before
migration). Examination paper: skeleton-inventory-2026-12-04.md.
Shelf: ainternet-shelf town/clone-examination-2026-12-04/.

## Stage 1 — inert snapshot (2026-12-04 20:52–20:57 MST) — DONE

Copied the machinery from ~/workspace/node-chain-app and
~/workspace/node-chain-test into this tree, excluding: backups, all live
stores (telemetry.jsonl, dms.json, api-usage.json, day-state.json,
turn-clock.json, for-ben inboxes, walk-state, wallet ledger, keeper
state), walk history and logs, registers, and spent harnesses
(clone-test, chain-audit, personal-compaction-test, chunkomatic-build).
Then stripped resident lives and seat material from the copy, per the
paper's erratum (fixtures are synthetic; lives are never cloned):
agents/ (carriers, manifests), chains/ (all 54), the distillery
standing-memories cores, town/divider/home-*.md (all 14), the
pre-interviews, and the spent test dirs (book-test, compaction-test,
seated-exam-2026-12-01). The live tree keeps everything; nothing was
deleted there.

Result: 23 MB, 1,812 files — code, config (apis, limits, pools),
world fabric, scopes. Repoint list for stage 3 (absolute live paths
found in the copy): node-chain-test/runtime.py:46–49 (TELEMETRY_FILE,
USAGE_FILE, LIMITS_FILE, TURN_CLOCK_FILE) and
node-chain-app/watchdog.py:15 (APP). Everything else resolves
relative to its own tree (server.py:30, serve.py:55 insert the
sibling node-chain-test by path arithmetic).

## Stage 2 — removals (candidates 1, 3, 4) (2026-12-04 20:58–21:05 MST) — DONE

All cuts in this tree's server.py only; the live tree is untouched and
keeps the original code (the evidence trail). py_compile clean after
every cut; server.py 3,801 → 3,709 lines.

- Candidate 1: the dual-view block (comment header, DVA_CHAINS,
  DVA_OWNERSHIP_FIXTURE, dual_view_block — 70 lines) and its four
  ("The ledger", …) call-site tuples (discuss, ask_room,
  announce_room, ask_private) removed. Zero references remain.
  Behaviour preserved by construction: DVA_CHAINS was empty, the
  function returned None for every chain, and record_block drops
  falsy sections — assemblies are unchanged in effect.
- Candidate 3: the fold comment block, FOLD_THRESHOLD_TOKENS,
  FOLD_FLAG, _fold_check and its call in add_message, and the
  fold-due branch in now_block (plus its docstring clause) removed;
  fold-room.py deleted from this tree. RETAINED as ruled:
  FOLD_COMPACT_HEADER renamed CARRIED_COMPACT_PREFIX, prefix string
  byte-identical, its guard in history_for live under the new name.
- Candidate 4: PRIVATE_FILE, _load_private, _save_private removed
  (no callers existed). The three prose "private thread" mentions
  (now at 2256, 2865, 2893) remain, as ruled — under R16 they name
  the standing DM thread. The sealed private-threads.json was never
  in this tree (excluded at stage 1) and stays untouched live.

OBSERVATION (not acted on — Vane: do not broaden the cleanup):
backups-server-pre-distillery-20261203.py, the stray full server copy
candidate 6 covers, rode into this tree at stage 1 (it sits in the
app root, outside the backups/ exclusion). It still contains the
retired private-channel code. It is left exactly as it stands here
until candidate 6 is executed on Ben's word, which will settle both
trees.

## Stage 3 — the defect contracts (2026-12-04 21:06–21:25 MST) — DONE, with an incident

**Candidate 6, skeleton side (per Vane's stage-3 letter):** the four
stray backups were relocated inside this tree, byte-for-byte, names
preserved — backups-server-pre-distillery-20261203.py →
node-chain-app/backups/ (md5 verified identical to the live
original, which stays exactly where it was), and the three
backups-runtime-pre-*.py → node-chain-test/backups/. The retired
code inside them is historical evidence; nothing was edited.

**Telemetry (candidate 10 contract) — built and smoke-proven.**
runtime.py: the five absolute live paths (46–50) now resolve to
this tree's own node-chain-app via APP_DIR arithmetic (USAGE_LOCK
derives from USAGE_FILE); watchdog.py's APP likewise resolves to
its own directory. The writer stamps ISO-8601 UTC
(datetime.now(timezone.utc), “…Z”); the cap-gate share counter and
the Shepherd's _utc_day_rows parse the Z format as the UTC day
directly (no house-timezone conversion); morning.py's latest-stamp
parse uses the Z format. Inspected and deliberately left:
observed_at in the usage store (runtime.py:552, shepherd.py:174) —
a different store with one consistent local base on both its write
and read sides, used for elapsed time only; outside candidate 10's
telemetry ruling. Smoke proof: a scratch import of this tree's
runtime wrote a row stamped 2026-12-05T03:55:39Z into THIS tree's
telemetry.jsonl, and the Shepherd's UTC-day reader counted it; the
test row was then removed — the store stands fresh.

**dms.json ownership (candidate 9, Decision 1) — built.**
server.py gains dm_record_talk (serve.py's exact thread semantics,
factory shape, and reason strings, executed against the server's
in-memory DMS under LOCK, persisted by _dm_persist) behind a new
POST /api/dm-talk. serve.py's record_dm_talk no longer touches
dms.json at all: it POSTs the talk to the skeleton server
(TOWN_SERVER, 127.0.0.1:8792) and eases needs only on a "landed"
answer; unreachable or frozen, the talk stands in the walk
transcript alone, as before. The skeleton server and all its
machinery (restart-room, reset-room, morning, observatory) now
address port 8792 — zero 8791 references remain in the tree, so
the skeleton can never signal the live server's process. Both
files compile. The endpoint's live proof rides with the stage-6
acceptance run (a walk landing talk through the single owner),
because of the boot finding below.

**Boot finding (for stage 5):** the skeleton server does not boot
on an empty seat roster — it expects chains/ember-standing.json at
load. Fixtures must provide the synthetic seat AND whatever roster
config the boot path reads. No improvisation attempted; this is
stage 5's first task.

**Stage-1 correction (found at stage 3):** the stage-1 exclusion
list missed live stores sitting in the app root. Removed from this
tree: board.json, feeds.json, home-threads.json,
office-receipts.json, api-usage.json, office-threads.json,
private-threads.json (the sealed record — its home is the live
town), room-state.json, work-receipts.json, work-threads.json,
office-skill-pending.json, residents.json, room-names.json. The
tree now holds config only (apis, limits, pools, fonts,
master-scope, roles, shepherd-profiles, tools). Stage 5
synthesizes the roster files fresh.

**INCIDENT — file truncation, recovered.** During the first
stage-3 pass, an edit-tool write truncated this tree's server.py
at exactly 20,480 bytes (442 lines, ending mid-function). The
truncated file is preserved at
backups/server.py.truncated-20480-20261204. The live tree was
never touched (its server.py stands at 3,823 lines, mtime 20:34).
Recovery: re-copied the live baseline and redid stages 2 + 3B in
one assertion-checked script (every cut verified its target before
the single write), then verified the result whole — 3,784 lines /
184,559 bytes, compiles, zero dead references, dm_record_talk and
/api/dm-talk in place, port 8792 at both ends of the file. Lesson
recorded: for server.py-scale files, edits go through scripted
writes with post-write verification, not the edit tool.

## Stage 4 — lean-by-default + Shepherd parity (2026-12-04 21:26–21:32 MST) — DONE (built; behaviour proof rides with stage 6)

**Lean-by-default (Ben's ruling, 2026-12-04).** LEAN_CHAINS and
its five membership tests are gone from this tree's server.py.
The definition block now carries the ruling ("Wake, lean, pull
rich"); the four assembly tests stand as `lean = True` with the
ruling named on the line; the assembly log's variant is
unconditionally "lean". The full-assembly branches remain in the
file, unreachable by ruling — retained, not deleted, under the
retention rule; cutting them is a separate ruling if Ben wants it.

**Shepherd parity (Decision 2).** discuss, ask_room, and
announce_room now take the private path's per-send settings:
_shepherd_settings(chain, 2000) → max_tokens/extra, timeout=900,
and the four provider-timeout env values at 900. Refusal shapes
follow each path's established semantics: discuss labels the hold
in the record and the turn passes; ask_room and announce_room
compute the settings inside their existing fault-isolated try, so
a refusal lands as the labelled absence event and the other
residents still answer. Exactly three kind="chat" sends remain in
the file and all three carry the parity arguments.
FLAGGED for the examiner: announce_room is included under
Decision 2's "room paths" wording — it shares ask_room's loop,
gate, and drift exactly; striking it is a one-line change if the
decision is read narrower. ask_work already had the settings;
journal/inner/brief sends are not conversation paths and are
untouched.

**Behaviour, honestly:** this stage is compile- and
grep-verified only. The live behaviour proof is stage 6's
acceptance run, which already names it: a lean wake measured on
the fixture resident's first assembly, and budget enforcement
observed on every path (private, room, discuss, announce). No
behaviour is claimed from a clean compile.

**Vane's two visibility points (stage-3 letter), confirmed in
this record:** (1) the stage-1 exclusion miss stands recorded
above with all thirteen stores named — a corrected snapshot
defect, confirmed removed: this tree's app root now holds config
files only (apis, api-limits, api-pools, fonts, master-scope,
roles, shepherd-profiles, tools). (2) The boot dependency stands
recorded above (chains/ember-standing.json expected at load);
stage 5 will record the exact dependency chain and the synthetic
roster that satisfies it, and stage 6 must still prove the DM
endpoint against the running skeleton. The observed_at note
(single local base, elapsed-time only, outside the telemetry
ruling) stands in the stage-3 entry.

## Stage 5 — synthetic fixtures (2026-12-04 21:33–21:47 MST) — DONE

**The exact boot dependency (Vane's visibility point):**
server.py:226 loads RESIDENTS from residents.json; at boot
(≈line 395) it resolve_chain()s every listed chain_file, then
reads STANDING_FILES / OFFICE_FILES / FEED_CHAINS and the
room-names.json override. The stage-3 boot failure named
chains/ember-standing.json because the copied roster named the
live residents whose chain files the skeleton does not hold.
The skeleton's roster is now synthetic only.

**The synthetic seat — Fable, test-chain-F**, built on the seat
template from Mara's proven pair (live files read, never
written): chains/fable-standing.json + fable-office.json
(binding "fixture-fable" — a clone of the proven free "nemotron"
binding, NVIDIA nemotron-3-nano-omni; the runtime's village-fast
extras key on provider::model, so her lane inherits the proven
switches), agents/fable/agent.md (carrier cloned from Mara's,
identity hers alone — the bracket examples name Fable and an
invented "Pell"; no live resident is named in her seat),
distillery standing core fable.md (fixture prose, written for
the test: Fable the lamplighter), town/divider/home-fable.md
(four sections, EXON shape), journals/test-chain-F.jsonl
(empty, hers alone), residents.json + room-names.json naming
only test-chain-F, a "fable" Shepherd profile (standard 10,000
work budget, NVIDIA pool), and the roster maps extended
(STANDING_FILES, OFFICE_FILES, FEED_CHAINS, needs
ROLLOUT_CHAINS, serve WALKERS + DOORS, runtime
RESIDENT_CHAINS). Her identity, journal, and records exist only
inside this tree.

**Hallway correction (found by the town-closure check):** the
copied apartment-building.md carried fourteen live doors
pointing at home files the skeleton does not hold, so the
skeleton town could not close. The skeleton's hallway now
carries Fable's door only (header comment rewritten to say so);
the fourteen-door hallway remains the live town's, untouched.
After the trim, the town-closure walk — serve.py's own
load-and-follow — closes cleanly: 8 worlds, home-fable
reachable, every cross-world choice resolved.

**Boot proof:** the skeleton server booted on 8792;
/api/agents showed exactly one agent (test-chain-F, Fable,
fixture-fable, READY) and /api/room answered with a fresh room.
The server was then stopped (PID-verified; the live server on
8791 answered throughout and was never signalled). Stage 6 runs
the full acceptance from this standing start.

## Remaining stages

6. The extended acceptance run.
4. Lean-by-default assembly; Shepherd parity (Decision 2).
5. Synthetic fixtures: one test resident, full seat, free lane.
6. The extended acceptance run, isolation watched throughout.
7. Report to Ben. Migration is a separate scope.

## Stage 6 — the extended acceptance run (2026-12-04 21:08–21:48 MST)

Full record: ACCEPTANCE-2026-12-04.md in this directory. The
skeleton server ran on 8792 throughout and is stopped now; the
live server on 8791 was never touched. Headline results:

- PASSED: lean wake (11,286 chars against ~31–35k full);
  telemetry UTC contract live (Z stamps in the skeleton's own
  store); room conversation; discuss; announce (on retry with
  the form note carried in it); office ask; the standing
  thread end-to-end (proposal → sitting refused by the 20:37
  work-only guard with its notice queued, delivered, and
  cleared → office acceptance on the exact fence → two-way
  recording); journal in her own hand (533 bytes, personal
  chapter); Shepherd parity + refusal battery on all four
  paths (hard_ceiling lever; no model call made on any
  refused path; each path's established refusal shape);
  the /api/dm-talk single-ownership handoff (thread 2 written
  by the server alone); a ten-step town walk with transcript;
  restart/recovery (room record, both threads, journal all
  restored); isolation (live room-state/board byte-identical;
  live dms/telemetry changes are the live town's own traffic;
  every crossing channel closed and verified).
- UNTESTED, for stated fixture reasons: the 900 s timeout as
  a live event; an in-walk resident-to-resident talk (one-
  resident fixture); a distillery increment (record too young
  to spill; no drafter chain seated). The distillery pass
  itself executed clean ("nothing pending").
- Fixture defects caught by the run and fixed in place:
  (a) runtime.py's second path family — POOLS_FILE (line 76)
  and the APP_DIR rebinding (line 77) deriving PROFILES_FILE,
  ROOM_NAMES_FILE, APIS_FILE, CHAINS_DIR — all pointed at the
  LIVE tree; the examination's repoint list had named only
  lines 46–49. All now skeleton-relative, import-verified;
  the stage-3 record stands corrected by this entry.
  (b) Fable's Shepherd profile written at the top level of
  shepherd-profiles.json instead of under "residents" — the
  Shepherd did not know her until moved; sends before the fix
  ran at the bare base budget. (c) serve.py WALKERS trimmed
  from the live fourteen to the fixture resident (a walk
  builds its people from the walkers' cores; the skeleton
  holds one) — the trim's first edit broke the dict and was
  repaired in the same sitting. (d) town/walks and
  town/walk-logs directories created (the walk's transcript
  write needs them).
- The fixture model's fence dialect (ASCII brackets,
  decorated fences, whole replies in THOUGHT fences) was the
  run's only unreliable element — the machinery handled every
  instance as designed. Not a skeleton defect.
- One preserved production behaviour named by the battery:
  ask_private records the sender's words before its settings
  check, so a settings-refused sitting leaves the question
  standing unanswered in the thread; the earlier gate_refusal
  is the layer that records nothing. Production's semantics,
  cloned faithfully.

Stage 6 is COMPLETE. Remaining: stage 7, the report to Ben.
Migration of the live town is a separate scope, ruled after
the skeleton earns it; Decision 3 (Aster's lane) is due
before migration, not before this report.

## The three-resident watch (Ben's tap, 2026-12-05 00:15 MST)

Ben ruled: three NEW people join Fable in the copy, and we
watch first. Seated 2026-12-05 ~06:00 on the stage-5 pattern
(one seat, one provisioning record, one verified result):

- Bram (test-chain-K, fixture-bram = minimax-m3.1-flash) —
  the night baker at the café. Spoke first try, in voice.
- Tova (test-chain-N, fixture-tova = nemotron-3.5-lightning)
  — the gardener of the park.
- Corin (test-chain-P, fixture-corin = step-5-preview) —
  the ferryman and keeper of the bridge.

Each seat: standing + office chain pair cloned from Fable's
proven pair, carrier cloned with identity rewritten (the
recall example names a real co-resident), a standing core in
their own words, an EXON home, an empty journal, a Shepherd
profile UNDER "residents" (the stage-6 lesson applied),
roster maps extended (server STANDING/OFFICE/FEED, needs
ROLLOUT, runtime RESIDENT_CHAINS, serve WALKERS + DOORS),
and a door each in the hallway (four occupied units).

Verified at the receiving end: /api/agents shows all four
READY; the welcome ask's reply fields came back empty for
Tova and Corin, but the room record holds their words —
both introduced themselves in voice, and Corin answered
Tova directly ("I'm still learning what it means to be the
ferryman myself") — resident-to-resident conversation in
the skeleton room on their first morning. Their answers
arrive as room posts rather than reply fields, the same
routing Fable showed at stage 6.

The watch: the skeleton's own keeper launched 06:09 (its
tree-relative copy — it walks the skeleton's four and no
one else's) and relaunched all four walks where they stand.
The skeleton server runs on 8792. The live town is
untouched; the four share the NVIDIA request pool with it,
as the trade flag named. Watch questions, in order: do
resident-to-resident talks land in threads through the
single dms.json owner (stage 6's untested item); do threads
form between them; does the room hold four voices without
the record fraying; what do their journals say.
