# sync fm 6.12.1 — TWO FIXES — build report (2026-12-20)

Built to SYNC-FM-6.12.1-TWO-FIXES-SCOPE-2026-12-20.md
(Ben's order, 2026-12-20 00:55: "scope that with the
previous thing and let's apply it"; tapped as scoped
00:57; shelf commit 0300e6bc). Base: the 6.12.0 tree,
copied to syncfm-6121, never edited in place. The room
proof of the embed is Remmy's step after this report
(the paper's proof protocol) — this build is benched
and verified, not room-proven and not phone-proven.

## The APK

- `apk/builds/sync-fm-6.12.1.apk` — 71,294,897 bytes,
  md5 `fa62c4699c5c395d3a521d48fce1e3db`.
- Package `ca.mrnight.syncfm48`, versionCode 41,
  versionName 6.12.1, launcher label "sync fm 6.12.1"
  (aapt2 badging verified on the finished APK).
- Signer SHA-256
  `497a1704232fe11a85c0963a85bbb2082e806d6f83ec0aa0d26fd1bf10cf97dd`
  — the established signer, verified against the
  finished APK.
- Keys aboard as `assets/embedded-keys.txt`, 142
  bytes (presence/size only, never opened).
- The face asset extracted from the finished APK is
  byte-identical to the 6.12 asset (md5
  `b4b7e9df0e5b659f8151928bf421371e` both sides): the
  asset did not change in this build, per the brief.

## Benches — 979 PASS / 0 FAIL

bench-6.12.1-2026-12-20 (output:
bench-output-6.12.1.txt). The 6.12 suite (918)
carried, plus FixesBench (NEW, 61):

- FaceliftBench §6 REWORKED under its header:
  identity pins moved to SF 6.12.1 · TWO FIXES, the
  6.12.1 pair, airport_lounge_48.
- FreshStartBench REWORKED under its header: the
  seed-before-load pin reads the loadFace() call —
  the face load is loadDataWithBaseURL now.
- NegativeSpaceBench REWORKED under its header: the
  produceOne extraction's end marker is noteCycle —
  the strandEnabled method that bounded it is
  retired by Fix 1. The absence list is unchanged.
- BoxBench carries a header NOTE, no rework: the
  box fact moved into Topics' store; the braid seam
  it drives is unchanged.
- FixesBench pins, by section: §1 the records' pure
  seams (parse, serialize, the last-line rule, the
  built-in's name carrying a record) and the
  migration reading fact by fact (record > legacy >
  seed standing > untouched); §2 the classification
  and pool computation in one fixture (a vetoed
  topic, picked topics, untouched strands — the pool
  is exactly the untouched, the rotation exactly the
  picked, the vetoed in neither) with the braid
  composed through Scout.braidKeys as the service
  composes it; §3 the store through a FakeContext
  (veto persists to topic-boxes.txt and across a
  restart, un-veto restores pick standing, a cleared
  record returns a registered topic to its seed
  standing, the migration reads the legacy
  preferences and a record outranks them); §4 the
  block drop (dropStanding on both doors, the
  buffer's immunity, the setters' backstop); §5 the
  source pins for both fixes (below).

## Fix 1 — the veto mechanism as built

**Store shape.** Topics keeps the boxes in
`topic-boxes.txt`, in the same two homes as
topics.txt (the shelf's syncfm-shelf folder when the
grant stands, the app's private store when it does
not) and under the same discipline: the live home
governs, a granted load folds private-only records
in behind the shelf's, a granted store mirrors to
the private home, loads are stamp-cached. One line
per switched fact — `name<TAB>on` (PICKED),
`name<TAB>off` (VETOED); absence is UNTOUCHED. Only
the switched facts are recorded, so from this build
forward the box facts cross fresh-package installs
on the shelf home, as the topics do — the
preferences they replace never could.

**The reading (Topics.boxStateIn, the migration).**
Most specific fact decides: (1) a boxes record;
(2) a legacy `strandEnabled:<name>` preference still
standing — OFF is a veto, ON a pick; (3) a registered
topic with neither stands PICKED (his topics all
began ON at seed); (4) a strand never registered as
one of his topics, with neither, stands UNTOUCHED.
Topics.boxStates classifies a whole strand list
through this one reading; every consumer shares it.

**Consumers wired.**
- FaceBridge.setChannelEnabled → MainActivity.
  applyChannelEnabled → Topics.setBox (on = PICKED,
  off = VETOED). The host no longer writes the
  two-state preference.
- MainActivity.channelEnabled (the sheet's list, the
  active count, the NOW SPEAKING source tag) reads
  boxState == PICKED: an untouched strand's switch
  reads off (it is not a pick; discover may still
  draw it), a vetoed strand's reads off (it is out
  everywhere). The switch is the pick control; the
  off/off distinction lives in the store.
- PlaybackService.refreshRotation classifies once
  per refresh: the braid (currentBraidKeys) is the
  PICKED strands; the discover pool
  (blocks.setDiscoverPool(discover), the call shape
  BridgeBench pins) is the UNTOUCHED strands; a
  strand newly standing VETOED since the last
  refresh gets blocks.dropStanding(name) on that
  refresh — the veto's drop at the moment it lands
  on the machine — and the setters' neither-list
  discipline is the backstop (a vetoed key stands in
  neither list, so its block is set aside on the
  same refresh regardless). Production's two doors
  scan the rotation and the pool, so neither can
  name a vetoed topic; offer/offerDiscover refuse
  one outright.
- SetupDrawer's removal (card 03): a removed
  topic's box record is cleared through the same
  store (setBox UNTOUCHED) and its legacy preference
  key removed with it, so a same-name re-add starts
  clean by either witness.

**Blocks.dropStanding** removes the topic's standing
block (picks or discover side — one map) and spends
a steer directed at it. The buffer is untouched, per
the class's standing law (a story standing by is
never cut): a batch already fed plays out; nothing
standing is spoken for a vetoed topic again.

