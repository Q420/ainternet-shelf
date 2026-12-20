# sync fm 6.11 — TEMPLATE PROOF build report (2026-12-20)

Ben's order, his words (2026-12-20 00:04): "Alright see if
you can build it." — tapped as scoped 00:06 ("Build the
template proof as scoped"), under his gate of 00:03:
"Let's prove that this can work before we get it too
excited." Governing paper:
SYNC-FM-TEMPLATE-PROOF-SCOPE-2026-12-20.md (shelved at
Q420/ainternet-shelf sync-fm/ commit 153cd88c). Additional
requirement, Ben 00:07: "Make sure the dude behaves the
same and still has the same animated eyes and mouth."

**Built: `sync-fm-6.11.0.apk` — package
`ca.mrnight.syncfm46`, versionCode 39, versionName
6.11.0, 71,290,801 bytes, md5
`e43c0795526c971e83414ccba0e60c6c`, signer SHA-256
`497a1704232fe11a85c0963a85bbb2082e806d6f83ec0aa0d26fd1bf10cf97dd`
(the established Slice 0 signer, verified against the
finished APK). Ben's keys aboard as
assets/embedded-keys.txt (142 bytes; presence and size
only, never opened). Benches: 870 PASS / 0 FAIL.**

The proof's one question — can the template's face drive
the real station, on Ben's phone? — is now Ben's to
answer. Everything below is what was built to ask it.

## What shipped

**The face.** `assets/face.html` in a WebView: Ben's
standalone template
(`mockups/sync-fm-template-standalone.html`), generated
from it by `apk/manual/make_face_611.py` — never
hand-edited. Outside four regions the asset is the
template **byte for byte** (the masked diff, §Verification):
the script block, the dude's CSS block, the dude SVG,
and the sheet footer's left cell. The template's visual
layer — every element, class, style, layout line — is
otherwise untouched, including its fixed-size dial
(300px / 316px), which also carries Ben's fixed-dial
ruling of 2026-12-19 23:49 into the app.

