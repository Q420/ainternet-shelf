# SYNC FM 6.15.0 · THE PLAY ROAD — BUILD REPORT

Built 2026-12-20 by the builder subagent, on Remmy's
dispatch. Authority: Ben's approval of the scope
paper (2026-12-20 04:32), his Stage 0 drawing
verdict ("It's beautiful", 11:37), his setup
amendment (his own edited setup file, settled
11:47), and his build tap ("Build 6.15 — face and
setup, exactly as drawn", 11:48). Build 2 of the
two-build plan ruled 2026-12-20 03:54.

Governing sentence: **"Wait at the beginning;
never wait in the middle again."**

## The deliverable

- APK: `apk/builds/sync-fm-6.15.0.apk`
- Bytes: **71,307,185**
- MD5: **382a2cc84e9f02f144a3b247dcc9ffe5**
- Package `ca.mrnight.syncfm54`, versionCode 47,
  versionName 6.15.0, launcher label "sync fm
  6.15.0" (aapt2 badging, read back from the APK).
- Signed with the line's keystore (signer SHA-256
  497a1704…7dd, verified by apksigner read-back).
- Ben's keys ride inside as
  `assets/embedded-keys.txt` — presence and size
  only: 142 bytes, verified in the APK listing.
  Never opened, copied, printed, or quoted.
- Tree: `apk/syncfm-6150` (copied from
  syncfm-6140; the 6140 tree was never edited).
  Java: 32 files, 14,831 → **15,535 lines** (+704).
  Shipped face: 2,301 → **2,496 lines** (+195).
- Build script: `apk/manual/build_syncfm6150.py`
  (the 6140 hand pipeline, carried).

## Items against the paper

**1. The front wait — done.** Pressing play starts
production; the voice path's take
(`PlaybackService.nextSpeechText`) is gated: in
programme mode a full chunk must stand produced
for the current hour (complete, in the chunk
store); in the free stream a full block must stand
(`Blocks.hasFullBlock` — any rotation block at
ten; discover-pool blocks excluded deliberately).
The gate latches for the broadcast and publishes
to the face (`StationState.speechReady`); the
bridge line stands *behind* the gate, so it can
never sound during the front wait — it remains a
dry spell's filler only. The production lead is
structural, not a head start: the programme's
director feeds no chunk before its head stands
complete, at the first chunk and every chunk
after, and the writer/director loops carry
generation guards so a mode flip's old branch dies
at its next step instead of writing into the new
mode. Ceremony attacked where it is ceremony: the
engine-build poll backstop tightens 1,000 →
250 ms; the front-wait park carries a one-second
backstop (a completed chunk announces no signal);
the hold music's asset copy moves off the
service's main thread onto a start worker thread.

**2. The bed stands down — done.** A new
permission, `bedPermitted()`, is consulted beside
the bed's contract; `musicWanted()` itself is
byte-untouched (FirstNotesBench §3 pins its body).
The bed may sound only: during the front wait, in
a genuine dry spell (render loop parked, speech
slot empty), and under a programme music slot's
own measure. It never sounds under a programme
video, and never between segments of a ready
chunk. The fade is quick: in at 0.10 per tick, out
at 0.25 (was 0.05 / 0.09).

**3. A real pause — done.** `MainActivity.
togglePlay` routes the tap to ACTION_TOGGLE in
every state — the service's standing pause/resume
— and carries no stop and no reset. Stopping whole
is its own method, `stopStation()`, behind the
face's separate STOP button
(`FaceBridge.stopStation`). Through 6.14 the tap
was the stop; that is over.

**4. Skip tells the truth — done.** The decision
is one pure function, `decideSkip`, driven whole
by PlayRoadBench §5: not running → nothing; a
standing programme video → cut (its standing 6.13
discipline — the video is seen, not an unheard
segment); not speaking → nothing, so paused never
eats an unheard segment; sounding speech or a
sounding music measure → cut; otherwise the skip
marks the pending segment, and the mark is
consumed at three points — the take, the render's
far side, and the player's door — so a marked
segment never sounds wherever it currently
stands. `AudioItem.real` distinguishes taken
segments from the made bridge line and the
breath's silence, so a mark can never be spent on
filler.

**5. Programme default + face toggle — done.**
`ProgrammeSwitch` defaults ON: a fresh install
wakes in programme mode. The face's big toggle
writes the standing choice at the tap and, when
the station runs, commands it
(`StationState.ACTION_MODE`); the landing happens
at the next take — the sounding segment finishes
first — and sentences the old mode's rendered and
queued speech (controlSeq, steerStamp, the slot
cleared), re-arms the front wait, clears the
incoming mode's stale reservoir (see Named
decisions), cancels a standing programme video
when leaving programme mode, and hands production
to the new mode's branch under fresh generations.
SETUP card 06 is removed whole — switch, fields,
and every reference.

**6. The dial in programme hours — done as
drawn.** The face stands the dial down in
programme mode (class, note "BLEND STEERS THE
FREE STREAM" shown; the note hides in free-stream
mode). No pretend influence was built; the dial's
machinery is untouched.

