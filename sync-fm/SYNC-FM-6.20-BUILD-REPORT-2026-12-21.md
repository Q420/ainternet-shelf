# sync fm 6.20.0 — THE DAYLIGHT HOURS — build report

Built 2026-12-21 as step 2 of the sweep Ben approved the same day
("Run the sweep in that order — experiment, encoding build,
presenters paper"). The build carries one scope paper whole:

- `SYNC-FM-DAYLIGHT-HOURS-ENCODING-SCOPE-2026-12-21.md` (as
  amended — Build A went first and has landed) — governing
  sentence: "At any hour, the station airs the programme written
  for that hour — introduced under its own edition's name,
  drawing on strands that stand, with music that lasts as long
  as its slot says." The rundown of record is
  `SYNC-FM-DAY-EDITION-PROGRAMME-DRAFT-2026-12-21.md` (The
  Daylight Hours, noon–midnight; the Overnight Edition stands
  midnight–noon).

Two Ben-ordered additions ride in this build, outside the
encoding paper, each named in its own section below: the icon
zoom (Ben's order, 2026-12-21 15:17) and the topic importer
(Ben's tap, 2026-12-21 15:20).

Tree: `apk/syncfm-6190` copied whole to `apk/syncfm-6200`; the
6190 tree was never edited. Build script:
`apk/manual/build_syncfm6200.py`, on the proven hand pipeline of
`build_syncfm6190.py`.

**Deliverable:** `apk/builds/sync-fm-6.20.0.apk` — 71,401,393
bytes, md5 `49b1fcb2578a927e4c50b341a05a37ce`. Badging verified
by aapt2: package `ca.mrnight.syncfm62`, versionCode 55,
versionName 6.20.0, launcher label "sync fm 6.20.0"; drawer
label "SF 6.20.0 · THE DAYLIGHT HOURS · BUILD 6.20.0 · VERSION
6.20.0"; hold-music cache `airport_lounge_62.mp3`;
VideoLayer.ORIGIN `https://ca.mrnight.syncfm62/`. Signature
verified (apksigner; signer SHA-256 begins `497a1704`). The
lane keys ride inside as `assets/embedded-keys.txt` (142 bytes
— presence and size only; never opened, copied, printed, or
quoted). A FOR-BEN-ONLY build, as every build on this line.
(The pre-additions APK — 71,331,761 bytes, md5 `b6d26c02…` —
was superseded by this rebuild once the two additions folded
in, per Ben's fold-it-in order.)

**Benches: 1448 PASS / 0 FAIL** — the full 6.19.0 suite (1,408)
carried into `bench-6.20.0-2026-12-21/`, plus DaylightBench's
20 new pins (the paper's four legs) and TopicImportBench's 20
(the importer's parse and state pins). Amendments, each named
with its reason in the suite/runner headers: FaceliftBench §6
(the 6.20.0 identity, `airport_lounge_62`), VideoLayerBench §2
(the syncfm62 ORIGIN), ProgrammeBench §§1–3 (24 chunks / 102
slots and their counts; the clock as the identity mapping; the
strand-hint set gains music, paranormal, true crime, history;
the video bands at four interviews, two documentaries),
FirstNotesBench §2 (the BROADCAST_NAME constant pin retired —
the name is per-chunk data now), CustomTopicsBench +
TopicsBackBench + TopicsTwoHomesBench + FreshStartBench (the
seed at seventeen names), FillBench §5 (the presenter/bumper
byte-for-byte pins re-aimed at the composed-identity shape; the
music pin reads the leg-4 act), IconBench (the derivation
carries the icon zoom — see Addition 1). Nothing else in the
suite moved.

**Changed files vs the 6190 tree — exactly six:**
ProgrammeSchedule.java, PlaybackService.java, Topics.java,
SetupDrawer.java, VideoLayer.java, and
res/drawable-nodpi/ic_launcher_fg.png.

---

## The four legs

**Leg 1 — the 24-hour clock.** The schedule stands twenty-four
chunks. The overnight twelve (hours 0–11) are byte-for-byte the
content that stood; the daylight twelve are added from the
draft: High Noon, The Wide World, The Lab, The Machine Room,
The Far Side, Home Waters, The Reel, The Neon Hour, Forgotten
Histories, The Case Files, The Unexplained, Last Transmission.
`chunkIndexForHour` is the hour itself (the `% 12` wrap that
reran the overnight chunks by day is retired), and the
presenter's preview walks `(hour + 1) % 24`. Totals: 102 slots
(NEWS 49, STORY 17, VIDEO 6, MUSIC 20, PRESENTER 10); daylight
alone carries 49 slots; every chunk's spans partition its hour
exactly (chunkMinutes == 60 for all 24).

**Leg 2 — the edition's name is data.** The `BROADCAST_NAME`
constant is retired. Every chunk carries its `edition` and its
`broadcast` name: overnight = "The Overnight Edition" / "The
Night Shift" (the source document's own words); daylight =
"The Daylight Hours" / "The Daylight Hours". `briefForChunk`
composes from the chunk ("this is \<edition\> on sync fm, the
programme \"\<broadcast\>\", in the hour called…"), the bumper's
carries and all four presenter task templates in
PlaybackService compose from `chunk.broadcast`, and no "The
Night Shift" literal remains anywhere in PlaybackService. The
edition-opening task fires for hour 0 and hour 12 — each
edition's first hour opens its edition.

**Leg 3 — the strands stand.** `Topics.DEFAULT_SEED` gains
"true crime" and "history", appended through the standing
name-only door (seventeen names; Ben's ten first in his order).
The Case Files' 21:05 NEWS slot stands on strand "true crime";
Forgotten Histories' 20:10 slot on "history". Daylight NEWS
strands used — general, sicamous, science, technology, space,
movies, music, paranormal — all standing seeds. DaylightBench
§3 audits every themed slot in both editions against the
standing strands.

**Leg 4 — music lasts its span.** New
`ProgrammeSchedule.musicSeconds(chunk, slot)` = max(the
standing 240-second measure, the slot's span in seconds);
production's music branch airs it. The Neon Hour's pins read
off the schedule: the 19:05 slot airs 1,500 s, the 19:50 slot
600 s.

### Builder's readings (named, per the house rule)

- **Leg 2, the daylight broadcast name.** The draft names the
  edition "The Daylight Hours" and no separate broadcast
  identity, so the chunk's broadcast name is "The Daylight
  Hours" itself. Ben's word can rename it in one line per
  chunk.
- **Leg 4 is programme-wide.** The paper's own 6.16 analogy —
  "the way a speech slot fills to its span" — makes the
  stretch the programme's rule, not the daylight edition's:
  an overnight music slot whose span exceeds the standing
  measure now also airs to its span (a :55 closing slot airs
  300 s). The paper's "keeps its standing measure" clause is
  read as covering slots whose span does not exceed the
  measure. The free stream's bed is untouched.
- **Daylight STORY shapes.** Where the draft does not name a
  story slot's shelves, the slot reuses the standing overnight
  shapes: The Wide World's deep story (UnresolvedMysteries +
  InternetMysteries, with the speculation/investigation
  fringe), The Lab (AskScienceDiscussion with the standing
  AskScience fringe), Home Waters' roundup (the Morning
  Frequency roundup's shelves/fringe, as a storyRoundup), The
  Case Files' deep slot (UnresolvedMysteries), The
  Unexplained's 22:40 (the witnessed shelves minus
  Glitch_in_the_Matrix), Last Transmission's closer (NoSleep /
  HighStrangeness / LetsNotMeet, with the
  labelled-in-the-telling fringe). The Far Side and The Reel
  video slots use the interview band (600–1500 s):
  documentaries stay 2, interviews become 4.

---

## Addition 1 — the icon zoom (Ben's order, 2026-12-21)

Ben's screenshot of the launcher icon showed his smiley-pause
face inside a circle with a thin, uneven rim around the
circle's edge. His words: "I hate that little uneven border.
Just zoom in a little bit so the border is gone."

In the 6200 tree only, `res/drawable-nodpi/ic_launcher_fg.png`
is the standing foreground scaled UP centred by **×1.35**
(1024 → 1382, centre-cropped back to 1024×1024) — zoom only:
no redraw, no colour change, no shape change; it is Ben's own
design, larger in the frame. Measured on the result: the
artwork's outer rim (a circle of radius ≈448 about (511, 490))
stands at ≥ ~575 px from the canvas centre in its nearest
direction after the zoom — outside the canvas edge at the
cardinals and beyond the standard squircle crop's reach at
the diagonals; the canvas corners measure black; the ring's
blue-to-violet band crosses all four edges (the dial now
continues off-frame, as a zoomed dial does); the face stands
at x 368–654, y 327–730 — centred, nothing clipped, margin
all round. The icon embedded in the shipped APK is
pixel-identical to the tree's PNG. IconBench was amended
under its header: its independent reference derivation
carries the same zoom (the shipped foreground matches it at
MAD 0.34 overall, worst block 0.95), and its semantic samples
follow the picture's new geometry.

## Addition 2 — the topic importer (Ben's tap, 2026-12-21)

In Ben's shape, exactly: an **IMPORT TOPICS** entry in the
STATION TOPICS card of the setup drawer (the topics list where
topics are added and removed; the face's sheet carries the
boxes) reads **topics.txt** from the station's home — the live
home, the shelf's `syncfm-shelf` folder when the all-files
grant stands, the app's private store when it does not, the
discipline the register and the queue keep. The parse splits
on commas (hashtag-list style: "true crime, history, deep
sea, synthwave"), trims each name, strips one leading '#',
skips blanks, and skips names that already stand. Imported
topics land **PICKED** — he wrote them deliberately. The
import only ever adds: it removes nothing, changes no
standing topic's state, and never touches a veto. A missing
or unreadable file is said plainly in the card's status line
("No topics file found — topics.txt is not in the station's
home, so nothing was imported.") and changes nothing. The
outcome of a read is said in the same line (the names added,
or that every name already stood). Benches: TopicImportBench
(§1 the parse — commas, spaces, a leading #, blanks,
duplicates; §2 the state — imported land picked, a vetoed
name in the file is not un-vetoed or duplicated, a second
import adds nothing; §3 the homes — the private home read
ungranted, a missing file changing nothing).

**Builder's readings, named plainly:**

- **topics.txt is the store's own file.** The name Ben gave
  the import file is the file the topics store already lives
  in — the same file the drawer has always pointed him at for
  hand edits. The importer therefore reads that file
  *tolerantly*: line by line as well as comma by comma, with
  a feed line's tab-tail (the store's grammar) cut from its
  name — so pressing Import with the ordinary store standing
  there is a clean no-op (every name already stands), and a
  comma list written into the file is read correctly by the
  import.
- **The one wart, in the open:** the store's own line parser
  still reads a comma-separated line as ONE long topic name
  on a cold load. If Ben writes a comma list into topics.txt
  and the station cycles before he taps Import, a topic
  named after the whole line stands in the list until he
  removes it there (one tap, in the same card) — the import
  itself adds the real names, picked, regardless. Writing
  one name per line avoids the wart entirely; the importer
  reads lines too. Nothing in the import ever removes or
  renames anything to work around this — import only adds,
  as ruled.

---

## What is NOT in this build

Presenters or casting; Build B / Build C method kinds; the
editorial build; Scout-as-judge; the named hazards (the lane
cap, the produceChunk catch, the presenter-link fix); any
change to 6.19's queue retention or mouth-sync. All stand
outside, as papered.

## Phone acceptance owed (Ben's phone is the proof)

- 13:00 airs The Wide World, not an overnight rerun; the
  handovers at 00:00 and 12:00 open each edition under its
  own name.
- Daylight programmes introduced as The Daylight Hours.
- The Case Files tells true crime; Forgotten Histories tells
  history.
- The Neon Hour's music runs its span (19:05 ≈ 25 minutes,
  19:50 ≈ 10 minutes).
- The launcher icon: the rim gone, the face whole.
- Import: write names into topics.txt, tap IMPORT TOPICS in
  the STATION TOPICS card — the new names stand in the list,
  picked; a name already vetoed stays vetoed.
- As every new package: this package needs its own one-time
  GRANT FILE ACCESS tap (card 04) for shelf custody of the
  register, the queue, and the topics.
