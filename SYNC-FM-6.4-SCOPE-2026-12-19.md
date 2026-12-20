# SYNC FM 6.4 — SCOPE PAPER

**The start-boundary fix, and the topics owed from 6.2.**

Written by Remmy's hand, 2026-12-19. Scope read back to Ben
in chat and tapped by him 17:42–17:43 MST ("Tapped." /
"Let's try and stay on scope."). Base tree: syncfm-63
(6.3.0, package ca.mrnight.syncfm36). Nothing builds until
this paper is examined and tapped. Paper first, per the law.

Governing evidence: SYNC-FM-RESTART-INVESTIGATION-2026-12-19.md
(read-only, delivered 2026-12-19 17:20), and Ben's own words
for the defect and the principle:

- "I've never been able to stop the stream and start it
  again. It just stops everything."
- "When you press start it should be the exact same as
  starting it when you fresh install. Something is
  different when you retrigger the stream."

## §1 — What is wrong, in one paragraph

A start is not a fresh start. `shutdownEngine` advances the
engine epoch (PlaybackService.java:685 — the only
`ENGINE_EPOCH.advance()` call site in the tree); `startEngine`
never does. So the background fill that a stop leaves running
captures the post-shutdown epoch, and the stream started next
captures the SAME epoch: a fill thread caught in a network
read survives the 1200 ms bounded join (interrupts do not
reach it) and produces inside the new run as a current-epoch
ghost, sharing the one blocks machine, the carry, the Writer
and the run's bookkeeping. The halt it can arm is the all-dry
latch: when every unfilled rotation topic stands dry-marked
and the blocks stand empty, `writerLoop` waits on the change
latch and never calls `produceOne` again (:1734-1758) — and
no event a stalled, empty station can generate herself clears
a mark. One fruitless cycle per topic arms it; on a
one-topic rotation (topics unconfigured → GENERAL NEWS
alone) one cycle total. A fruitless cycle needs no lane
failure: an empty sweep marks dry too. Fresh installs escape
because no ghost shares their generation.

Conviction caveat, standing from the investigation: the
mechanism is complete and consistent with every observation;
the phone test that would have convicted it (a steer tap on
a stalled restart) is moot — Ben deleted both apps, and on a
one-topic rotation there was nothing to steer. The proof of
this fix is therefore the playground acceptance in §5, run
against the phenomenon itself, not a lesser proxy.

## §2 — Item 1: the start boundary

Three changes, one layer. Nothing else in the station is
touched.

**2.1 A start advances the epoch.** `startEngine` advances
`ENGINE_EPOCH` before capturing its generation, exactly as
`shutdownEngine` already does at the other boundary. Sameness
by construction: every start is a new generation, and the
epoch check that already acquits stale writer threads
(:2080-2084) acquits everything else from before the start
with it — fill threads included. This is the whole of the
"exact same as fresh install" requirement, stated as a
mechanism instead of a hope.

**2.2 The fill handoff is honest.** The fill a stop starts
keeps its behaviour (it is 5.3's stock-keeping, Ben's
reconciliation of 15:07 — not a defect). What changes is its
standing in the next run: once 2.1 holds, a fill thread that
survives the bounded join is stale by epoch the moment the
stream starts, and anything it produces is discarded by the
epoch discipline rather than shared into the new run.
Correctness no longer depends on the join succeeding. The
join, the interrupt, and the fill's self-ending at
full-or-dry are otherwise untouched.

**2.3 The latch can recover herself.** A dry mark becomes a
pause, not a sentence. Each mark carries the moment it was
laid; a mark older than the paper's bound (proposed: **ten
minutes**) no longer counts against its topic, and the
latched writer wait wakes on that bound to re-test the
rotation. Ten minutes is Remmy's number, flagged for Ben's
ruling like the 24-hour stock bound before it: feeds publish
on that order of cadence, and 4.0's phone proof showed the
station self-reviving as fresh items land — this gives the
latched state the same door the unlatched one already has.
No other clearing event changes: a landed offer, a steer, a
box toggle, a membership change and the store restore clear
marks exactly as they do today.