**Stage 0 — converted mechanically, proven.**
The shipped `face.html` equals
`mockups/sync-fm-template-standalone.html` byte
for byte outside BridgeBench §1's masked regions
(script block, now-speaking line, dude markup) —
verified by the bench and by an independent
re-run of the mask logic during the build. The
template's five 6.15 additions stand in the
shipped face in whole: the CSS block, the mode
toggle, the anchor row id, the blend note, the
stop section. The script carries the drawing's
behaviours wired to the real bridge: the
`stationState(phase, mode)` push; the gate's
LOADING rendering ("Loading the first chunk — the
writing gets ahead of the speaking.") and OFF
rendering in the drawing's words; the tap refused
while loading; stop available in every phase but
off. The dial's fixed size stands.

## The setup amendment (Ben's file)

`SetupDrawer.java` is converted to
`mockups/sync-fm-setup-template.html` as he
settled it: five cards in his order (01 VOICE,
02 WRITER API KEYS, 03 STATION TOPICS, 04 HISTORY
& FILE ACCESS, 05 YOUTUBE TEST), his intro
verbatim ("Your station is already configured.
Open a section to review or change its
settings."), his tokens (panel #0a090d, card
#121018, elevated #191622, accent #b8a7f5, ink
#f4f2fa, secondary #9a93ad, muted #665f7a), card
radius 20, his section-header and DONE-pill
shapes, lavender subheads uppercased at the
render (call-site strings unchanged), his diag
block, chevron disclosure with the expanded state
carried in each header's content description (the
native equivalent of his aria-expanded). Card 06
and its switch are gone whole.

## Benches

Suite `bench-6.15-2026-12-20`: **1148 PASS,
0 FAIL** (6.14 baseline: 1083). Delta: PlayRoad
Bench new, 58 checks (the front wait's free
reading driven whole; the gate's order at the
take; the director's chunk gate; the bed's
permission and quick fade; `decideSkip`'s truth
table driven whole and the marks' three
consumption points; the toggle's road; the face's
and drawer's wiring of the drawings);
BridgeBench §4 extended, +6 (stopStation, setMode,
stationState); FaceliftBench §2 reworked +1 (the
tap is a pause; stop is its own method).

Reworked or retired pins, each by name under its
bench's header:

- FaceliftBench §2 — reworked: the 6.14 pin
  ("the tap stops and resets; pause is no tap's
  work") reads the opposite ruling now.
- FaceliftBench §6 — identity: "SF 6.15 · THE
  PLAY ROAD", the 6.15.0 pair,
  airport_lounge_54.mp3.
- VideoLayerBench §2 — the ORIGIN pin is
  https://ca.mrnight.syncfm54/.
- VideoLayerBench §7 — **retired by name**: the
  masked equality against the 6.12.1 asset. Its
  premise (a face unchanged outside the script
  since 6.12.1) ends with the Stage 0 conversion;
  the fact it guarded is carried by BridgeBench
  §1's masked diff against the template. A
  presence pin stands in its place.
- ProgrammeBench §8 — the card-06 pin reads the
  retirement (no card 06, no switch fields; five
  cards stand).
- ProgrammeBench §9 — the switch default turns
  ON; the explicit round-trip stands.

## Doubt-rule keeps (code kept, named)

- **startEngine's bounded joins stay.** Audit B's
  own verdict on them was re-order, not delete:
  they cost ~0 when the previous run died clean;
  the 3.0 s worst case is a stuck thread, where
  the wait buys certainty. The ceremony that was
  pure ceremony (polls, the asset copy on the main
  thread) is what item 1 attacked.
- **produceOne's ten-second null-write sleep
  stays.** It is lane protection on a failed
  write, not initiation ceremony.
- **Gather/cascade budgets untouched.** They are
  production work, not ceremony.

## Named decisions and gaps

- **A mode flip pays the new mode's front wait.**
  The governing sentence puts the wait at a
  beginning; a flip is one. The face says loading
  through it. The landing also clears the incoming
  mode's stale reservoir (blocks and carry, or the
  programme's queue/store) — material gathered
  under the other mode is not aired.
- **The drawing's mock story save/restore is not
  carried.** In the template mock it guards a
  story the mock itself wrote; in the shipped
  face the story area is owned by the engine's
  nowSpeaking pushes, which the gate never
  overwrites. Carrying it would have fought the
  engine.
- **Drawer equivalents** (native cannot carry the
  HTML exactly): section headers keep their live
  status line — a folded card must say its state;
  his file's heads are title + chevron only. The
  voice grid keeps all 32 cells with state
  captions; his file draws a summary chip row. The
  keys card keeps its field labels, SAVE KEYS and
  the connection check — working controls his
  static file doesn't depict. The topics card
  keeps its info block and status lines. The sheet
  frame (scrim, slide, handle, panel radius) is
  native furniture his page doesn't draw. The
  footer keeps the **full CC-BY credit** for
  "Airport Lounge" — his file shortens it; the
  licence outranks the drawing.
- **Pre-existing hazard, named not fixed:** an
  exception escaping produceChunk leaves that
  chunk incomplete in the store, and the producer
  never re-produces an existing chunk — with the
  director's new gate, that chunk would wait out
  its hour. Production's slot-level failure
  handling makes the escape unlikely; the hour
  turns and production moves on. Fixing it is
  production-machinery scope, not this paper's.
- **A skip mark spent at the render's far side**
  may leave that segment's breath item to play
  alone — silence, a slightly longer join, nothing
  more.

## Not touched (per the paper)

The editorial build's whole territory (the
broadcastability pass, the Writer's formatting
skill, Scout's niche gate, the bumper's theme
manners); voice-change immediacy; the music track
choice; the dark form; the topics machinery; the
drawer beyond the amendment. Acceptance is Ben's
phone listen against the paper's five points.
