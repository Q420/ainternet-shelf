# SYNC FM 6.13.1 — FIRST NOTES
## Scope paper · written 2026-12-20 ~02:50 MST · base: 6.13.0 (syncfm51)

Ben's go, in his words (2026-12-20 02:50): "Make it so" — on the
three items his first listen to the 6.13.0 programme produced. All
three are programme-mode work; the free stream's behaviour does not
change. The narrated dark-form for video slots (the screen-off
question) is NOT in this build — it stands parked as Ben's untapped
choice, named here so its absence is a decision, not a drift.

Identity: package `ca.mrnight.syncfm52`, versionName 6.13.1,
versionCode 45, drawer label "SF 6.13.1 · FIRST NOTES", hold-music
cache `airport_lounge_52.mp3`, attachment `sync-fm-6.13.1.apk`.
Base tree `apk/syncfm-6130` copied to `apk/syncfm-6131`; the hand
pipeline and the established signer stand as they are. Benches:
the 1054 carried, plus new pins per item below; every retired or
re-aimed pin named in the report.

## Item 1 — the pause push (convicted defect)

Ben's report (2026-12-20 02:45), correcting Remmy's first read:
the programme's video did not arrive paused — it PLAYED for a
brief second, then HARD paused, and he had to press the player's
own play button.

Convicted first-hand in the 6130 code: `MainActivity`'s
`watchProgrammeVideo()` computes `boolean paused =
!StationState.playing;` and, when that flips, pushes
`player.pauseVideo()` / `player.playVideo()` into the programme
page. During a video segment the speech engine is not "playing"
by design — the face pill reads PAUSED because a video is on
air — so on the watch's first pass after the player exists, the
push fires `pauseVideo()` into a healthy, autoplaying video. The
watch mistakes "speech is resting because a video is on air" for
"the listener paused the station."

The fix, as an invariant: **the pause pushed into a programme
player mirrors only the listener's own pause and resume of the
station — never the video-airing state.** A programme video,
untouched by the listener, plays from its start to its end. A
listener pause pauses it; a listener resume resumes it. The
builder finds the true listener-pause signal in the standing
state machinery, wires the watch to that signal alone, and names
the signal in the report. The card-05 player path is untouched.
Benches pin the invariant at the source level the harness can
reach: the watch's pause source is the named listener-pause
signal, and `!StationState.playing` no longer feeds it.

## Item 2 — the programme brief

Ben's words (2026-12-20 02:48): "Scout and Writer both need to
be made aware of the program and what the theme of their chasing
is."

Today, programme production receives only slot-local steering: a
news strand hint, a story slot's subreddits and FRINGE label, a
video slot's search query. The chunk's identity never travels
with the order — Scout does not know it is hunting for The
Rabbit Hole, and the Writer does not know what show it is
writing for. (Ben heard the consequence: the interview pick was
luck, not aim.)

The build: **every production task in programme mode carries a
programme brief** — the broadcast's name (The Night Shift), the
chunk's title, the chunk's theme in the Overnight Edition's own
words, and the slot's place in the hour (its kind and minute).
Where the brief's words come from: the schedule's own document
words — chunk titles and the rundown's lines for each hour,
carried in `ProgrammeSchedule` beside the slots they describe.
No invented colour: if the document gives an hour no theme line,
the brief carries the title alone.

- Scout's side: the brief steers the chase. News gathering for a
  slot takes the chunk's theme as part of its steering beside
  the strand hint; the mirror's story pick keeps its shelf order
  (the shelves are already the slot's own); the video search
  takes the theme into its query terms, so an interview chased
  for The Rabbit Hole is a mysteries-flavoured interview by aim,
  not by accident.
- The Writer's side: the brief rides in the writing task for
  every programme segment — news, story adaptation, presenter
  links, video intro and outro, bumpers — so a script is written
  as a segment OF that hour: the presenter may name the
  programme and the hour naturally, in the standing cast's
  manner. Word bands, FRINGE labelling, the register discipline,
  and the lane order do not change.
- The free stream has no brief and is untouched: this machinery
  exists only inside programme production.

Benches pin: the brief is composed for every programme slot kind
from the schedule's words; the brief reaches the Scout steering
and the Writer task (source-level pins, as the harness allows);
no brief exists on any free-stream path.

## Item 3 — the breath between segments

Ben's words (2026-12-20 02:49), from his recording: the story
"went straight from one topic into the next topic… There was no
breath in between. Two different subjects so it sounded like it
didn't change."

Today, spoken items in programme mode render back to back — the
last sample of one segment meets the first sample of the next
with nothing between. The build: **at every join between two
spoken programme segments, the audio path carries a short beat
of true silence — first-pass calibration 1,200 ms**, for the
test broadcast to judge. The beat stands between segments, never
inside one (not between a segment's own sentences).

Two disciplines ride with it:

- The breath is SILENCE. The hold-music bed does not swell into
  it — during the breath the music stands down exactly as it
  does under the voice. (Ben's other first-listen note was the
  bed's ride cymbal lingering at joins; the breath must not
  become another doorway for it.)
- Programme mode only. The free stream's joins are untouched in
  this build; whether the breath belongs there too is Ben's
  later call, named here as not taken.

The mechanism — silence rendered as an item in the programme
speech queue, or a timed hold in the take loop — is the
builder's call, named in the report, provided the invariant
holds in the audio path itself. Benches pin the join discipline
at the level the harness can reach.

## Standing laws, unchanged

Power law (off kills everything; the programme is re-derived
from the clock at switch-on, never resumed); one chunk ahead;
slots may air unfilled rather than hold the station silent;
register discipline; the proven 6.12.3 player for card 05; the
face's visual layer byte-identical. Nothing in this build
touches the toggle/veto machinery, the mirror's route, or the
Writer lane order.

## Acceptance (Ben's phone, his ears)

Programme on, The Rabbit Hole or any hour: the video slot's
interview starts on its own and plays through untouched; a
story ends, a breath of quiet, then the next subject lands as a
new subject; and across a full chunk, the segments sound like
they belong to the named hour — because the crew that chased
and wrote them knew which hour they were serving.