## §3 — Item 2: topics back (owed from the 6.2 order)

Named as what it is: the undelivered half of the bundle Ben
ordered 2026-12-19 16:24 ("Indicator, topics back, and the
32 voices") and tapped at 16:30. 6.2 shipped the diagnosis
(Topics is shelf-or-nothing: `Topics.load()` returns EMPTY
whenever `Shelf.shelfGranted()` is false, `seedDefaults()`
loads through the same gate, `store()` refuses ungranted
writes — Topics.java in the syncfm-63 tree) and no change;
on Ben's phone across 6.2 and 6.3 the header read "No topics
configured." A mechanism-level truth did not rescue a failed
outcome. This item delivers the outcome.

**3.1 Two homes, like every other module.** Topics gains the
discipline BlockStore, Prefs, the Producer and PhononVoice
already have: the shelf's `topics.txt` when file access is
granted; the app's private store when it is not. The live
home is the one in force. `store()` writes to the live home
instead of refusing. A fresh package, grant untouched, opens
with a working topics list.

**3.2 The seed applies to the live home.** `seedDefaults()`
seeds whichever home is live, so Ben's ten (music, sicamous,
technology, conspiracy, gaming, movies, artificial
intelligence, openai, anthropic, trump) stand in the row on
first open with no step of Ben's in the chain — the 6.2
paper's §5 acceptance, finally built instead of diagnosed.

**3.3 The grant takes over whole.** When the grant lands and
a shelf `topics.txt` exists, it becomes the source from that
load forward, merged without duplicates (the register-merge
discipline of 2.1: the shelf file is the fuller record; the
private list folds in, nothing stands twice). Ben's shelf
file already holds his ten intact — nothing is written over
it, nothing is deleted from either home.

## §4 — Out of scope, named

- The voice programme (closed, phone-proven 2026-12-19
  17:07), the corner indicator (closed), the voice fetch
  (closed). None is reopened by anything in this build.
- The NVIDIA lane's HTTP 400: an open question, parked.
  The drawer's traced call is evidence about the test call
  only (Ben's ruling, 17:13). This build does not touch
  the Writer's lanes, the diagnostic, or the reasoning
  fields.
- Bumpers, the programme sitting, the ranging Scout, the
  face-as-logo sheet: parked at Ben's word, untouched.
- No UI redesign. The drawer's topics list not refreshing
  on resume (named in the 6.2 report as an unfixed
  neighbour) is NOT in this scope; it is recorded here so
  it is not silently absorbed — Ben's word adds it or it
  waits.

## §5 — Acceptance (Ben's terms, the playground)

Venue: the playground, under the corrected protocol Ben
ruled 2026-12-19 17:37 — **a run counts only if the station
in it can write before the first play.** Keyless trials are
null and will not be offered as evidence.

1. Install the fresh build in the playground. Set the
   station up whole BEFORE first play: keys linked from
   Ben's own keys file (provided by his hand 2026-12-19
   17:42 — no new account, no minted key), file access
   granted, essentials down, a voice standing.
2. Topics standing with NO pilgrimage: Ben's ten in the row
   on first open — and, as the two-homes proof, they stand
   even with the grant withheld, from the private home.
3. Press play. Production writes BEFORE any stop/start is
   tested: stories written, HISTORY climbing. Setup first,
   phenomenon second — if she cannot write, the run is
   void and says so.
4. Stop, then start, **ten times**. After every start,
   production writes again — a story reaches the buffer
   and the speaker each time. Evidence per restart:
   screenshot + HISTORY count, reported as a table.
5. Only a build that passes 1–4 is offered to Ben's phone,
   as the final ear. Fresh package (syncfm37), version
   6.4.0, drawer tag SF 6.4, attachment labelled
   `sync-fm-6.4.apk` — the standing delivery rules, whole.

