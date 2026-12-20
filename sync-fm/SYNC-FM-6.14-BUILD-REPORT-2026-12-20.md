# SYNC FM 6.14.0 · THE REDUCTION — BUILD REPORT

Built 2026-12-20, under Ben's ruling of 2026-12-20 03:54
(the two-build plan) and his "Go" of 03:55 on the scope
paper exactly as written (SYNC-FM-6.14-REDUCTION-SCOPE-
2026-12-20.md; both recommendation lines — items 4 and
7 — stand approved in it; he struck neither). Build 1
of two. Build 2 (the play road and the controls) was
not touched, anywhere.

Governing sentence, held: this build removes and
corrects; it adds nothing. On air the station behaves
exactly as 6.13.1 does, except the two named defects
stop happening.

## The delivery

- APK: `apk/builds/sync-fm-6.14.0.apk` — 71,303,089
  bytes, md5 `f1c6180a2bbb9e73032ede8bf6076943`.
- Package `ca.mrnight.syncfm53`, versionCode 46,
  versionName 6.14.0, launcher label "sync fm 6.14.0"
  (all read back from the APK by aapt2 dump badging).
- Signature verified (apksigner): the Night Service
  keystore certificate, as the line's builds carry.
- Drawer build line reads "SF 6.14 · THE REDUCTION ·
  BUILD 6.14.0 · VERSION 6.14.0" (SetupDrawer, pinned
  by FaceliftBench §6).
- Ben's keys rode inside as assets/embedded-keys.txt
  by the standing packaging method (142 bytes;
  presence and size only — never opened or printed).
- The face asset is byte-identical to 6.13.1's:
  face.html md5 `8e743505c4903741f04fe1529033b3c9`,
  verified in the new tree.
- Tree: `apk/syncfm-6140`, copied fresh from
  syncfm-6131 (6131 untouched). Build script:
  `apk/manual/build_syncfm6140.py`, on the 6131
  script's pattern.

## Line count

16,162 → **14,831** lines of Java (−1,331, −8.2%);
36 → 32 Java files. The whole tree compiles clean
(javac, JDK 17, android-36) with every retired name
unreferenced.

