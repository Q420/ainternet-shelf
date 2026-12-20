# sync fm 6.13.1 — FIRST NOTES · build report (2026-12-20)

Built per SYNC-FM-6.13.1-FIRST-NOTES-SCOPE-2026-12-20.md
(Ben's "Make it so", 2026-12-20 02:50; shelved at
Q420/ainternet-shelf sync-fm/ commit c63c971a), with
the AMENDMENT of 2026-12-20 02:51 — THE DARK FORM
(shelved at commit e0d1dc1f) — folded into this same
build at Ben's steer. **The supersession, named as
the amendment directs: the scope paper's statement
that the dark form is "not in this build" is
superseded by the amendment; the dark form IS in
this build.** Base: the 6.13.0 tree, copied to
syncfm-6131 and never edited in place.

## The deliverable

- APK: `apk/builds/sync-fm-6.13.1.apk` — attachment
  label exactly `sync-fm-6.13.1.apk`.
- Size: 71,315,377 bytes. MD5:
  21936ebcf00c63cc24f2abb1bebb247e.
- Badging (aapt2): package `ca.mrnight.syncfm52`,
  versionCode 45, versionName 6.13.1, minSdk 26,
  targetSdk 36.
- Signer (apksigner): SHA-256
  497a1704232fe11a85c0963a85bbb2082e806d6f83ec0aa0d26fd1bf10cf97dd
  — the established Slice 0 signer, unchanged.
- Drawer label: "SF 6.13.1 · FIRST NOTES" (build
  line: "SF 6.13.1 · FIRST NOTES · BUILD 6.13.1 ·
  VERSION 6.13.1"). Hold-music cache name:
  airport_lounge_52.mp3.
- Payload: 36 self-contained assets (73,247,441
  bytes — the Phonon essentials and the 32 roster
  voices, as 6.9 staged them) and Ben's keys as
  assets/embedded-keys.txt, 142 bytes, injected at
  packaging from the upload path; content never
  opened, printed or copied into the tree.
- The face asset is byte-identical to 6.12.3's /
  6.13.0's (md5 8e743505c4903741f04fe1529033b3c9,
  verified in the tree and inside the built APK):
  the face did not change in this build.

## Benches

bench-6.13.1-2026-12-20: **TOTAL: 1114 PASS,
0 FAIL** — the 1054 carried from 6.13.0, plus
FirstNotesBench's 33 and DarkFormBench's 27.

Identity pins updated under named headers:
FaceliftBench §6 ("SF 6.13.1 · FIRST NOTES", the
6.13.1 pair, airport_lounge_52) and VideoLayerBench
§2 (the ORIGIN pin is the new package's origin,
https://ca.mrnight.syncfm52/). No other carried pin
moved: ProgrammeBench's 52 stand as they were,
including its take-branch and bumper pins, against
the restructured production below.

FirstNotesBench pins: the watch's pause source and
the signal's writers by count and by door (§1); the
brief composed for all 53 slots from the schedule's
words, the theme steering driven on a fixture pile,
the brief at both Writer prompt heads, and no brief
set anywhere in the free stream's loops (§2); the
breath's samples (1,200 ms of zeros at the rate
asked), the join guard in the render loop, and the
bed's untouched contract (§3).

DarkFormBench pins: the caption route's addresses,
track choices and transcript parsers on fixtures of
the real shapes (§1); the two forms on the one
item and the dark form's wholeness rule, the dark
band, and the telling path's freedom from the
floor-retry (§2); the handover's form reading as a
truth table and its place in the director before
any standing of the video (§3).

## Item 1 — the pause push

**The listener-pause signal, named: the service's
`listenerPaused`** (PlaybackService), mirrored by
publish() to the new StationState field of the same
name. It is written ONLY at the listener's own
doors:

- set true: the toggle command's pause arm
  (onStartCommand), the media session's onPause,
  the noisy receiver (the headphones leaving);
- set false: the toggle's resume arm, the media
  session's onPlay, startEngine, shutdownEngine.

pauseSpeech/resumeSpeech write it never — the
audio-focus listener walks through those, and a
focus shadow, including any the video's own
playback casts on the speech state, is the
video-airing state's, not the listener's act. The
face's watchProgrammeVideo now reads
`StationState.listenerPaused` (and
playProgrammeVideo initialises its last-pushed word
from it); `!StationState.playing` no longer feeds
the watch anywhere. The invariant as built: a
programme video untouched by the listener plays
from its start to its end; the listener's pause
pauses it and his resume resumes it. The card-05
player path is untouched.

