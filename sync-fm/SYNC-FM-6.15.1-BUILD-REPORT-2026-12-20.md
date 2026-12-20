# SYNC FM 6.15.1 · THE PLAY ROAD, RE-BASED — BUILD REPORT

Built 2026-12-20 by the builder, on the scope paper
`SYNC-FM-6.15.1-REBASE-SCOPE-2026-12-20.md` (shelved to
Q420/ainternet-shelf, commit `d6db4501`, read-back
verified) — Ben's revert ruling of 12:40 and his tap
of 12:41: "Re-base on 6.14, and add the loading
indicator too."

**Governing sentence, honoured:** nothing from the
6.15.0 tree was carried over. The 6150 tree was read
as evidence only (its diffs against the base, its
bench, its report). Every change below was re-derived
on the 6.14 base, in the base's idiom, and the base's
working machinery was never replaced — only added
to, or styled. The 6140 and 6150 trees are untouched
by this build (verified: the finished 6151 tree
differs from 6140 in exactly the eleven files named
below, and in no other file).

## The deliverable

- APK: `apk/builds/sync-fm-6.15.1.apk`
- Bytes: **71,307,185**
- MD5: **`5298f31e9c8f02eab064beb3e2731974`**
- Badging, read back from the built APK: package
  `ca.mrnight.syncfm55`, versionCode **48**,
  versionName **6.15.1**, label **"sync fm 6.15.1"**,
  minSdk 26, targetSdk 36.
- Signature verified against the standing keystore
  (signer SHA-256 `497a1704…7dd`, the Night Service
  certificate every build in this line carries).
- Payload: 36 self-contained assets, 73,247,441
  bytes; the embedded keys ride as
  `assets/embedded-keys.txt`, **142 bytes** (presence
  and size only — never opened, copied, or printed).
  A for-Ben-only build, as every keys-in build is.

## The tree

`apk/syncfm-6140` copied whole to `apk/syncfm-6151`.

| | 6140 base | 6151 |
|---|---|---|
| Java files | 32 | 32 |
| Java lines | 14,831 | 15,782 |
| Face asset | 2,301 lines | 2,509 lines |

