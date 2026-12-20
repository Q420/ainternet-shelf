# sync fm 6.13 — THE PROGRAMME scope (2026-12-20, 02:13)

Ben's word: "I'm ready if you are. We now have the
ability to do a full 12 hour thing. So long as
we're doing one block ahead and the content fills
up a block." — with his two source rulings in the
same breath: music slots are ambient; video slots
are YouTube videos. The Overnight Edition (Ben &
Vane's document, filed 2026-12-20) is the schedule.
This build puts the station on a programming
clock. One build, on the 6.12.3 base.

## The governing shape (Ben's laws, applied)

- **One block ahead, at chunk scale.** The
  programme is twelve hourly chunks (the
  rundown's 00:00–12:00). While a chunk airs, the
  NEXT chunk is produced — Ben's one-chunk-ahead
  design (notes §10): the current chunk's airtime
  is the next chunk's production window.
- **The content fills up a block.** A chunk is
  produced slot by slot until its slots stand
  filled to their measures. The standing block
  law applies at chunk scale: a chunk may air
  with a slot unfilled rather than hold the
  station silent — production never blocks the
  speaker — but the aim and the bench target is a
  filled chunk, every hour.
- **The clock is the wall clock.** The chunk on
  air is the chunk for the current hour; pressing
  play at 02:20 joins The Rabbit Hole, the way a
  broadcaster is joined mid-hour. (Named as the
  paper's one reading of the rundown's hours —
  Ben may strike it for start-at-the-top; the
  production law is identical either way.)
- **The programme is a mode, not a replacement.**
  A PROGRAMME switch in SETUP: on, the station
  runs the clock; off, the free stream exactly as
  6.12.3 stands. The free stream is untouched.

## The slots and their sources

Per the rundown (filed verbatim:
VANE-BEN-OVERNIGHT-EDITION-2026-12-20.md). Four
kinds:

- **NEWS** (headlines, updates, bulletins, and the
  themed news slots — world, business, politics,
  technology, science, space, entertainment,
  weather): the proven Scout→Writer news engine,
  steered by the slot's own brief from the
  rundown. Nothing new in the machinery.
- **STORIES** (the Reddit slots — strange things
  witnessed, confessions, ask-science, community
  roundups, incredible experiences, spotlights):
  the mirror — **Arctic Shift**, the free no-auth
  archive API probed live 2026-12-20 (full post
  text, ~1-minute freshness). Scout picks per the
  slot's theme from the sections library's
  subreddits (ALEX-SECTIONS-LIBRARY-2026-12-19.md)
  and the Writer adapts the post into a broadcast
  story — Ben's governing lines: "Scout finds the
  thing worth writing about," and the writing is
  ours. Fiction / testimony / speculation /
  verified labelling follows Ben's FRINGE
  standard, as the library directs. A post told
  once is told for the broadcast (the register
  discipline extends to post IDs).
- **VIDEO** (the YouTube interview slots and the
  documentary features): Scout finds a video
  fitting the slot's brief and length (interviews
  10–25 min, documentaries 20–40 min, per the
  rundown's rotation table), and the segment
  plays IN THE CIRCLE through the proven 6.12.3
  player — the station stops speaking, the video
  plays, and at its end the presenter resumes.
  The presenter introduces the video before it
  and comments after (the rundown's own
  "interview highlights and commentary" shape).
  A video told once is told for the broadcast.
- **MUSIC**: ambient (Ben's ruling, 2026-12-20
  02:13) — the station's ambient bed fills the
  music slots to their measure. No library, no
  licensing hunt in this build.
- **PRESENTER** (station identification, openings,
  transitions, commentary, the closing preview):
  Writer-written links in the standing voice
  cast, as the station already speaks.

Slot measures follow the rundown's rotation
table (news 2–4 min, stories 4–8, commentary
1–3), converted to Writer word targets at the
station's speech pace; the numbers are first-pass
calibrations the test broadcast itself judges.

## Production discipline

- At switch-on with the programme on: production
  of the current chunk begins at once; the chunk
  airs slot by slot as each stands ready,
  presenter first — no dead air while the first
  chunk fills (hold music covers gathering, as
  today).
- At the hour, the station moves to the next
  chunk whether or not the current one exhausted
  its tail — programme changes without abandoned
  queue problems (the checklist's words). A slot
  cut by the hour is simply over.
- No duplicates across the twelve hours: the
  told register is the programme's memory, as it
  is the stream's.
- Power law unchanged: off is off — processes
  down, buffers gone. The programme is re-derived
  from the clock at switch-on, never resumed
  mid-chunk from saved state.

## What is NOT in this build

- **Interjections** (notes §11 — the presenter
  pausing a video mid-play to comment): a later
  door, named and parked. This build's presenter
  speaks before and after a video, not inside it.
- No YouTube sign-in (the parked design stands:
  sign-in chooses later; the player plays as
  guest, proven).
- No new voices, no voice-casting changes; the
  checklist's presenter changes ride the cast as
  it stands.
- The free stream's blend, toggles and DISCOVER
  are untouched; the programme's news slots draw
  on Scout's standing sources.

## Identity and delivery

New package `ca.mrnight.syncfm51`, versionName
6.13.0, versionCode 44, drawer label "SF 6.13 ·
THE PROGRAMME". Fresh full app; attachment
labelled exactly `sync-fm-6.13.0.apk`. Keys aboard
as usual (Ben-only build). Benches: the 1002
carried, plus a ProgrammeBench: the rundown
encoded whole (twelve chunks, every slot, in
order), the clock's chunk selection, one-ahead
production targeting, slot-source routing (news /
mirror / video / ambient / presenter), slot word
targets from the table, register discipline for
posts and videos, the hour-boundary handoff, and
the programme switch leaving the free stream
byte-for-byte in behaviour.

## Acceptance (Ben's phone, tonight)

Press play with the programme on and listen: the
current hour's chunk airs in its slot order with
the presenter linking it; a story from the mirror
is told as a story; the video slot stands a real
YouTube video in the circle and the presenter
picks up after it; ambient fills the music; the
hour turns cleanly into the next chunk, which was
produced while you listened. The twelve-hour span
is the design's claim, benched as far as benches
reach; tonight's listening is its first real
hours, and the Overnight Edition's checklist is
the judge.

## The trade (§1.6)

Displaces nothing owed. The interjection build
and Scout's trend-understanding remain parked
behind this, by the record's standing order.

## Governing record

VANE-BEN-OVERNIGHT-EDITION-2026-12-20.md (the
schedule, verbatim); PROGRAMME-DESIGN-NOTES-
2026-12-19.md §10 (one chunk ahead) and §11
(interjections — parked, above); ALEX-SECTIONS-
LIBRARY-2026-12-19.md (the story slots' shelves);
REDDIT-RSS-VERIFICATION-2026-12-20.md (why the
mirror is not RSS); REDDIT-MIRROR-REPO-HUNT-
2026-12-20.md (Arctic Shift, probed live);
SYNC-FM-LISTS.md (Ben's rulings of 2026-12-20
02:03–02:13: toggles overtaken by the programme;
the goal governs the mechanism; music is ambient;
video slots are YouTube videos).