Venue precondition, named not buried: Appetize's free tier
(27 of 30 minutes left, ~3-minute sessions) structurally
cannot host step 1's setup. The tier decision is Ben's
spend call, his to make when he makes it; this paper does
not make it for him and the build does not wait on it —
the proof step does.

## §6 — Benches

The 607 of 6.3 carried whole, plus new benches pinning this
paper's claims, each failing against the 6.3 tree:

- **EpochAtStartBench** — startEngine's generation differs
  from the generation the preceding fill captured; a
  produce attempted at the fill's epoch after the start is
  refused.
- **LatchRecoveryBench** — an all-dry, empty station with
  marks older than the bound re-tests the rotation without
  any outside event; a mark inside the bound still holds.
- **TopicsTwoHomesBench** — ungranted: seed lands in the
  private home, the ten stand, store() persists; granted
  with a shelf file: the shelf list governs, the private
  names fold in, no duplicates; granted without one: the
  private list carries forward whole.

## §7 — The trade

This build displaces nothing in flight — everything else is
stopped or parked at Ben's word. What it delays, named per
the trade flag: the owed Technical Breakdown edition
(3.9 → 6.3) waits behind it, as do all parked sittings.
What it closes if it proves: the restart case, and the
topics debt from 6.2 — the two open charges against the
station as she stands.

## Amendment — 2026-12-19 17:50 MST, Ben's words

"Or how about this ship it to me with the keys already in
it."

The delivered build carries Ben's lane keys inside it,
taken from the keys file he uploaded for this purpose
(2026-12-19 17:42). Mechanism, smallest shape: the keys
file's content rides in the build as an embedded payload;
at first start, if no keys stand, the app runs the same
parse it already runs on a linked file and adopts the
result. Keys already standing are never overwritten by
the payload. Effect: the file-picker linking leg of the
setup pilgrimage is gone — a fresh install opens keyed.

Consequences, named: (1) §5's setup step 1 loses its
linking leg, in the playground and on Ben's phone alike.
(2) A keys-in APK is a FOR-BEN-ONLY file — never shared,
never posted, never the sellable build; the product line
ships without keys, customers bring their own. (3) Key
values never appear in the build report, the benches'
output, or any log — presence and lane pairing only, the
diagnostic's own discipline.

One bench joins §6: **EmbeddedKeysBench** — no keys
standing + payload present → both lanes keyed after
first start, paired by name; keys standing → payload
does not overwrite; payload absent → behaviour exactly
6.3's. Nothing else in §§2–3 changes.

## Amendment 2 — 2026-12-19 17:51 MST, Ben's words

"Same with the voices they can all be in there. I don't
need to tap it to download it maybe." — and the goal it
serves, in his words: "Then I can literally just open up
the app and press play I don't need to spend the first
two minutes setting it up."

All 32 roster voice files ride inside the build as
embedded payload (32 x 256,136 B = ~8.2 MB), adopted
into the voice store from the asset on pick — copy
replaces download; the pick is instant and offline.
The drawer's per-voice standing words follow the fact:
roster voices stand ready; there is no tap-to-download
state for them in this build line. The 6.3 fetch
machinery stays as the fallback if an asset is ever
missing; it simply never triggers while assets stand.

Folded in by Remmy as the completion of the stated
goal, named as hers and strikable on Ben's word: the
Phonon model essentials (65,307,225 B — config,
tokenizer, model.q8.gguf, default voice) ride inside
too, copied to the model folder at first start when
absent. Without them, "just press play" is not
literally true — a first-open download still stands
between Ben and the speaker. With them, nothing
downloads at all. The build grows to ~82 MB; that is
the whole cost, stated.

With Amendment 1 (keys in), §3 (topics in the live
home), and this amendment, the delivered station is
self-contained: install, open, press play. §5's
playground setup shrinks to install + play by the
same stroke.

One bench joins §6: **SelfContainedBench** — all 32
assets present, byte-exact sizes, names matching the
roster IDs; a pick with no network lands the voice
file in the store byte-identical to its asset; the
essentials stand in the model folder after first
start with no download attempted; Harper instant.