Per file, the movers: Numbers.java 267 → gone;
RingView.java 407 → gone; HistoryWipe.java 100 →
gone; Programme.java 95 → gone; PhononVoice.java
768 → 533 (−235); Blocks.java 849 → 726 (−123);
PlaybackService.java 3,613 → 3,461 (−152);
LaneDiagnostic.java 446 → 390 (−56, its parser copy);
SetupDrawer.java 1,879 → 1,867 (−12); MainActivity.java
860 → 857 (−3). Growth, each item-named below:
Writer.java 928 → 969 (+41 — item 5's writeBumper and
the unified parser door); ProgrammeRegister.java
119 → 185 (+66 — item 7's home discipline, mirrored
from Producer's); ProductionTrigger.java 100 → 108
(+8 — a kept-method note, §1 below); StationState.java
146 → 150 (+4 — the retirement note; the constant
itself is out).

## The items, one by one

**Item 1 — the dead core, out. Done.**
Numbers.java and RingView.java whole. The PhononVoice
download machinery: startDownload, runPool,
downloadBigFile, chunksFile, readChunks, writeChunks,
chunkProgress, the CHUNKS constant, and the dlPhase /
dlError fields are out (768 → 533). Grep-verified
before cutting: none of those names is referenced
anywhere in the production tree outside PhononVoice
itself. One re-point rode with the cut:
essentialsPresentBytes no longer adds a chunk-ledger
term for the model file — the `.part` measure now
serves every file, which is the equal measure (the
big-file download wrote its chunk data into the same
`.part` file).
The census tail cut: ProgrammeRegister.isLoaded (and
its `loaded` field), the ProgItem 3-arg
`video(id,title,seconds)` factory (production's only
call site uses the 8-arg form), Writer's unread
`lastLane` field.
The duplicated JSON parser pair is unified to one
copy: Writer.extractStringField is the general door
now (its arithmetic is the old pair's, made general);
LaneDiagnostic's private copy is deleted and its
callers read through Writer's (−56 lines there).

*Two corrections to the audits, settled by the code:*
- **downloadOne is LIVE and stays.** Auditors A and C
  both listed it among the dead download machinery.
  It is the read loop of downloadVoiceFile — the live
  per-voice fetch — and the `downloading` flag is its
  mutex and abort signal, read also by
  PhononVoices.fetch and SetupDrawer's readout. Both
  stand; VoiceFetchWireBench's pins on them stand and
  pass. The cut took only the machinery with no
  caller, as the paper's parenthesis ("no caller")
  scopes it.
- **awaitLeave stands, kept under doubt.**
  ProductionTrigger.awaitLeave has no production
  caller — all three auditors agreed, and the first
  pass of this build cut it on that ground, on a
  premise this report corrects: the cut assumed its
  only bench drive was one check in BlockBench. In
  fact TriggerBench is built on it — twelve checks,
  the whole bench — because awaitLeave is the leave
  record's only read door: the leave-cycle semantics
  of the LIVE storyLeft (leaves owe cycles, coalesce,
  are consumed) are proven through it and through
  nothing else. Auditor A filed it under QUESTION,
  and Auditor C's cut carried the precondition that
  driving benches be adjusted in the same pass — a
  precondition that cannot be met here without
  blinding a live function's only proof. It stands
  restored verbatim, with the keeping named in its
  javadoc, beside the other bench seams kept under
  the same rule (below). The suite's green run is
  the evidence both ways: with it cut, TriggerBench
  did not compile; restored, all twelve checks pass.

**Item 2 — HistoryWipe, out whole. Done.**
HistoryWipe.java deleted; its one call site
(MainActivity.onCreate) and its comment are out. The
re-arming wipe — its one-time flag in per-package
preferences, an attempt on the shelf's told-register
at every fresh package's first start — can no longer
fire. FreshStartBench's wipe sections retired with
it (below).

**Item 3 — the legacy Programme, out. Done.**
Programme.java deleted, and with it the programmes.txt
machinery (its only reader was Programme itself).
writerLoop's 45-second consultation is out whole:
the band block that read `Programme.current(this)`
and set the Writer's word band from it is gone; the
45-second cadence wrapper stands, carrying
refreshWriterLanes() as it did. The orphaned
`lastProgrammeName` field went with the block — its
only readers stood inside it. Every remaining
setWordBand call in the tree is a programme slot's
own band or the bumper's (grep-verified). Programme-
Schedule is the only schedule in the house.

**Item 4 — the steer apparatus, out. Done.**
applySteer and persistSteer (PlaybackService), the
steerTarget field and its start-of-run re-land, the
ACTION_DIAL arm of onStartCommand and the
ACTION_DIAL constant (StationState), Blocks.steerTo
and the directedKey with every branch that read it
(the directed pre-scan in productionTarget(Set),
feedKey's directed branch, feedBatch's directed
feeder branch, setRotation's and dropStanding's
directed resets). The item note rode: SetupDrawer's
card 03 loses the info block that promised the tap
("Tap a topic's stop on the face…") — the card
otherwise stays, and the face itself is untouched.
Comments that described the steer as live machinery
(refreshRotation's javadoc, the class header's
command account) were corrected in the same pass.
*The boundary, named:* the render-stamp weave the
steer once justified — steerStamp / controlSeq,
AudioItem.stamp, the stamp capture and stale-render
checks in the loops — STANDS, inert. It runs through
the segment data contract (Blocks entries, AudioItem,
both take paths); cutting it would be a refactor of
that contract, not a subtraction, and the paper names
only the apparatus above. With applySteer gone,
nothing moves the stamps mid-run and every stamp
check is a constant no-op: behaviour identical, and
ReductionBench pins the take's stamp-blindness
through BlockBench's standing checks.

**Item 5 — the bumper floor, corrected. Done.**
Writer.writeBumper is the bumper's own write door:
the standing brief head and the task, ONE cascade
call walked at the standing band's floor
(`Math.max(1, bandMin)` — the bumper's 6), the edges
guarded, no floor-retry, never padded — the
writeTelling precedent, as the paper directs.
produceBumper's two write sites (the write and the
repeat-avoidance rewrite) go through it. Through
6.13.1 both went through writeTask, whose fixed
40-word floor rejected every conforming bumper
(6–25 words) the lanes returned. Pinned by
ReductionBench §1: a scripted 12-word answer is
accepted at the band's floor in a single attempt,
and is not accepted at floor 40 — the defect shown
and closed.

**Item 6 — markTold, reordered. Done, per path:**
- *Free stream (produceOne):* the marking block stood
  above the offer; it now stands after the
  `blocks.offer` acceptance (after the refusal exit),
  before the segment label is set. A refused offer —
  block full, topic gone — returns with every story
  untold. The diagnostic's accounting needed no
  change: its LOST count reads `marked` on OFFER
  exits, which now carry zero by construction.
- *Programme news (produceNewsSlot):* both marks —
  the bulletin's story set and the story loop's
  single story — stood between the write and
  `inst.add`; both now stand after the add.
- *Programme story (produceStorySlot):*
  ProgrammeRegister.markPost stood at the write,
  before `inst.add`; it now stands after the add.
  The roundup's next pick still walks after the
  mark, in the same loop iteration order as before.
- *Programme video (produceVideoSlot):*
  ProgrammeRegister.markVideo stood at the pick,
  before any form was written; it now stands after
  `inst.add(ProgItem.video(...))`, before the return
  — when the item stands in the chunk, whichever
  form airs. Production is serial within the slot,
  so no other pick can interleave.
Each path's header comment now states the corrected
order. ReductionBench §2 pins the order in source on
all four paths and drives the refusal itself (a full
block refuses an offer).

**Item 7 — the programme register, shelved. Done.**
ProgrammeRegister takes the stream book's discipline
whole, mirrored from Producer's ShelfRegister rather
than invented: `init(Context)` stands the book on
the shelf's programme-told.txt when the shelf is
granted (Shelf.shelfGranted), the private files book
otherwise; when the grant first stands, the private
book is merged into the shelf book exactly once
(Producer's merge shape: adopt the lines not already
held, append them to the shelf book, delete the
private file). PlaybackService stands it with
`ProgrammeRegister.init(this)`. The bench seam
`init(File)` stands verbatim, and every other method
body is untouched — the marks still follow the
acceptance, now at item 6's order. Pinned by
ProgrammeBench §5 (re-aimed, below) and
ReductionBench §4.

## Kept under doubt — named, per the paper's rule

Where the auditors disagreed on a function's life,
the function was KEPT. The kept list: Blocks.
bufferEmpty; Blocks.productionTarget() (the no-arg
overload — also driven by BarePipelineBench);
ProgrammeRegister.toldPost / toldVideo / toldCount;
PhononVoices.urlFor; PhononVoices.groupOf;
Topics.addFeed / addFeedTo; Scout.strands;
PileCarry.size / key; Bumpers.Used.used / size;
PlaybackService.currentVoiceLevel; EngineEpoch.
current; ProductionTrigger.awaitLeave (§1 above).
Producer's token computation (Entry.tokens /
gistTokens) also stands: Auditor C read it SOUND —
it executes on every load — and the paper does not
name it; it is not a no-caller function. Producer.
convertLegacy and Topics.legacyBoxStanding stand as
live one-way migration seams, not named in the paper.
Kept as named bench seams, unanimous "no production
caller" but the suite's readouts for live machinery:
Blocks.playingKey, Blocks.turnKey(), Blocks.
bufferSize — BlockBench, OneStreamBench,
ProductionProgressionBench, BarePipelineBench and
FixesBench read the block machine through them;
cutting them blinds the proof instrument for ~30
lines.
NOT taken, outside the paper's letter, named so the
record shows they were seen: the auditors' other
duplicate pairs (the feedProgrammeSpeech / director's
inline feed overlap, the writeTask / writeSegment
prompt-assembly overlap, StationState's publish vs
setStatus / setTitle, Topics' store-mirror factoring).
The paper unifies the JSON parser pairs; the rest
wait for a paper of their own.

One identity constant moved with the package, as it
does every build: VideoLayer.ORIGIN now reads
https://ca.mrnight.syncfm53/ (the app's own origin,
hard-coded per build in the source; VideoLayerBench
§2's pin re-aimed to match, under its header).

## Benches

Before: **1114 PASS, 0 FAIL** (the 6.13.1 suite,
run unmodified against the 6131 tree, first-hand).
After: **1083 PASS, 0 FAIL** (the 6.14 suite against
the 6140 tree, first-hand). The change, plainly:
−61 retired, +30 new, net −31.

Retired with their subjects: NumbersBench (20
checks, item 1), SteerBench (22, item 4),
FreshStartBench's wipe sections (11, item 2),
BarePipelineBench's steer section (3, item 4),
FaceFitBench's ring pins (2, item 1 — the
-Dsyncfm.ring property retires with them),
VoiceFetchWireBench's startDownload section (2,
item 1), SelfContainedBench's essentials-door
ordering pin (1, item 1).
Re-aimed, count-neutral: OneStreamBench's applySteer
pin (reads its absence now, item 4); ProgrammeBench
§5 (the book's standing read off its count, isLoaded
retired) and §10 (the bumper pin reads
writer.writeBumper, item 5); DarkFormBench's
bare-factory check (builds its item through the
8-arg factory, item 1 census); FaceliftBench §6 and
VideoLayerBench §2 (the identity reworks, under
their headers).
New: ReductionBench, 30 checks — items 5 and 6
pinned as the acceptance names (a 12-word bumper
answer accepted by the bumper write; a refused offer
leaves the story untold — the order pinned on all
four paths and the refusal driven), the retirements'
absences pinned in code shape, item 7's home pinned.
TriggerBench stands whole (11 checks) on the
restored awaitLeave.

## Gaps, named plainly

- Nothing in this build was proven on a phone. The
  benches prove the tree; Ben's phone is the ear, as
  always. The 6.13.1 restart-test verdict and the
  rest of the open phone list are untouched by this
  build and still owed.
- The stamp weave stands inert (§Item 4): dead
  weight by design decision, not by oversight —
  its removal is a contract refactor for a future
  paper, if Ben wants it.
- The kept-under-doubt list (above) is deliberate
  residue: the functions the auditors split on,
  kept by the paper's own rule. A future reduction paper
  can name them again with the benches' evidence
  in hand.
- Battery behaviour is untouched, as scoped — the
  standing defect stands as it stood.