## Fix 2 — the referer mechanism as built

MainActivity.loadFace() reads `assets/face.html`
(the same bytes 6.12 shipped — verified identical in
the finished APK) and loads it with
`loadDataWithBaseURL("https://www.youtube.com/", html,
"text/html", "UTF-8", null)`. The bridge
registration (addJavascriptInterface, "SyncFmBridge")
stands in onCreate exactly where it stood, before
the load; the WebView settings are 6.12's two
additions, unmoved (DOM storage on, media playback
without gesture); every push, the videoState seam,
the YOUTUBE TEST card and the stop discipline are
untouched. Only the load moved.

## Deviations from the paper — by name

1. **The migration's witness does not reach Ben's
   phone.** The delivery rule is a fresh package per
   build, and SharedPreferences do not cross
   packages: the vetoes Ben set inside 6.12
   (syncfm47's preferences) cannot be read by
   syncfm48, so on his phone the migration reading
   resolves by the seed rule — his registered topics
   stand PICKED, exactly as they stood at 6.12's
   first open. The legacy witness speaks only on a
   same-package upgrade (and is benched there). This
   is the standing fresh-install behaviour every box
   state had through 6.12, not a loss this build
   introduces — and it is the last time it can
   happen: from 6.12.1 the facts live in
   topic-boxes.txt, which crosses installs on the
   shelf home.
2. **"general" stands UNTOUCHED at first run.** The
   paper's reading, applied to the shipped registry:
   the built-in was never registered as one of his
   topics and carries no witness on a fresh package,
   so it stands untouched — discover-eligible, not a
   pick, its sheet switch reading off — until Ben
   switches it on, which records it picked. Named
   here so the first listen holds no surprise: at
   blend 0 general would not play until switched on;
   at his standing 25 it interleaves as discovery.
   If Ben wants the built-in to stand picked by
   default, that is a one-line change to the reading
   — his call, not this build's.
3. **Card 03 has no toggles to wire.** The brief
   named the SETUP drawer's card-03 toggles as a
   second door onto the store; in the 6.12 base the
   card carries no toggles (its own copy says the
   switches are on the face) — its one box-state
   touch is the removal cleanup, which now writes
   the three-state fact as above. No toggles were
   invented for the drawer. Beside it, one line of
   card 03's copy was corrected to state the fixed
   semantics ("Off: it is out entirely — no
   rotation, no discovery — until you switch it
   back on"); the old line described the bug.
4. **The load's fallback.** If the asset read were
   to throw, loadFace falls back to 6.12's file-URL
   load — the face still opens, with the embed back
   at the refusal. The packaging makes the read
   infallible in practice (the asset is in the APK,
   verified above); the fallback is belt-and-braces
   and is named rather than silent.
5. Nothing else: five source files differ from the
   6.12 tree (Topics, Blocks, PlaybackService,
   MainActivity, SetupDrawer); the engine outside
   the two fixes, the face asset, and the video
   state's wiring are byte-for-byte 6.12.0's.

## Files

- Tree: `apk/syncfm-6121/` · Build script:
  `apk/manual/build_syncfm6121.py` · Benches:
  `bench-6.12.1-2026-12-20/` (output
  bench-output-6.12.1.txt rides in the tree).
- Shelf (Q420/ainternet-shelf, sync-fm/): this
  report and build_syncfm6121.py — commit hashes in
  the handoff.