## Item 2 — the programme brief

ProgrammeSchedule now carries, beside the slots:
the broadcast's name (`BROADCAST_NAME` — "The
Night Shift", the document's own broadcast
identity) and a **theme per chunk: the rundown's
own lines for the hour** — the hour's slot briefs
in their order, a two-kind bullet's words standing
once though two slots carry them. (The builder's
reading, named: the Overnight Edition gives no
hour a theme line beyond its lines, so by the
paper's no-invented-colour rule the lines are the
theme; the brief carries them whole, and would
carry the title alone for an hour with no words.)

`briefFor(chunk, slot)` composes the brief — the
programme and broadcast named, the hour called by
its title, the hour's rundown in the programme's
own words, and the slot's place (its kind in plain
words and its minute, closing with the slot's own
brief). `briefForChunk` is the same minus the slot
sentence, for the bumpers. Where it lands:

- **Scout, news:** produceNewsSlot re-orders the
  gathered pile by `Scout.steerByTheme` — a stable
  partition lifting stories whose title or gist
  carries a theme word (four letters or more) to
  the head the Writer writes from; nothing is
  dropped, freshness holds inside each group. The
  free stream never calls it.
- **Scout, video:** the search runs on
  `ProgrammeSchedule.videoQuery` — the slot's query
  plus the chunk's theme as plain words, so the
  hour's interview is chased in the hour's flavour.
- **Scout, mirror:** the pick keeps its shelf
  order, as the paper directs — the shelves are
  the slot's own steering.
- **The Writer:** `Writer.setProgrammeBrief`,
  called by the producer before every programme
  write (news, story, video links and dark form,
  presenter, bumper — beside setWordBand, in the
  standing pattern), prepends the brief at the
  head of both prompt paths (writeSegment's
  buildUserPrompt and writeTask, and writeTelling
  below). The free stream never sets it: no brief
  exists on any free-stream path, and its prompts
  stand byte-for-byte as they did (benched).

Word bands, FRINGE labelling, the register
discipline and the lane order are unchanged.

## Item 3 — the breath

**The mechanism, named: the breath is an item in
the audio path** — a run of silent samples
(`PlaybackService.breathSamples`, BREATH_MS =
1,200, the paper's first-pass calibration) that
the render loop (genLoop) stands in the audio
slot ahead of a programme segment that follows a
programme segment, under the guard
`programmeOn && lastTakeProgramme` and the loop's
own join chain (progJoinStanding — set by a
rendered programme segment, cleared by any other
speech, bare at every engine start). The take's
origin is recorded at the one take-point,
takeFromBuffer. The breath item carries the
previous segment's title (the face's line never
flickers) and the incoming segment's render stamp
(a steer sets it aside unheard with its segment,
by the standing 3.7 discipline).

Because the breath is PLAYED — through playItem,
by the voice's own player — the disciplines ride
by construction: while it sounds, phononPlaying
stands, so the hold-music bed's own contract
(running, unpaused, no voice sounding) stands the
bed down exactly as under the voice — the bed's
code is untouched, and the ride cymbal gets no
doorway at the join. The face's level reads the
zeros it is. The breath stands between segments,
never inside one: a segment's own sentences render
together in its one item, and no breath is cut
into them. Programme mode only — the free
stream's takes never set the origin flag, and its
joins are untouched.

## The amendment — the dark form

**Production.** A VIDEO slot is now produced
WHOLE, in both forms, onto the one ProgItem the
director hands over (see Deviations for the
restructure this required). Beside the standing
light links, when the writer stands:

- **The transcript route, named:** `Captions`
  (new class) fetches the chosen video's caption
  text keyless, from YouTube's own caption
  machinery — no media, no stream extraction,
  nothing around the site's terms. Primary door:
  the video's watch page, whose initial player
  data carries its caption tracks; the track is
  chosen as a listener would (an English track
  first, a written track over the automatic one)
  and read in its json3 shape. Fallback door: the
  timedtext track list, the same choice, read as
  json3 and then as XML. A video whose captions
  cannot be fetched — none carried, every door
  silent — carries no dark form.