**The bridge** (the only new machinery). Page→native,
`window.SyncFmBridge` (FaceBridge, a thin adapter in the
SetupDrawer's pattern; every call hops to the UI thread):
`playToggle`, `skip`, `getChannels`, `setChannelEnabled`,
`setBlend`, `openSetup`. Native→page, `window.SyncFmNative`
(the host's 200 ms ticker pushes changes only):
`nowSpeaking(headline, topicLabel, sourceTag)`,
`playState(playing)`, `speakingState(speaking)`,
`channelsState(json, activeCount)`, `blendState(pct)`.

- Dude tap: playing → the service's ACTION_STOP plus
  StationState.reset() — the native STOP button's own
  discipline, the power law's full teardown; paused →
  ACTION_TOGGLE (resume); stopped → foreground start.
  The face changes only when the engine pushes the new
  state back, never on the tap's own say-so. The header
  pill is the template's own LIVE/PAUSED flip, driven by
  the playState push (running && status != PAUSED — the
  native face's own reading).
- SKIP → ACTION_SKIP, as the dock has always sent it.
- CHANNELS: the sheet pulls the real channels when it
  opens (`getChannels`): the registry's strands in order
  — the built-in first, then the listener's topics as the
  store stands (16 today) — each with its box state read
  from the same "station" preferences the service reads
  its braid from. A toggle writes that same store; the
  service's next refresh lands it on the rotation and
  the discover pool. The button count is the real count
  of topics on, recomputed on every push.
- NOW SPEAKING: the real headline (StationState.headline),
  the real topic ("GENERAL NEWS" for the built-in, the
  topic's name upper-cased otherwise — the native face's
  own naming), and the source tag derived at push time
  from the playing topic's actual box state: MY PICK
  when on, DISCOVER when off.
- The blend's standing value persists in the station
  preferences (`blendPercent`, default 25 — the
  template's own resting position) and is restored into
  StationState at app start, so the dial opens where he
  left it.

**The blend seams** (the pipeline otherwise untouched).
`StationState.blendPercent` is the one new standing
value (reset() does not touch it — the dial's position
is the listener's, like the boxes). Blocks gains the
DISCOVER POOL — catalogue topics NOT toggled on, set by
refreshRotation whenever the boxes move — with
`offerDiscover` (their only door; `offer()` still
refuses them) and `productionDiscoverTarget` (their
scan). Two draws spend the blend: the FEED draws a
discover batch with probability = blend (at 0 never; at
100 always, while a discover block holds a story; a
discover feed does not move the picks' turn anchor and
does not spend a standing steer), and PRODUCTION draws
between the picks' target and a discover target with
the same probability, so discover blocks fill ahead of
the speaker instead of starving at a cold start (a lone
target is taken whole: blend 0 never names a discover
target). Scout's trend-understanding is NOT built —
proof-grade discover is the plain catalogue beyond the
picks, exactly as the paper scoped.

**The SETUP door** (the paper's one open item, built as
recommended). The sheet footer's left meta line is now
a SETUP button in the footer's own mono idiom; it
closes the sheet and opens the existing native SETUP
drawer over the face. The right meta line (voice)
stands untouched. The drawer is unchanged except its
build line (below): all four cards work, including the
file-access grant (the drawer's picker round-trips
through MainActivity.onActivityResult as before) — the
topics two-homes discipline depends on it and stands.

**The start discipline** (6.10.1, carried): HistoryWipe
.once and Topics.seedDefaults run in onCreate before the
WebView loads, so the sheet's first pull already finds
the listener's topics standing in the store. The
drawer's own calls stand as backstops. The native face
this replaces for the proof — RingView and the stops
row — stands in the tree, unbuilt into this face; the
pipeline classes (Scout, Producer, Writer, Phonon,
Shelf, Topics, Diag) are byte-identical to 6.10.2's.

## The script diff (the fidelity note's requirement)

The template's script layer could not be byte-identical:
its mock data source had to become the bridge. What
changed, section by section (the asset's script against
the standalone template's):

1. **State**: the mock `channels` array (6 invented
   channels), the mock `stories` array (8 invented
   stories), `currentStoryIndex`, and
   `getNextStoryIndex` are GONE. In their place:
   `const bridge = window.SyncFmBridge || null`, and
   state.isPlaying now starts false (the station starts
   OFF; the engine pushes the truth).
2. **Dial geometry, ticks, pointer and keyboard
   handling**: unchanged, function for function
   (renderTicks, describeArc, polarToCartesian,
   setBlendFromPointer, onPointerDown/Move/Up,
   updateDialUI) — except updateDialUI's last block,
   which derived the source tag from the mock story
   under the dial position; that derivation is deleted
   (the tag is the engine's fact now, riding the
   nowSpeaking push), and a `commitBlend()` stands
   beside it: pointer-up and keyboard steps commit the
   value through `bridge.setBlend`.
3. **Play/pause**: `updatePlayState` is the template's
   own body, unchanged — but it is now called by the
   playState push, not by the tap. The tap calls
   `bridge.playToggle()` and changes nothing locally.
4. **Skip**: the mock's internal rotation
   (`currentStoryIndex = getNextStoryIndex()` +
   renderStory) is replaced by `bridge.skip()`;
   renderStory itself is replaced by
   `renderNowSpeaking(headline, topicLabel, sourceTag)`,
   keeping the template's 160 ms fade and adding the
   story-start happy flash.
5. **Channels sheet**: `renderChannelToggles` keeps the
   template's row markup and change wiring; the change
   handler additionally calls
   `bridge.setChannelEnabled(id, on)`. `openSheet` first
   pulls the real list (`pullChannels()` →
   `bridge.getChannels()`). `updateChannelsCount` is
   unchanged. A `sheetOpen` flag guards the pushed list
   against re-rendering mid-toggle.
6. **New sections**: the dude animator (§The dude) and
   `window.SyncFmNative` (the five pushes), and the
   footer's SETUP wiring (`setupBtn` →
   `bridge.openSetup()` after closing the sheet).
7. **Init**: renderTicks / updateDialUI /
   updatePlayState / renderChannelToggles /
   updateChannelsCount stand in the template's order,
   with `pullChannels()` inserted before the first
   render so the sheet and the count open on real data.

## The dude (Ben's 00:07 requirement)

RingView's repertoire, read off the syncfm-6102 source
and ported into the asset's script on RingView's own
timings; the animator ticks at the app's own 90 ms.
The geometry is the template's, unchanged: the same
pause-bar eyes (rects byte-identical), the same smile
(the path's `d` and stroke untouched, now id `dudeSmile`
inside a `dudeMouth` group), the same 48-unit frame.

| RingView behaviour | Ported | How |
|---|---|---|
| Blink — eyes only, scaleY to 0.2 across ~300 ms, every 2400+rand·2600 ms, first at wake+1800 | YES | the animator's blink, on dudeEyes; the graft's CSS blink is superseded (inside the masked CSS region) — the motion is the app's own now, and the mouth is never in it, as in RingView |
| Glance — the WHOLE face drifts (0.05–0.0875 of the face), out 1.1 s easeInOut, hold to 2.0 s, back by 2.9 s, every +3800+rand·3400 ms, first at +3200 | YES | translateX on dudeFace, same phases and magnitudes (×48 units) |
| Talk — mouth rides the voice level (0.45 lerp), smile fades to alpha 38 while talking, open ellipse ry 0.8u→4.96u, talking threshold 1.4u, rest = the smile | YES, with one named stand-in | driven by the bridge's speakingState push (StationState.playing). The page has no measured voice level, so while speaking the animator synthesises a syllabic level (targets 0.06–0.34, ~18% rests, refreshed ~180 ms) and chases it with RingView's own 0.45 lerp and ×3.2 gain; the ellipse geometry maps RingView's units onto the template's smile (rx 6.9, cy 33.8, ry 1.1 rest → 6.4 open, threshold 1.9); the smile fades to 0.15 ≈ 38/255. The MOTION is the app's; the LEVEL is a stand-in |
| Happy — story-start flash, 950 ms sine envelope, eyes squash ×(1−0.45·env) and spread 2.2u | YES | fired on a headline change in the nowSpeaking push — the same event the native face fired it on; spread 2.93 template units (= 2.2u) |
| Wake pop — scale 0.6→1.08→1 over 550 ms as the face comes up | YES | fired on the playState push's rising edge |
| Hold-music mouth rest (never sings the hold music) | YES | the mouth moves only under speakingState; gathering/writing leaves him at the smile |

Not ported, by name: the disc, the lean needle, the
pause bars' second seat and every other part of
RingView's DRAWING — the template's own artwork is the
face (the paper's whole point), and the dude's drawn
body in the template is the eyes and the smile the port
animates. RingView's level FEED (the Phonon player's
measured RMS) is not ported either — no such feed
reaches a page; the synthesised syllabic level above is
its stand-in, and the speaking STATE that gates it is
the engine's real one.

## Channels without descriptions

The template carries description lines for five names;
those five are used (general, music, sicamous,
technology, science). The other eleven real topics get
an empty line rather than invented editorial copy:
**conspiracy, gaming, movies, artificial intelligence,
openai, anthropic, trump, space, ufos, archaeology,
paranormal**. Display names: "General" for the built-in;
each topic's own name with its first letter raised.

## Benches — 870 PASS / 0 FAIL

`bench-6.11-2026-12-20/` (output:
bench-output-6.11.txt). The 6.10.2 suite carried;
VoiceFetchLive compiled, not run (it spends network),
as ever.

- **BridgeBench (NEW, 57)**: the masked diff; the
  dude's geometry (both eye rects and the smile path
  exact, the talking ellipse in the mouth group); the
  behaviour hooks (blink/glance cadences, the 0.45
  lerp, the 950 ms grin, the 90 ms tick, the
  speaking→mouth wiring on both sides); the bridge's
  two-sided surface (6 calls out, 5 pushes in, the
  registration, JavaScript enabled); the SETUP door;
  the blend seams (standing value, offerDiscover, the
  feed draw, the writer's target, the pool refresh);
  the graft state (iconDude present, centerStatusText
  absent).
- **FaceliftBench (REWORKED §§2, 3, 6 — 32)**:
  §§1 and 4 stand as written (the drawer and the
  counters did not move). §2 pins STOP's new seat (the
  dude tap's routing, the reset beside it, the
  foreground start); §3 pins the categories' new seat
  (the sheet's thumb rows, the 46×26 track, the
  bridge write, the following count); §6 pins the
  identity below.
- **FaceFitBench (REWORKED whole — 11)**: the 6.10.2
  weighted dial it was born to pin was ruled against
  by Ben the same night (23:49, the fixed-dial
  ruling); it now pins the fixed template dial
  (300/316), the full-frame WebView, the weighted
  machinery's absence, and RingView's centred
  min-square standing undisturbed in the tree.
- **CornerBench (REWORKED whole — 11)**: the corner is
  gone with the native face; its law is pinned on the
  playState derivation (running + PAUSED, repainted
  on the ticker) and the source tag's derivation from
  the playing topic's actual box.
- **FreshStartBench (REWORKED, one pin — 17)**: the
  seed's neighbour is the face load now; the seed and
  wipe behaviour stands driven for real, as before.
- Everything else carries at its 6.10.2 counts
  (IconBench 22 among them: the launcher icon is
  6.10.2's, untouched).

## Verification (against the finished APK)

- Badging: `ca.mrnight.syncfm46`, versionCode 39,
  versionName 6.11.0, minSdk 26, targetSdk 36.
- Signer SHA-256
  `497a1704232fe11a85c0963a85bbb2082e806d6f83ec0aa0d26fd1bf10cf97dd`
  — the established signer.
- Size 71,290,801 bytes; md5
  `e43c0795526c971e83414ccba0e60c6c`.
- Keys aboard: assets/embedded-keys.txt, 142 bytes.
- The face asset was extracted from the finished APK,
  found byte-identical to the tree asset, and the
  masked diff re-run on the extracted copy: identical
  to the template outside the four masked regions.
- The build ran the hand pipeline whole (aapt2 →
  javac → d8 → zipalign → apksigner) with the UI
  guard satisfied (MainActivity, FaceBridge,
  SetupDrawer present).

## Identity, and deviations from the paper — by name

1. **The drawer's build line** reads "SF 6.11 ·
   TEMPLATE PROOF · BUILD 6.11.0 · VERSION 6.11.0":
   the paper's drawer label verbatim, plus the
   established build/version pair every build of this
   line carries there. The launcher label follows the
   line's pattern ("sync fm 6.11.0"); the paper's label
   lives in the drawer, as the paper's identity section
   places it.
2. **The talk level is synthesised** (see The dude):
   the motion is RingView's, the level is a stand-in,
   because no measured voice level reaches a page.
3. **Production draws on the blend too**, not only the
   feed: the paper's bridge text speaks of the stream's
   draw; with only a feed draw, discover blocks could
   never fill at a cold start and acceptance 3 would
   wait on stories that were never written. The seam is
   the least machinery that makes the slider steer the
   mix end to end, and it is pinned in BridgeBench §6.
4. **The graft's CSS blink is superseded** by the
   animator's blink (Ben's 00:07 port requirement):
   inside the masked dude-CSS region; the rendered
   behaviour — a blinking dude — is preserved and
   extended, never removed.
5. Nothing else. The template's visual layer outside
   the four masked regions is byte-identical; the
   pipeline is untouched outside the blend seams; the
   trade stands as the paper named it (the Technical
   Breakdown displaced again; Alex's findings parked
   under Ben's 23:20 ruling; 6.10.2 remains the working
   radio — this proof is a separate package and
   replaces nothing).

## Acceptance, mapped for Ben's phone

1. Install → the face that opens is the template (the
   masked diff is the bench-side proof; his eyes are
   the phone-side one).
2. Tap the dude → gather, write, SPEAK; NOW SPEAKING
   shows the real headline with its topic and tag.
3. Blend to 100 → DISCOVER tags enter over the next
   stories; to 0 → picks only. (At a cold start the
   first discover stories need one production cycle to
   exist; the draw favours them at 100 from the first
   cycle.)
4. CHANNELS → the real 16 topics with their real
   states; toggle one off → it leaves the rotation and
   the count follows; it joins the discover pool (at
   blend > 0 it can still visit as DISCOVER — that is
   the slider's meaning, not a leak).
5. Tap the dude → full stop; tap again → she starts.

## Shelf

- This report: Q420/ainternet-shelf `sync-fm/`
  (commit in the handoff).
- Build script `apk/manual/build_syncfm611.py`:
  shelved at `sync-fm/build_syncfm611.py` (commit in
  the handoff).
- The face generator `apk/manual/make_face_611.py`
  rides in the tree and the bench dir's record; the
  scope paper's build outcome is this report.