Files changed (eleven, all of them the build's own):
PlaybackService (3,461 → 4,146), MainActivity
(857 → 967), SetupDrawer (1,867 → 1,861 — smaller:
card 06's removal outweighs the styling notes),
FaceBridge (133 → 172), StationState (150 → 195),
ProgrammeSwitch (46 → 58), Blocks (726 → 764),
Scout (876 → 890), Writer (969 → 983), VideoLayer
(151 → 151, the origin string alone), and
`assets/face.html`.

## Items against the paper

1. **The front wait.** The speaker's door
   (`nextSpeechText`) refuses the take while the
   wait stands: programme mode waits for the current
   hour's chunk instance to stand `complete`; the
   free stream waits for a full block in the rotation
   (`Blocks.hasFullBlock`, discover pool excluded —
   the feed may never draw it). The latch, once open,
   stays open for the run. The director's structural
   half stands too: at a chunk's head it feeds
   nothing until the chunk completes. Production
   holds the lead from there by the standing
   disciplines (one chunk ahead; the target scan).
2. **The bed stands down.** A new permission,
   `bedPermitted()`, beside a byte-untouched
   `musicWanted()` (the First Notes pin stands on the
   same body): never under a standing programme
   video; permitted through the front wait and under
   a programme music slot's own measure; past the
   wait, only a genuine dry spell (render loop
   parked, audio slot empty). The ticker and the
   tick read the conjunction. The fade is quick:
   in 0.10 a tick, out 0.25. The track's cache copy
   is split out of the player's build
   (`musicAssetFile` / `ensureMusicAsset`) and warmed
   on a worker thread at engine start, so the copy
   is never the start's own stall; the cache name is
   `airport_lounge_55.mp3`.
3. **A real pause.** The host's `togglePlay` sends
   the engine's TOGGLE in every running state and
   starts the service when stopped — nothing in the
   host routes a playing tap to STOP any more. In
   the face, the tap handler carries **no state
   swallow**: the 6.15.0 build's
   `if (state.phase === 'loading') return;` — the
   line that ate Ben's pause over the front-wait bed
   — stands absent, and PlayRoadBench §7 pins its
   absence by name. Stopping whole is
   `MainActivity.stopStation()` behind
   `FaceBridge.stopStation()`, wired to the face's
   own STOP button.
4. **Skip tells the truth.** `decideSkip` (pure,
   driven whole by the bench): stopped → none; a
   programme video standing → cut, even paused (it
   is seen, not an unheard segment); paused without
   a video → none, ever; sounding speech or a music
   measure → cut; otherwise → mark. Marks spend
   themselves on real segments only (`AudioItem.real`
   — the breath and the bridge line are not real) at
   three points: the take, the render's far side,
   the player's door.
5. **Programme default, live toggle.**
   `ProgrammeSwitch` defaults ON — a fresh install
   wakes in programme mode. The face toggle writes
   the standing choice at the tap (switch +
   `StationState.programmeMode` together) and, on a
   running station, sends `ACTION_MODE`; the service
   records it pending and lands it at the speaker's
   next take — the sounding segment finishes first.
   The landing moves the control and steer sequences,
   clears the audio slot, re-arms the front wait,
   bumps the production generations (the old mode's
   loops exit at their heads) and starts the new
   mode's loops on the run's own epoch. A flip back
   before the boundary cancels the pending switch.
   Card 06 is retired whole (below).
6. **The dial stands down in programme mode**,
   labelled by the drawing's own note ("BLEND
   STEERS THE FREE STREAM"), in the conversion.
7. **The face** is the Stage 0 drawing converted
   mechanically: the mode toggle, the separate
   stop, the stood-down dial, the loading state.
   BridgeBench §1's masked diff against the template
   passes byte for byte outside the masks — the
   conversion's exact shape is the drawing's,
   including its banner comments, which stand in the
   template's own words (see the keeps, below).
8. **The setup drawer: his design as styling.**
   `SetupDrawer`'s section machinery — `addSection`,
   the view builders, the layout parameters — is the
   6140 code, untouched. What changed: the tokens
   (his palette: panel #0a090d, card #121018,
   elevated #191622, button #1c1826, pick #27203d,
   the lavender family, the lavender-14% hairline);
   the type (header title 15sp mono at 0.2 spacing,
   card titles 12sp at 0.2, subheads in his lavender
   rendered uppercase at the render — call sites keep
   their words — notes at 12.5sp, action buttons
   11sp at 0.16); the radii (cards 20, fields /
   buttons / status / diagnostics 12, DONE a pill);
   the header and DONE pill in his shape; his intro
   verbatim ("…Open a section to review or change
   its settings."); his chevrons (▾ / ▴) in the
   fold's paint; the content's side padding at his
   22; and the card set — **card 06 removed whole**
   (its `addSection` call, its body, its fields,
   every reference; grep-verified none remain).
   Card 04's register and diagnostics keep their
   6140 construction and layout exactly — same
   views, same refresh, same parameters — wearing
   his diagnostics tokens (#0d0b12 ground, radius
   12, padding 14/12, 10.5sp mono at 1.7 spacing).
   Their working rendering is Ben's phone's to
   prove, as the paper's acceptance has it.
9. **The loading indicator.** While the station
   works without speaking, the face's standing
   status line speaks the work: `PlaybackService.
   workWords` composes the line from the engine's
   named state — a missing key naming itself first
   ("The Writer needs a key — SETUP, card 02."),
   then a voice rendering, a gather in flight, a
   writing lane being waited on, a production cycle
   standing, else the plain general word — with the
   front wait's count riding while the wait stands
   (slots of the chunk in programme mode, stories
   of the fullest block in the free stream; past the
   wait the words stand plain, because the wait's
   readings are the only live counts there are).
   Stage flags stand at the shared doors:
   `Scout.gatherInFlight` at the one gather door,
   `Writer.laneInFlight` at the one cascade door, a
   rendering flag around the generation, a cycle
   flag around each production cycle. The service
   composes `StationState.workLine` at the one
   mirror (`publish()`); the host pushes it as
   `workState` on change and reads a dry spell as
   loading off the words themselves; the face
   renders it in the loading gate, ahead of the
   drawing's own loading line, which stands as the
   fallback until the first words arrive. Nothing
   is invented: a state no stage names gets the
   plain general word.

## Benches

Suite: `bench-6.15.1-2026-12-20` (the 6.14 suite
carried onto the new tree, plus PlayRoadBench).

- **Baseline**, run on the untouched 6151 copy
  before any edit: **1082 PASS / 1 FAIL** (log:
  `baseline-run.log`). The paper's baseline is the
  6140 suite's 1,083; the one FAIL is BridgeBench
  §1's masked diff — the template on disk became
  the Stage 0 drawing after 6.14 shipped, while the
  6140 face predates it. The conversion this build
  makes is what the pin proves; it stands PASS in
  the finished build.
- **Final: 1182 PASS / 0 FAIL** (log:
  `final-run.log`). Delta against the baseline's
  1,083 checks: **+99 checks, and the one baseline
  FAIL restored.** Every delta, named:
  - **PlayRoadBench — NEW, 90 checks** (§§1–9 as
    the paper names them: the gate in both modes,
    the bed's standing down, skip's truth table
    driven whole, the live toggle, the drawer as
    styling, the indicator's mapping driven whole).
    §7's tap pin reads the **opposite** of the 6.15
    suite's: no state of the face discards the tap.
  - **BridgeBench §4 — +8**: stopStation and
    setMode join the bridge's two sides;
    stationState and workState join the pushes.
  - **FaceliftBench §2 — +1** (five pins stand
    where four stood: the tap routes to TOGGLE;
    the tap never stops; stop stands in its own
    method, with the STOP and the reset beside it;
    the stopped tap starts). §6:
    the identity re-aimed — "SF 6.15.1 · THE PLAY
    ROAD", the 6.15.1 pair, `airport_lounge_55`.
  - **ProgrammeBench §8**: the card-06 pin re-aimed
    at the retirement (no card, no switch fields;
    five cards stand). **§9**: the default pin
    re-aimed — the switch defaults ON.
  - **VideoLayerBench §2**: the ORIGIN pin is
    `https://ca.mrnight.syncfm55/`. **§7 RETIRED
    BY NAME**: its masked-diff equality against
    the 6.12.1 asset ends with the conversion (its
    premise was a face unchanged since 6.12.1);
    BridgeBench §1's masked diff against the
    template carries the face's shape now, and §7
    keeps its surviving subject — the drawing's
    additions standing, the video regions gone.
  - No other baseline pin changed. FirstNotesBench
    §3's pin on `musicWanted()`'s body stands
    untouched, as the item-2 design requires.

## Keeps and named decisions (the doubt rule)

- **The full CC-BY credit is kept** in the drawer
  footer — "…by Kevin MacLeod, licensed under
  CC-BY 4.0" — over Ben's settled file's shortened
  footer line. The licence outranks the drawing;
  the same decision the 6.15.0 report named.
- **The drawer's fuller working content is kept**
  where Ben's file summarises (the 32 voice cells
  in their grid, the keys card's working lines, the
  register's full readout): his file governs the
  design — tokens, type, radii, card set, header,
  intro — and the summary copy in a drawing does
  not delete working content. The same keep the
  6.15.0 report named.
- **The voice cells wear his button tokens at his
  field radius (12)**, not his chip's pill: the
  cells are two-line grid blocks in the standing
  machinery, not chips; the pill belongs to the
  drawing's summarised chips.
- **The face's banner comments stand in the
  template's own words** ("6.15 STAGE 0 DRAWING").
  A 6.15.1 relabel of the three unmasked banners
  was made and reverted: BridgeBench §1's
  byte-fidelity outside the masks is the
  conversion's proof, and the drawing's name for
  itself is part of the drawing. (The script-side
  comments, which the mask covers, carry 6.15.1's
  own notes.)
- **A mode landing starts a fresh writer thread
  for the free-stream target.** The sentenced
  programme producer exits on the landing; without
  a fresh thread nothing would produce for the
  free stream. The only coherent shape, taken and
  named.
- **The indicator's counts ride only while the
  front wait stands.** The wait's readings are
  noted by the wait itself (the speaker's gate,
  the director's waits); past the wait there is no
  live count to read, and a stale one would be an
  invented number. The stage words stand plain
  there instead.
- **Production guards**: `!programmeOn` was added
  to produceChunk's two internal early-return
  guards and the produce loop's one, so a landed
  switch stops programme production promptly, not
  only at the loop heads. Named here because the
  paper's mechanism list spoke of the loop heads.

## Not in this build (named, not smuggled)

- **The produceChunk exception hazard** stands
  exactly as the 6.15 report named it: a chunk
  whose production throws could wait out its hour.
  The indicator now makes such a stall *visible* —
  the face will say what the station is doing, or
  stand on the general word — but proofing
  production against it is separate work Ben has
  not ruled on.
- **No day programme exists.** Daytime programme
  hours still rerun the overnight chunks (the
  schedule maps hour % 12). Writing one is a
  design sitting of its own.
- **A mode switch commanded while the station
  stands paused** lands at the first take after
  the resume: the take is the boundary, and a
  paused station takes nothing. This follows from
  item 5's own shape — the sounding segment
  finishes, then the mode changes — and is named
  so the phone test reads it as design, not fault.
- The editorial build, the Source Shelf machinery,
  voice-change immediacy, and the music track
  choice all wait where the paper left them.

## Acceptance, as far as the benches reach

The benches prove the mechanisms above in code and
in driven decision tables. What they cannot prove
is Ben's phone: the pause landing over the bed,
the words changing as the work moves, card 04's
diagnostics in clean full lines, the fresh install
waking in the programme. Those are the paper's
acceptance, in his terms, on his device — the
build is delivered for exactly that test.