- **The dark write:** an adapted intro (written
  for a listener who will HEAR the video told),
  the narrated telling, and a closing word. The
  telling is written by the new
  `Writer.writeTelling` — writeTask's shape
  WITHOUT the too-short retry, so a transcript
  whose substance honestly supports less runs
  shorter and is never padded by construction.
  Its band is the amendment's calibration
  (ProgrammeSchedule DARK_MIN/MAX_WORDS = 900 /
  1,800) and the transcript rides as its source
  gist capped at 24,000 characters
  (DARK_GIST_CHARS — a builder's calibration,
  named for the test broadcast: the telling wants
  the whole video's substance, not its opening
  minutes alone). The dark form stands only
  whole: adapted intro and telling both standing
  (ProgItem.hasDarkForm); the closing word is the
  one piece that may be missing, the programme's
  joins carrying the turn without it.
- The register marks the video told at
  production, whichever form airs, as it did.

**The handover.** directVideo drains the speech
ahead, then reads the screen — `screenLit()`: the
device's own word (PowerManager.isInteractive)
joined with the face's standing (the new
StationState.faceInFront, published by
MainActivity as it resumes and pauses) through
the pure reading `videoFormIsLight` (light only
when both stand). In the light, the slot airs as
6.13.0 aired it — the intro fed and drained, the
pause ride-out, the video standing in the circle
on the proven seam, the closing word behind it.
In the dark, the dark form is fed to the voice
queue as speech (adapted intro, telling, closing
word) and the director walks on — the programme
never waits on a player nobody can see. A slot
with no dark form met in the dark stands unfilled
under the standing discipline: the chunk carries
on, and there is never a silent hole where the
slot stood. A screen darkening MID-video is not
converted — the amendment's named non-goal; the
standing bounded discipline governs it, parked
for Ben's later call. Card 05 is untouched.

**The one unproven leg, named plainly.** The
caption route was probed live from this build
machine before this report was written. The watch
page fetched whole (1,377,598 bytes) and
`captionTrackUrl` extracted the real English
automatic track's signed address from it — the
extraction is live-proven, and every parser is
bench-proven on fixtures of the real shapes. But
every timedtext fetch from this connection —
the track in both shapes, the list route, with
browser headers, a referer and client headers —
returned HTTP 200 with an EMPTY body: YouTube's
current gate on unauthenticated timedtext
requests from a datacenter-class connection.
This machine's egress is a datacenter proxy; the
phone's is Ben's own residential connection, a
different class, and the station's other keyless
YouTube fetch (the results page) already runs on
it on air. Whether the caption doors answer
there is therefore UNPROVEN until the phone
judges it — and if they do not, the amendment's
own law is the standing behaviour (no captions →
no dark form → the slot unfilled in the dark,
the light form untouched), and nothing else in
the build leans on the fetch.

## Deviations, by name

- **The dark form is in this build** — the
  amendment's supersession of the scope paper's
  "not in this build" line, named above as the
  amendment directs.
- **The video slot's items restructured:** in
  6.13.0 a video slot stood as three chunk items
  (intro speech, video, outro speech). It is now
  ONE video item carrying both forms whole,
  because the amendment chooses the form at the
  handover — before any of the slot's speech
  airs — and an intro already spoken cannot be
  unspoken when the screen reads dark. The light
  form's airing order is unchanged (intro, drain,
  video, outro); ProgrammeBench's pins stand
  against the new shape without rework.
- **The chunk theme is the hour's rundown lines**
  (Item 2, above): the document carries no
  per-hour theme line, and none was invented.
- **StationState gained two fields**
  (listenerPaused, faceInFront) — this build's
  named exceptions to that file's freeze, as the
  programme seam was 6.13.0's.
- **Calibrations named for the test broadcast:**
  DARK_GIST_CHARS (24,000) and Captions'
  substance floor (a transcript under 400
  characters is no transcript) and its keeping
  cap (60,000 characters).
- **Bench limit, standing kind:** Captions'
  fetches are network and are not exercised by
  the suite; its parsers ARE exercised (they are
  regex and string work — no org.json stands in
  this path, so the SDK-stub limit that pins
  Mirror's parse by source does not apply here).
  The timedtext fetch leg's live state is the
  unproven leg named above.

## Files

- Tree: apk/syncfm-6131 (new class: Captions;
  Writer.writeTelling and the brief added;
  ProgrammeSchedule's brief/theme/query and dark
  band; PlaybackService's listener-pause signal,
  theme steering, breath, two-form video
  production and screen-reading director;
  MainActivity's watch rewired and face-standing
  published; StationState's two fields; the
  identity in SetupDrawer and VideoLayer).
- Build script: apk/manual/build_syncfm6131.py.
- Benches: bench-6.13.1-2026-12-20.
- Shelved to Q420/ainternet-shelf under sync-fm/:
  this report and build_syncfm6131.py (commit
  hashes in the handoff).
