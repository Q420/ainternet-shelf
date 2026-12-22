# STATION ACCOUNT — 2026-12-21 (Stage 1b)

*What the station actually does, mechanic by mechanic, judged against the BEING in
`WHAT-BEN-WANTS-OVERVIEW-2026-12-21.md` and the Compilation in
`BENS-COMPILED-SUGGESTIONS.md` — not against whether it runs. Ben's delivery requirement,
2026-12-21 17:21: "I'm going to need to see what you've noticed, what you propose to
fix and/or change." The proposals are §14, THE FORK. Nothing in this account builds.*

> Evidence rule honoured throughout: every mechanic claim below was read first-hand in the
> Java trees `apk/syncfm-6190`, `apk/syncfm-6200`, `apk/syncfm-6210`
> (`java/ca/mrnight/syncfm/*.java`). Build reports are used ONLY for the Band-Aid Census
> (§10), never as evidence of what the code does. Where the code does not explain a
> symptom, this account says UNKNOWN.
>
> Naming note: the trees are 6.19.0 (6190, "THE QUEUE KEEPS" — SetupDrawer.java build line
> in 6190), 6.20.0 (6200, "THE DAYLIGHT HOURS") and 6.21.0 (6210, "THE SCOUT REWORK").
> File lists: 6190 = 35 Java files, 19,153 lines; 6200 = 35 files, 19,627 lines;
> 6210 = 37 files, 21,560 lines (adds `Bank.java`, `Gatherer.java`, `Pools.java`;
> deletes `Mirror.java`).

---

## 0. What changed, tree to tree — the whole diff in one view

Files differing 6190 → 6200 (verified with `diff -rq`): `PlaybackService.java`,
`ProgrammeSchedule.java`, `SetupDrawer.java`, `Topics.java`, `VideoLayer.java`
(the last only the versioned origin string `syncfm61` → `syncfm62`).

Files differing 6200 → 6210: `Diag.java`, `PlaybackService.java`, `Producer.java`,
`Scout.java`, `SetupDrawer.java` (build line + topics import, carried from 6.20),
`VideoLayer.java` (origin string), `Writer.java`; plus new `Bank.java`, `Gatherer.java`,
`Pools.java`; `Mirror.java` deleted; `ProgrammeSchedule.java` and `Topics.java`
**byte-identical** between 6200 and 6210.

So: **6.20 changed the schedule and nothing about how stories are gathered at production
time. 6.21 changed where every story, story-post and video comes from at production time,
and nothing about the schedule.** Almost every symptom Ben reported on 2026-12-21 was
reported against a station whose supply architecture had just been replaced underneath a
schedule that stayed still.

---

## 1. Schedule data & slot-kind mix per edition per hour

Method: counted helper calls (`news(`, `newsBulletin(`, `newsMany(` → NEWS;
`story(`, `storyRoundup(` → STORY; `video(`, `music(`, `presenter(`) inside the
`CHUNKS` array, per `new Chunk(...)`, by script, in all three trees.
6190: `ProgrammeSchedule.java:332` (`CHUNKS`); 6200/6210: `ProgrammeSchedule.java:376`.

### 1.1 Totals

| Tree | Edition | Chunks | NEWS | STORY | VIDEO | MUSIC | PRESENTER | Slots |
|---|---|---|---|---|---|---|---|---|
| 6190 | Overnight only | 12 | 27 | 7 | 4 | 9 | 6 | **53** |
| 6200 | Overnight | 12 | 27 | 7 | 4 | 9 | 6 | 53 |
| 6200 | Daylight | 12 | 22 | 10 | 2 | 11 | 4 | 49 |
| 6200 | **Total** | **24** | **49** | **17** | **6** | **20** | **10** | **102** |
| 6210 | Overnight | 12 | 27 | 7 | 4 | 9 | 6 | 53 |
| 6210 | Daylight | 12 | 22 | 10 | 2 | 11 | 4 | 49 |
| 6210 | **Total** | **24** | **49** | **17** | **6** | **20** | **10** | **102** |

The Overnight twelve are slot-for-slot identical in all three trees (6190 header comment
states "50 bullets, 53 slots"). The Daylight twelve exist only from 6200.

### 1.2 Per chunk (identical in 6200 and 6210; 6190 has rows 0–11 only)

| Hr | Chunk | N | S | V | M | P | Tot |
|---|---|---|---|---|---|---|---|
| 0 | Midnight Transmission | 2 | 1 | 0 | 1 | 1 | 5 |
| 1 | After Hours | 2 | 1 | 0 | 1 | 1 | 5 |
| 2 | The Rabbit Hole | 1 | 1 | 1 | 1 | 0 | 4 |
| 3 | The Archive | 2 | 0 | 1 | 1 | 0 | 4 |
| 4 | Curious Minds | 3 | 1 | 0 | 0 | 0 | 4 |
| 5 | First Light | 3 | 0 | 0 | 1 | 1 | 5 |
| 6 | The Morning Frequency | 2 | 1 | 0 | 1 | 0 | 4 |
| 7 | The Daily Briefing | 4 | 0 | 0 | 0 | 0 | 4 |
| 8 | The Conversation | 1 | 0 | 1 | 1 | 1 | 4 |
| 9 | The Discovery Hour | 3 | 1 | 0 | 0 | 0 | 4 |
| 10 | The Long Listen | 1 | 0 | 1 | 1 | 1 | 4 |
| 11 | The Midday Exchange | 3 | 1 | 0 | 1 | 1 | 6 |
| 12 | High Noon (Daylight) | 3 | 0 | 0 | 1 | 1 | 5 |
| 13 | The Wide World | 2 | 1 | 0 | 1 | 0 | 4 |
| 14 | The Lab | 3 | 1 | 0 | 0 | 0 | 4 |
| 15 | The Machine Room | 3 | 0 | 0 | 1 | 0 | 4 |
| 16 | The Far Side | 2 | 0 | 1 | 1 | 0 | 4 |
| 17 | Home Waters | 2 | 1 | 0 | 1 | 0 | 4 |
| 18 | The Reel | 2 | 0 | 1 | 1 | 0 | 4 |
| 19 | The Neon Hour | 1 | 0 | 0 | 2 | 1 | 4 |
| 20 | Forgotten Histories | 2 | 1 | 0 | 1 | 0 | 4 |
| 21 | The Case Files | 1 | 1 | 0 | 1 | 1 | 4 |
| 22 | The Unexplained | 1 | 2 | 0 | 1 | 0 | 4 |
| 23 | Last Transmission | 0 | 3 | 0 | 0 | 1 | 4 |

### 1.3 What the mix itself does

- **NEWS is roughly half of all slots — 50.9% overnight (27/53), 48.0% combined
  (49/102 in 6200/6210) — and is the only kind
  that ever stands next to itself.** Consecutive same-kind slots are structurally common:
  e.g. hour 7 is four NEWS slots and nothing else; hours 4, 9, 14 are three NEWS + one STORY.
  This matters directly for bumpers (§3) and for the ticker feel (§11).
- **PRESENTER is the rarest speech kind: 6 of 53 overnight slots, 4 of 49 daylight slots;
  14 of 24 hours have zero presenter slots, 10 have exactly one, and none has more.**
  There is no presenter slot "between stories" —
  a presenter exists only where the rundown literally lists one.
- **The clock changed in 6.20, in stated scope.** 6190 `chunkIndexForHour`
  (`ProgrammeSchedule.java:480-485`): `hourOfDay % 12` — the overnight twelve wrapped
  twice over the day. 6200/6210 (`ProgrammeSchedule.java:735-740`): `% 24`, no wrap;
  the header comment at 6210 `ProgrammeSchedule.java:50-68` names this as 6.20 leg 1/2/4
  (24-hour clock, edition name as data, music-for-its-span). `Chunk` gained `edition` and
  `broadcast` fields (6210 `ProgrammeSchedule.java:204-215`); `BROADCAST_NAME` was replaced
  by `EDITION_OVERNIGHT/BROADCAST_OVERNIGHT/EDITION_DAYLIGHT/BROADCAST_DAYLIGHT`
  (6210 `ProgrammeSchedule.java:113-120`).
- 6.20 also added, in `Topics.java`: two new seed strands "true crime" and "history"
  (6200 `Topics.java`, `DEFAULT_SEED` — Daylight leg 3) and a topics-file importer
  (`parseImportNames`/`importTopics`, 6200 `Topics.java:450+`; UI in 6200/6210
  `SetupDrawer.java`). Neither touches production mechanics.

**Verdict vs. the being:** the schedule *is* a real scheduled programme on paper — named
hours, themed slots, an edition per half-day. But its centre of gravity is NEWS, and the
kinds that make a broadcast sound like a broadcast (presenter, music, video) are the
minority in almost every hour. The data already predicts a news-ticker texture before
any production code runs.

---

## 2. produceChunk production flow

Location: 6190 `PlaybackService.java:3540`; 6200 `PlaybackService.java:3540`;
6210 `PlaybackService.java:3615`. **The body of `produceChunk` is byte-identical in all
three trees** (verified by direct diff — no hunk touches it in either step). The flow:

1. Resolve `chunk = ProgrammeSchedule.CHUNKS[inst.index]`.
2. Boundary bumper first: `produceBumper(inst, chunk, true)` — **unless** the chunk is a
   resumed 6.19 queue-retention chunk with items already standing
   (6210 `PlaybackService.java:3628-3630`; same in 6190).
3. First pass over slots in rundown order: skip slots already done on a resumed chunk
   (`inst.slotDone(i)`, updating `lastType`); before each slot, if
   `Bumpers.joinsCarryBumper(lastType, slot.type)`, `produceBumper(inst, chunk, false)`;
   then `produceSlot(...)`. On success: `markSlotDone`, `filledSlots++`, **`lastType`
   updated**. On failure: slot index appended to `failed`, **`lastType` NOT updated**.
4. Retry sweep: each failed slot is tried once more, again with a bumper check against
   the *current* `lastType` — which by then is the type of the **last successful slot of
   the first pass**, not the failed slot's actual neighbour in the rundown. A bumper
   produced in the sweep is appended at the **end** of the chunk's item list
   (`inst.add(...)` in `produceBumper`), i.e. out of its join position.
5. `inst.complete = true` unconditionally at the end — a chunk whose slots all failed
   still completes and airs whatever stands (in the limit, only its boundary bumper).

The caller is also unchanged in shape: `programmeProduceLoop` produces the current
absolute hour and the next one only (`ProgrammeSchedule.productionOrder`, 6210
`ProgrammeSchedule.java:753-756`), and in 6210 it will not re-enter an incomplete chunk
born in the same run (6210 `PlaybackService.java:3565-3595` comment and code: "left by a
production that threw… that hazard's standing law is not this build's to move") — a
half-made chunk therefore stands for its whole hour. (This hazard was already named in
the 2026-12-21 gap investigation; the code confirms it is still the law in 6210.)

`produceSlot` dispatch (6210 `PlaybackService.java:3765-3858`; 6190 `:3690-3781`):
before any per-kind production, the **fold is offered first** (6.19, both trees): a
NEWS/STORY slot first drains matching unaired items from `foldPool` (by kind + strand,
`foldTakeFrom`, 6210 `PlaybackService.java:3289-3310`); **if even one folded item is
taken, the slot returns `true` immediately and no new writing is commissioned for it at
all** — even if the taken words are far short of the slot's 6.16 fill target
(6210 `PlaybackService.java:3819-3824`). VIDEO/MUSIC slots likewise take one folded item
and return. Only a slot the fold cannot feed at all reaches its real producer.

What changed around this unchanged core:
- 6200: MUSIC slots call `ProgrammeSchedule.musicSeconds(chunk, slot)` (span-length
  music, 6.20 leg 4; 6210 `ProgrammeSchedule.java:825-831`) instead of the fixed
  `slot.musicSec` (240 s). Stated scope of 6.20.
- 6210: every per-kind producer's *supply* was replaced (§§6–8). `produceChunk` itself,
  the bumper calls, the retry sweep, the fold-first rule: untouched.

---

## 3. Bumper trigger path AND what feeds it

### 3.1 The trigger code — identical, as the parent brief stated

- Rule: `Bumpers.joinsCarryBumper(prev, next)` returns `prev >= 0 && next >= 0 &&
  prev != next` — `Bumpers.java:72-74` in all three trees; `Bumpers.java` is
  byte-identical across all three.
- Call sites (6210 `PlaybackService.java`): boundary at `:3628`, first pass at
  `:3651-3652`, retry sweep at `:3669-3670`. 6190: `:3553`, `:3576-3577`, `:3594-3595`.
  Same structure, same order.
- `produceBumper` (6210 `PlaybackService.java:3698-3752`; 6190 `:3623-3677`): the only
  textual change 6190→6210 is `chunk.broadcast` replacing the hard-coded "The Night
  Shift" (a 6.20 change, in stated scope). Otherwise identical: form rotation
  (`Bumpers.formFor`, station / programme / hour), word band 6–25 words
  (`Bumpers.java` MIN_WORDS/MAX_WORDS), Writer task "Write ONE short spoken station
  bumper… Write the line only", duplicate-text claim in `progBumperUsed`
  (`Bumpers.Used.claim`), voice alternating host (`"-1"`) / `guestOverride()`.
- Playback: the director airs BUMPER items exactly like SPEECH — 6210
  `PlaybackService.java:4565-4575` (`item.kind == SPEECH || item.kind == BUMPER` →
  `progQueue`). Identical in 6190 (`:4428-4438`). **Nothing in the playback path drops,
  skips or mutes bumpers. If a bumper item stands in a chunk, it is fed to the voice
  queue in order.**

### 3.2 What feeds the triggers — where the bumpers actually go missing

The triggers fire on *slot-kind changes among successfully produced slots*, and the
bumper is *written by the Writer at production time*. Five feed-side facts, all in code:

1. **Same-kind runs produce no joins at all.** `lastType` starts at −1, and
   `joinsCarryBumper(−1, x)` is false, so the first slot never gets a join bumper
   (only the boundary bumper precedes it). Every consecutive NEWS→NEWS pair — the
   dominant adjacency in the schedule (§1.3) — is bumper-free by rule. Hour 7
   (4×NEWS) can contain exactly **one** bumper in total: its boundary bumper.
   Hour 4 (NEWS, NEWS, STORY, NEWS): joins at NEWS→STORY and STORY→NEWS only.
2. **`lastType` advances only on success.** If a slot fails (dry pile, dry bank, no
   stocked video, Writer null), no bumper logic is harmed — the bumper for the *next*
   kind change is still attempted — but a chunk in which most slots fail collapses to
   boundary bumper + the items that did stand, in sequence, with few kind changes
   among the survivors. Supply failure (§8) therefore *sounds like* bumper failure.
3. **`produceBumper` fails silently in three places** (6210 `PlaybackService.java:3698-3750`):
   `writer == null || !writer.hasAnyKey()` → return; `writer.writeBumper(task)` returns
   null → return; the text repeats a previously claimed bumper text twice → `text = null`
   → return, "the join stands bare". No status, no diagnostic, no retry beyond the one
   re-write. The bumper shares the Writer lanes with every segment in the chunk, and it
   is produced *first* (boundary) and *interleaved* — under lane trouble the joins are
   exactly the writes with the least protection.
4. **Resumed chunks never re-open.** Under 6.19 queue retention (present in 6190 already),
   a chunk restored from `programme-queue.txt` with any items standing skips its boundary
   bumper (6210 `:3628-3630`), and its already-done slots are skipped — the bumpers that
   stood in its first life stand in its item list, but no new join bumpers are produced
   for slots filled on resume beyond the `lastType` walk of the resume pass.
5. **The retry sweep misplaces bumpers.** A bumper produced in the sweep is appended at
   the chunk's tail (see §2.4), and its trigger compares against the last *successful*
   type, not the retried slot's predecessor — so a retried slot's bumper can be both
   wrongly triggered/suppressed and wrongly placed (it airs after the last slot, not at
   its join).

**Verdict:** the bumper *mechanism* was never removed, broken or bypassed between 6190
and 6210. What the code predicts is *sparse* bumpers — by schedule shape (fact 1), by
silent Writer failure (fact 3), and by supply collapse thinning the kind changes
(fact 2) — not *zero* bumpers in a healthy run. **Why Ben heard none at all on
2026-12-21 is therefore only partly explained by the code; the remaining distance —
e.g. whether `writeBumper` was in fact returning null / duplicate on his phone, or
whether the chunks he heard were resumed chunks — is UNKNOWN from the code alone.**
No log or diagnostic in the tree records bumper production outcomes.

---

## 4. Presenter-link production and what it reads

`producePresenterSlot`: 6190 `PlaybackService.java:4282-4341`; 6210 `:4414-4478`.
6210 changes are only the 6.20 edition-data substitutions (`chunk.broadcast`,
`chunk.edition`, opening hour 0 **or 12**, next-hour `% 24` instead of `% 12`).

What it reads — exhaustively:
- `slot.refVideo && videoBox[0] != null`: the **title only** of the video chosen earlier
  in the same chunk. The task explicitly forbids going beyond title/theme: "do not
  invent anything it said or showed" (6210 `:4427-4439`).
- `slot.minute == 0` (and hour 0/12): the opening form.
- `slot.minute == 55`: the next chunk's **name only**, from `CHUNKS[(hour+1) % 24]`.
- Otherwise: `slot.brief` + chunk name + the programme brief
  (`ProgrammeSchedule.briefFor(chunk, slot)` — broadcast name, chunk name, chunk theme =
  the concatenated slot briefs, and the slot's own brief; 6210 `ProgrammeSchedule.java:270-295`).

What it never reads: **the items actually produced for the preceding or following
slots — no story titles, no gists, no produced text, no pile.** There is no code path
anywhere in any tree that writes a link *between two specific pieces of content*
("now we're going to switch gears and talk about space" as a transition out of the
previous story into the next one). The only transition-shaped writing in the station is
(a) PRESENTER slots, which are schedule-fixed and content-blind as above, (b) bumpers,
whose task text limits them to station/programme/hour identity in 6–25 words
(§3), and (c) the video slot's own intro/outro pair (§4.1).

### 4.1 The video slot's links (the one content-adjacent link that exists)

`produceVideoSlot` (6210 `PlaybackService.java:4238+`; 6190 `:4123+`) writes, beside the
video item: a light intro and outro, and — when a transcript stands — a dark intro,
narrated telling and outro. All are written from a synthetic `Story` whose gist is
`"A video of about N minutes, titled \"…\""` (6210 `:4295-4305` region in the diff;
title + duration only), with the same "from its title alone; do not invent anything it
contains" instruction. In 6210 the transcript comes from the pool entry the Gatherer
stocked (`videoEntry.transcript`, `:4312+` in diff terms); in 6190/6200 it was fetched
live at production time (`Captions.fetchTranscript(pick.id)`).

**Verdict:** presenter intros of the kind Ben remembers ("now we're going to switch
gears…") **cannot be produced by this code in any of the three trees** — not because a
build removed them, but because no producer is ever given the two pieces of content a
transition joins. What the schedule calls PRESENTER is a fixed slot written from briefs
and titles. This symptom is explained by the code, in all three trees equally; 6.20/6.21
did not change it.

---

## 5. The cast — and cast interaction

### 5.1 What exists

- A **voice roster**, not a cast of characters: `PhononVoices.java:68` `ROSTER` —
  rows of {name, catalogue id, group}, Harper first (`PhononFiles.java:35`
  `HARPER_NAME = "Harper"`). Two picks exist: `hostPick` and `guestPick`
  (`PhononVoices.java:187`, `:201`), settable in the Setup drawer
  (6210 `SetupDrawer.java:425-546`, `:1492-1620`).
- Voice *assignment* rules in production: host voice (`"-1"`) for ordinary segments;
  `guestOverride()` for bulletin segments (6210 `PlaybackService.java:3981`),
  for alternating bumpers (`:3749`), and in the free stream's bulletin turn (`:3123`).
  That is the entire extent of "two voices": **the same single-authored text, read in a
  second voice.** The Writer task for every segment, link and bumper is written in one
  voice, addressed to one writer persona ("You are the presenter…", "You are the
  intake judge…" etc.); no task ever names a character, gives a character a stance, or
  asks for a reply to another character.
- The word "cast" appears in code only in comments: `Bumpers.java:19` ("Phonon speaks
  them in the standing cast") and `produceBumper`'s comment (6210
  `PlaybackService.java:3687-3690`: "spoken in the standing cast, the host and the guest
  character alternating as Ben's original bumper idea had the character voices between
  stories").

### 5.2 What does not exist

**Cast interaction — two personalities discussing a piece of content — does not exist
in any of the three trees, in any form.** Searched exhaustively (`discuss`,
`conversation`, `dialogue`, `persona`, character names, multi-speaker task construction)
across all `.java` files in 6190, 6200 and 6210: there is no data type for a character
(no name/personality/prompt per voice beyond the Phonon catalogue row), no production
path that takes a produced item as input to a second, differently-persona'd write, no
turn-taking, no segment type for discussion. The nearest shapes are (a) the video
presenter's commentary slot (§4 — single voice, title only), and (b) guest-voice
bulletins (same text discipline, second voice).

**Verdict:** against the Overview's pillar — cast members with jobs *interacting with
each other based on the content* — the code delivers: Scout (gather, §8), Producer
(told book, §6), Writer (all writing), Speaker/Phonon (one host + one guest voice).
That is a *newsroom pipeline*, not a cast. The interaction pillar is not degraded in
6210; **it was never built in any tree examined.** This is the single largest gap
between the being and the working found in this investigation.

---

## 6. The told register (exact + event doors)

Two separate books exist in all trees, and they do not share marks:

- **`Producer`** — the news/story book (`told-register.txt`, shelf or private folder).
  6190/6200: `Producer.java:81`, `validate` at `:366`, `isTold` at `:408`, `markTold`
  at `:426`. 6210: same class at `Producer.java:104`, `validate :395`, `isTold :448`,
  `markTold :591`, plus the new event door (below).
- **`ProgrammeRegister`** — the programme's own book (`programme-told.txt`):
  post IDs and video IDs only (`ProgrammeRegister.java:136-170`: `toldPost`,
  `toldVideo`, `markPost`, `markVideo`). Byte-identical in all three trees. Used by the
  STORY path (`markPost` at 6210 `PlaybackService.java:4199`) and the VIDEO path
  (`markVideo` at `:4398`). **Stories told as Reddit posts and videos aired are never
  entered in `Producer`'s book, and news stories are never entered in
  `ProgrammeRegister`** — the two books cannot catch each other's repeats.

### 6.1 The doors, 6190/6200

Exactly two, in order, in both `validate` and `isTold`: (1) normalised exact title
(`titleKey`), (2) exact source link. The class header (6190 `Producer.java`, the 2.9
law) states this is deliberate: "Past those two checks the candidate is accepted; no
resemblance is measured and no lane is consulted." **A wire story re-headlined by a
second outlet — different title, different link, same event — passes both doors by
design.** Marking: `markTold` is called at *write* time in `produceNewsSlot`
(6210 `:3985`, `:4018`; same in 6190), i.e. when a segment is produced, not when it
airs — the fact 6.19's queue retention then has to work around (§9).

### 6.2 The event door, new in 6210 only

6210 `Producer.java:468-588` (Leg 4 of the Scout Rework):
- `eventMatch` (`:518-536`): titles match if shared significant tokens ≥ 3 **and**
  ≥ 60% of the smaller title's token set; or ≥ 2 shared and ≥ 45%, **with** gists
  confirming at ≥ 6 shared and ≥ 90% of the smaller gist set.
- Asked in `validate` (third, after title and link, `:411-419`) and in `isTold`
  (`:462-465`), and used at Gatherer intake for batch dedupe
  (`Gatherer.java`, `intakeMechanical`) and by `Pools.drawPile` via `Scout.dropTold`.
- The code's own header (`Producer.java:491-517`) names its limits in advance:
  two *different* earthquakes in USGS formula stand at "4 of 7 on titles and do not
  match" — **deliberately**; and "a wire's own-words headline on the same quake as the
  Survey's formula does not match, and that miss is the door's known price, named here
  rather than tuned away."
- The door exists **only on the `Producer` path** (feeds/Asks items that become
  `Scout.Story`s). Bank stories (§8) are constructed in `produceStorySlot` with
  `item.id = -1` and never pass `validate`; videos and bumpers likewise never see it.

**Verdict:** in 6190/6200, "six tellings of the same fire" is fully explained: two doors,
both exact, re-worded syndication passes. In 6210 the event door narrows the news path
but (a) its thresholds are conservative by its own admission, (b) it does not cover the
story/video paths, and (c) it operates per-*event-token-overlap*, so a fire reported by
an instrument (EONET/BC Wildfire), a wire, and GDELT under three differently-worded
titles can still stand three times. Whether Ben's six tellings came through the news
path below threshold, or through a path with no door at all, is **UNKNOWN** without the
phone-side register/gather record.

---

## 7. The fill (6.16 FILL THE CHUNK)

Present and byte-identical in all three trees (it landed in 6.16, before 6190):
- `ProgrammeSchedule.spanMinutes` (6210 `:773-784`): a slot's span = next slot's minute
  − its own; last slot → 60. Same-minute successors (the two-kind bullets) → span 0.
- `targetWords` (6210 `:805-813`): NEWS/STORY only; `span × 140` (`WORDS_PER_MINUTE`,
  `:83`). PRESENTER/MUSIC/VIDEO carry no target.
- `fillWantsMore` (6210 `PlaybackService.java:4100`-region, `wordCount`/`fillWantsMore`
  after `produceNewsSlot`): under a target, produce another segment while
  `words < targetWords`, regardless of the schedule's old `count`; with no target, the
  count rules.
- `produceNewsSlot` fill loop (6210 `:3950-4025`): segment after segment drawn **from
  the one pile this slot drew**, each `validate`d and `markTold` as written, until the
  target stands or the pile runs dry. Bulletin slots fill in two-story segments.
- `produceStorySlot` fill loop (6210 `:4110+`): pick after pick from the bank, same law.
- Indicator: `noteChunkProgress` / `ProgChunk.readyMinutes()/neededMinutes()`
  (6210 `:4504-4508`) — minutes, not slots (6.16 item 4).

Three structural consequences, all visible in the code:

1. **The fill is per-slot and per-pile.** A slot fills *itself* from *its own* strand's
   pile; nothing redistributes minutes across slots or strands. A dry strand leaves its
   slot short and its minutes silent (the bed covers them at air time — the director
   has no story fallback in programme mode; cf. the gap investigation).
2. **The fill amplifies whatever the pile is.** `Pools.drawPile` caps a pile at 12
   stories, ≤ 4 per source (6210 `Pools.java:379-396`, `Scout.PILE_MAX/PILE_PER_SOURCE`).
   A 20-minute NEWS slot at 140 wpm wants ~2,800 words ≈ 6–9 segments; if the capped
   pile is dominated by one wire or one instrument, the fill will air that wire's items
   **back-to-back inside a single slot**, with no bumper (same slot, same kind — §3.2.1),
   no presenter (no slot boundary), and no interleaving or adjacency rule anywhere in
   the code. There is no per-chunk cap on items from one source or one instrument in
   any tree; 6210's only such cap is at *gather intake*, per shelf
   (`Gatherer.INSTRUMENT_CAP = 2`, `Gatherer.java:172`, applied `:802`) — two USGS
   items per shelf per gather may still stand, may be drawn into the same slot by the
   fill, and bulletin cycles restock the sicamous shelf on their own clock
   (`Gatherer.gatherBulletins`).
3. **The fold defeats the fill.** A NEWS/STORY slot fed even one folded item returns
   filled (§2) and never reaches its fill loop — a resumed/retained hour can therefore
   air far under its minutes while every slot reports "filled". In stated 6.19 scope;
   the interaction with 6.16 is nowhere named in either build's code comments.

**Verdict:** the fill works as coded in all three trees. It is also, as coded, a
ticker-amplifier: given a shallow, skewed pile it produces long same-kind, same-source
runs with no joins — which is the texture Ben described.

---

## 8. Pools / gather supply in 6210 (and what it replaced)

### 8.1 6190/6200: production gathers live

- NEWS: `Scout.gather(strandName, prod)` called **inside** `produceNewsSlot`
  (6190 `PlaybackService.java:3908`-equivalent) — parallel feed fetch, Asks merge,
  sort freshest-first, told drop, CBC fallback if the general pile is dry, cap 12/4 —
  all at production time, per slot.
- STORY: `Mirror.fetchPosts(sub, FETCH_LIMIT)` live per pick, `Mirror.pickPost`
  (longest untold post clearing the floor).
- VIDEO: `VideoFind.search(...)` live per slot; transcript `Captions.fetchTranscript`
  live per pick.
- Asks (6.18, in both): `Asks.java` (1,578 lines, byte-identical in all three trees) —
  ten Asks: GDELT, Wikipedia daily three, USGS, NOAA SWPC, NASA EONET, DriveBC,
  BC Wildfire, Avalanche Canada, Open-Meteo, plus CBC as fallback-only
  (`Asks.java:38-57`, `asksFor :119`, `cbcFallback :164`, GDELT pacing
  `GDELT_MIN_GAP_MS :102`).

### 8.2 6210: production fetches nothing — the Scout Rework

This is the largest single change in the three trees, and it is in 6.21's *stated* scope
(`SYNC-FM-SCOUT-REWORK-SCOPE-2026-12-21.md`; build report §10). Mechanics:

- `Scout.java` shrinks 1,037 → 762 lines: `gather/gatherFeeds/fetch/parse`, the silence
  budget and the CBC fallback are **erased from the class** (6210 `Scout.java:153-176`
  header). What remains: `Story`, the strand registry/catalogue, and the pure pile
  helpers (`dropTold`, `capPile`, `steerByTheme`, filter/sort).
- New `Gatherer.java` (1,240 lines) is the station's only fetcher, on its own thread
  (started in 6210 `PlaybackService.java:1246-1285`). Rhythms (`Gatherer.java:179-182`,
  `runLoop :230-290`): switch-on gather (bulletins, daily, bank pull); daily gathers at
  hours {5, 13, 21}; bulletin cycles for the sicamous Asks; weekly bank pull.
  Both production loops **wait for the first gather** before producing anything
  (`Gatherer.awaitFirstGather`, called at 6210 `PlaybackService.java:2548` and `:3494`).
- New `Pools.java` (498 lines): stock under a shelf name in `pools.txt`. Expiry
  (`Pools.java:243-250`): DAILY entries die at the **second** daily gather after their
  own (with gathers at 5/13/21, stock lives roughly 8–16 hours); BULLETIN entries die at
  the **next** bulletin cycle. `drawPile(shelf, book)` (`Pools.java:379-396`): unexpired,
  freshest first, `dropTold` (now including the event door), cap 12 / 4-per-source.
  **Draw removes nothing** — the same stock can be drawn by the free stream and by
  successive programme slots; only the book (at write time) stops a second telling.
- `produceNewsSlot` now does `Pools.drawPile(strandName, prod)` and returns `false`
  (slot unfilled) on a dry shelf (6210 `PlaybackService.java:3920-3925`). No live
  fallback of any kind stands behind a dry shelf in programme production.
- Intake judgment, new in 6210: `Gatherer.intake` (`Gatherer.java:750+`) — mechanical
  gate (admin items out: titles containing "prescribed fire"/"prescribed burn",
  `isAdmin :894`; batch event-dedupe via `Producer.eventMatch`, stronger gist wins),
  then a **lane judge**: one Writer-cascade call per shelf per gather
  (`Gatherer.LaneJudge :917+`, `Writer.callForJudge`, new in 6210 `Writer.java:381+`)
  asked to KEEP/DROP each candidate against the shelf's theme; an unreadable or absent
  verdict leaves the mechanical gate's word standing. Then the instrument cap (2 per
  shelf per gather, above).
- STORY supply: `Mirror.java` deleted. New `Bank.java` (297 lines): entries parsed from
  `reddit-bank.md`; `produceStorySlot` walks the slot's subreddits in order over the
  **local bank file only** and takes `Bank.pickFrom(bank, sub, toldPosts, floor)`
  (6210 `PlaybackService.java:4133-4165`); dry bank → slot stands short, pool event
  noted, **no live fetch behind it**. The bank file itself is pulled weekly by the
  Gatherer from `Bank.PULL_URL` (`Gatherer.pullBankIfStale :644+`).
  **The bank of record behind this build is the 2026-12-21 harvest, which landed
  short: 6 entries, all r/LetsNotMeet, every other subreddit 0**
  (`reddit-bank/HARVEST-LOG.md`, closing summary ~17:08 MST: Arctic Shift down all
  session, PullPush 429 after one page, Reddit 403). Every STORY slot whose subreddit
  list does not include LetsNotMeet — i.e. most of them (see §1.2: subs include
  ThetruthIsHere, HighStrangeness, Glitch_in_the_Matrix, Paranormal, confessions,
  InternetMysteries, AskScienceDiscussion, NoSleep, UnresolvedMysteries, singularity,
  LocalLLaMA) — **draws on an empty shelf in 6210 and stands unfilled**, where 6190/6200
  fetched the mirror live at production time.
- VIDEO supply: search moved to the gather (`Gatherer.gatherVideos :558+`); production
  draws `Pools.drawVideo(videoQuery, …)` and fails the slot if nothing was stocked for
  that query (6210 `PlaybackService.java:4241-4265` region).

**Verdict:** 6.21 replaced "fetch at the moment of need, per slot" with "fetch on a
fixed rhythm, into stock that expires on gather counts". Every failure mode Ben heard —
thin hours, missing kinds, programme not visibly shaping choice — has a direct supply
reading in 6210 that did not exist in 6190: if the gather stocked little, or stocked it
under a different shelf name than the slot's strand, or the stock expired before its
hour, production stands the slot short and **fetches nothing**. The programme's shaping
of *choice* in 6210 is: shelf name = slot strand (exact string), then `steerByTheme`
re-orders the drawn pile by chunk-theme word overlap (unchanged helper), then the fill
walks the pile in that order. That is the whole of it.

### 8.3 The harvest grind (Ben's "half an hour in one subreddit for six stories")

That symptom belongs to the *offline* harvest that produced `reddit-bank.md`, not to
any code in the three trees (the in-app gather never touches Reddit in 6210; in
6190/6200 the mirror walk is per-slot and bounded by `Mirror.FETCH_LIMIT`). The harvest
record itself (`reddit-bank/HARVEST-LOG.md`) shows the grind's shape: sequential
per-subreddit attempts, every door failing (Arctic 500, PullPush 429, Reddit 403),
retried across ~70 minutes and two restarts, ending with 6 entries from the single
window in which PullPush answered. The code-level consequence for the station is §8.2's
dry bank. Why the harvester kept grinding dead doors instead of stopping is a
briefing/procedure question (Stage 1d's subject), **not explainable from the app code —
UNKNOWN in this account's terms.**

---

## 9. Queue / queue retention

Present in 6190 already (6.19, "THE QUEUE KEEPS") and unchanged in structure through
6210. `QueueStore.java` (473 lines, byte-identical in all three trees) persists
`programme-queue.txt`: standing chunks (hour stamp, schedule index, complete flag,
directed/consumption point, slot-done record, items with their fold identity), the
voice queue's untaken segments, and the fold pool.

Mechanics (6210 `PlaybackService.java`, same in 6190):
- `persistQueue` (`:3338+`) on production landing, fold takes, director handovers,
  voice takes, and at stop. Programme-only; a free-stream run writes nothing.
- `snapshotQueue` (`:3363+`): a chunk whose hour has passed is **harvested** —
  unaired items from its consumption point onward join the fold pool if they
  `foldMatches` (kind NEWS/STORY/VIDEO/MUSIC + same strand), and the chunk leaves the
  store. **Presenter links and bumpers never fold** (`foldMatches`, `:3265-3285`:
  "A presenter link was written against its own hour's content and a bumper is a join;
  both resume only in their own hour").
- `restoreQueue` (`:3418+`): at programme start, current/future chunks resume with
  items after their consumption point, slot-done record intact, incomplete ones marked
  `resumed`; past chunks fold as above; voice segments re-queue ahead of new work.
- The told-marking tension: items are `markTold` at *production* (§6.1), so an item
  that is written, retained, and folded into a later hour was already "told" in the
  book before it ever aired — retention keeps the *text*, and the fold re-airs it
  without re-validating it (fold takes bypass `validate` entirely; §2). A folded item
  therefore cannot be caught by the event door or any door in its second life.

**Verdict:** queue retention does what its paper said — written-but-unaired work is no
longer burned on stop. Its side effects are real and in the code: resumed chunks skip
their boundary bumper (§3.2.4), folded items short-circuit the fill (§7.3), and folded
items bypass every told door on re-air (§6). None of these interactions is named in the
6.19 or 6.21 code comments.

---

## 10. Band-Aid Census

Compiled from the build reports in `~/workspace/night-service/SYNC-FM-*-BUILD-REPORT-*.md`
(plus the scope names they cite). "Band-aid" here = a build whose stated purpose was to
patch, correct, re-base, reverse, retire or strip a mechanism an earlier build had
installed — the fork's evidence. Feature builds with no corrective element are omitted.

| Version | Date | Kind | What it patched / reversed / retired |
|---|---|---|---|
| 2.1 | 2026-12-17 | mid-flight correction | Plan's thing 2 re-dispatched mid-build; per-feed ≥3-wins rule retired by the correction |
| 2.3 | 2026-12-17 | mechanism replacement + bench re-base | Grey/judge machinery installed (Producer.judgeContext, register v2); 2.2's GreySuppressionBench "re-based on the new decision path" |
| 2.5 | 2026-12-17 | fix-only build | Mouth-sync fix only, on Ben's defect report on 2.4 |
| 2.6 | 2026-12-17 | reduction / retirements | "The reduced chain"; DemandBench, DeckBench, DiveCycleBench retired with their mechanisms |
| 2.9 | 2026-12-17 | reversal by stripping | "Strip the doorway": the 2.3 judge/resemblance machinery removed whole; Producer reduced to exact title + link doors; 2.3's retired measure bench-side only |
| 3.1 | 2026-12-18 | correction + retirement | Drawer scope corrected by Ben ("Recoloring the setup page isn't the theme"); SetupActivity retired/deleted |
| 3.5 | 2026-12-18 | re-base / revert | Built on the **3.3 base, discarding 3.4 whole** ("Nothing of 3.4's machinery carries") |
| 3.6 | 2026-12-18 | correction build | Carries "the correction (scope §3.3 — Alex's finding, from his first-hand read of the 3.4 code)" |
| 3.9 | 2026-12-18 | diagnostic build | Diagnostic only, to convict the told-window fault the cycle trace found |
| 4.0 | 2026-12-18 | order reversal | Told-check order reversed (check before cap) — the fix 3.9's diagnostic scoped |
| 5.1 | 2026-12-19 | optimisation + retirement | StackBench retired whole (−14 checks) with its seam |
| 6.1 | 2026-12-19 | fix-only build | "The corner indicator fix" on 6.0 |
| 6.3 | 2026-12-19 | fix-only build | "Fix the voice fetch" — one change, on Ben's tap |
| 6.5 | 2026-12-19 | bare-pipeline reduction | Suite arithmetic "665 − …": benches/mechanisms stripped to the bare pipeline |
| 6.6 | 2026-12-19 | correction | Dry-mark mechanism removed; BarePipelineBench reworked, its dry-mark section retired with the mark |
| 6.9 | 2026-12-19 | removal | Device voice `pump()` removed whole |
| 6.10.1 | 2026-12-19 | correction build | Facelift correction on 6.10, same day |
| 6.10.2 | 2026-12-19 | correction + amendment | Icon replacement plus a face amendment, same day |
| 6.12.1 | 2026-12-20 | fix build | "TWO FIXES" on 6.12 |
| 6.12.2 | 2026-12-20 | replacement + retired pins | Video layer replaced; "the pins that pinned the [old layer] retired by name"; in-page video state removed whole |
| 6.12.3 | 2026-12-20 | fix build | Own-origin fix: `VideoLayer.REFERER` removed whole; 7 benches retired, 10 added |
| 6.14 | 2026-12-20 | reduction build | The audit-driven reduction: 16,162 → 14,831 lines (per MEMORY/record); retired names enumerated in the report; two audit claims corrected by the code |
| 6.15.1 | 2026-12-20 | **RE-BASE** | "THE PLAY ROAD, RE-BASED": 6.15.0 discarded, rebuilt on the phone-proven **6.14 tree** under Ben's revert ruling of 12:40; card 06 retired whole again on the new base |
| 6.15.2 | 2026-12-20 | **correction build** | "THE CORRECTION": card-04 header fix only, on Ben's tap ("fix the card 04 header") |
| 6.17.1 | 2026-12-21 | correction build | "SPORTS REMOVED — small correction build": §7 sports block removed whole from Scout's catalogue the same day 6.17.0 shipped it |
| 6.19 | 2026-12-21 | bundled fix | Queue retention **plus mouth-sync in one build** — the 2.5 defect class returning four days later; speaking push retired for the voice-level push |
| 6.20 | 2026-12-21 | retired pin | FirstNotesBench §2's BROADCAST_NAME pin retired (constant replaced by edition data) |
| 6.21 | 2026-12-21 | **reversed pin + erasures** | DoorwayBench §(c) **REVERSED by Leg 4** (the 2.9 exact-doors-only fixture inverted by the new event door); Mirror and its pins (address pin, stickied-pass pin) retired with the Mirror; live-gather calls erased whole from Scout and production |

Counts: of the ~55 build reports from 2.1 to 6.21, **at least 25 are corrective in
whole or in stated part** — including two full re-bases/reverts to an earlier tree
(3.5 → 3.3; 6.15.1 → 6.14), one mechanism installed and stripped within two days
(2.3 judge → 2.9 strip), one fixture formally reversed by a later build (DoorwayBench
§(c), 2.9's law → 6.21 Leg 4), and one defect class (mouth-sync) fixed at 2.5 and
fixed again at 6.19. Three builds in a single day were corrections to that same day's
builds (6.10.1, 6.10.2 on 2026-12-19; 6.12.1/6.12.2/6.12.3 sequence on 2026-12-20;
6.17.1 on 2026-12-21).

---

## 11. Ben's symptoms, judged against the code

| Symptom (2026-12-21) | Explained by the code? | How / why not |
|---|---|---|
| Feels like a news ticker, not a broadcast | **Yes** | NEWS = 51% of slots (§1); fill airs one pile's items back-to-back inside a slot with no joins (§7.2); presenter/music/video are the minority in most hours (§1.2) |
| No bumpers between stories | **Partly** | Triggers and playback are intact (§3.1); bumpers are sparse by schedule shape, silent on Writer failure, skipped on resumed chunks, misplaced in the retry sweep (§3.2). *Zero* bumpers in a healthy run is not predicted — the last distance is UNKNOWN (no bumper-outcome logging exists) |
| No presenter intros / "switch gears" transitions | **Yes, fully** | No producer is ever given the two contents a transition joins; PRESENTER slots are fixed, brief-driven, and read at most a video *title* (§4). True in all three trees |
| Earthquakes back-to-back | **Yes** | No adjacency/interleave rule exists anywhere; different quakes pass the event door *by its own stated design* (6210 `Producer.java:491-517`); the fill can air a capped pile's instrument items consecutively inside one slot; the only instrument cap is 2/shelf/gather at intake (§§6–7) |
| Six tellings of the same fire | **Partly** | 6190/6200: exact doors only — re-headlined syndication passes by design (§6.1). 6210: event door covers only the Producer path, at conservative thresholds, with a named known miss; bank/video/fold paths bypass it (§§6.2, 9). Which path Ben's six took: UNKNOWN without phone-side records |
| Programme not visibly shaping choice | **Yes (6210)** | Choice = shelf-by-strand draw + theme-word re-ordering of one capped pile (§8.2); in 6190/6200 choice = live gather per slot steered by the same theme helper. Nothing else in any tree lets the hour's theme exclude, sequence or frame items |
| Harvest agent burned ~30 min in one subreddit for six stories | **Not from app code** | The grind is in the offline harvest record (dead doors retried ~70 min; §8.3). Its *consequence* is in the code's world: the 6210 bank ships effectively empty for 11 of 12 subreddits, so most STORY slots stand unfilled |

---

## 12. Every mechanic whose behaviour changed, 6190 → 6210, and whether it was in stated scope

| Mechanic | Changed in | Stated scope? | Change |
|---|---|---|---|
| Schedule: 12 → 24 chunks; clock %12 → %24 | 6.20 | Yes (Daylight Hours encoding paper, legs 1–2) | §1 |
| Edition/broadcast name as data | 6.20 | Yes (leg 2) | §§1, 3, 4 |
| Music slot length: fixed 240 s → span seconds | 6.20 | Yes (leg 4) | §2 |
| Topics: "true crime"/"history" seeds; topics.txt importer | 6.20 | Yes (leg 3; importer = Ben's same-day addition per report) | §1.3 |
| NEWS supply: live `Scout.gather` per slot → `Pools.drawPile` | 6.21 | Yes (Scout Rework Leg 1) | §8 |
| STORY supply: live Mirror → local Bank file | 6.21 | Yes (Leg 6) | §8 |
| VIDEO supply: live search + captions → gather-stocked pool | 6.21 | Yes (Legs 1–2) | §8 |
| Gather: at production → Gatherer thread, fixed rhythms, both loops wait for first gather | 6.21 | Yes (Legs 1–2) | §8 |
| Intake: lane judge (KEEP/DROP) + admin drop + batch event-dedupe + instrument cap 2 | 6.21 | Yes (Legs 3, 5) | §8 |
| Told register: third (event) door in validate/isTold/dropTold | 6.21 | Yes (Leg 4) | §6 |
| Writer: `callForJudge` door added | 6.21 | Yes (Leg 3) | §8 |
| Diag: gather record + pool events added | 6.21 | Yes (Leg 7) | — |
| Bumper triggers, produceChunk, retry sweep, fold-first rule, presenter production, director/playback, QueueStore, ProgrammeRegister, Bumpers | — | **Unchanged** | §§2–5, 9 |
| `VideoLayer` origin string, build lines | 6.20, 6.21 | Version mechanics only | §0 |

**Silent changes found: none in the code diff itself** — every code change 6190→6210
traces to the 6.20 or 6.21 stated scopes as recorded in the code headers and build
reports. The damage is not silent *changes*; it is **unnamed interactions between
stated changes and standing mechanics**: fold vs. fill (§7.3), fold vs. every told door
(§9), resumed chunks vs. boundary bumpers (§3.2.4), dry-bank/dry-shelf supply vs. a
schedule that assumes its slots can be filled (§8.2), and an event door whose own
header concedes the two cases Ben actually heard (§6.2). No build report examined
names any of those five interactions.

---

## 13. Headline findings (for the Account's front page)

1. **The cast interaction pillar was never built.** Voices exist (host + guest); characters,
   personas and any discussion-of-content production path do not, in any tree (§5).
2. **Presenter transitions of the kind Ben remembers cannot be produced by this code.**
   No producer ever sees the content on either side of a join (§4).
3. **Bumpers were never removed.** Their triggers, production and playback are identical
   6190→6210; their *sparseness* is designed into the schedule's same-kind runs and
   their *silence* into produceBumper's unlogged early returns (§3).
4. **6.21 replaced the station's supply architecture whole** — live per-slot fetching
   became fixed-rhythm stocking into expiring pools, a bank file that the harvest had
   stocked with 6 entries from one subreddit, and pool-drawn video — while the schedule
   and production flow stood still (§8). Most of what Ben heard on 2026-12-21 is that
   substitution, audible.
5. **The told system is two books and, from 6.21, three doors — on one path only.**
   The event door's own comments concede different-earthquakes and wire-vs-formula
   misses; bank, video and folded items bypass it entirely (§§6, 9).
6. **The fill fills a slot from its own pile or not at all**, and amplifies pile skew
   into back-to-back same-source runs; the fold can also satisfy a slot with a single
   retained item and cancel its fill (§7).
7. **The band-aid census (§10): ≥25 of ~55 builds corrective in whole or part, two
   re-bases to earlier trees, one install-and-strip within two days, one bench fixture
   formally reversed, one defect class fixed twice.** The lineage's problem is
   enumerable in the reports themselves.

---

## 14. THE FORK — the proposal (Ben, 2026-12-21 17:25–17:27)

Ben's words: "We either go back to the very very start of the signal and correct it, or we take this new scope and our template and we build it the way as intended." His leaning is the rebuild, on DEBUGGABILITY: with over 60 versions there have to be underlying issues and band-aids "that we're never going to be able to troubleshoot and debug" — a clean build holds a finite, enumerable set of decisions. His checkpoint stands: he sees these findings first. This section is the proposal; nothing here is a build order.

### What this account establishes that the fork turns on

- The two largest gaps are ABSENCES, not defects: cast interaction was never built in any tree (§5), and content-aware presenter transitions cannot be produced by any producer in any tree (§4). Correcting the existing line does not fix an absence by correction — it adds the pillar onto a 21,560-line tree whose interactions are already going unnamed (§12).
- The 6.21 supply substitution (§8) is in stated scope and recent — its failure modes (dry shelves, expiring stock, an effectively empty bank) are enumerable and could in principle be corrected in place.
- The band-aid census (§10): at least 25 of ~55 builds corrective in whole or part; two re-bases to earlier trees (3.5→3.3, 6.15.1→6.14); one mechanism installed and stripped within two days (2.3 judge → 2.9); one bench fixture formally REVERSED (DoorwayBench §(c)); one defect class fixed twice (mouth-sync, 2.5 and 6.19). No silent code changes were found — the lineage's problem is unnamed interactions between stated changes, which is exactly the class of fault that does not stay enumerable as a tree grows.
- This is the third from-scratch restart on this project, due to scope drift (Ben, 17:27, recorded at his word). What this restart has that the earlier ones didn't: the scope compiled and the picture checked BEFORE any build — the Overview and the Compilation precede the code this time.

### Road A — go back to the start of the signal and correct the existing line

The honest case: the working core is real and phone-proven at points (6.9 on air, 6.13 programme running, 6.12.3 video playing, the fill indicator live). The 6.21 supply faults are concrete and correctable. Nothing already proven is thrown away.
What it costs: the cast pillar and content-aware links must be built INTO the existing tree, on top of produceChunk, the fold, the two told books, and the pool architecture — every one of the five unnamed interactions in §12 stays live underneath the new work, and each new mechanic adds its own unnamed interactions to a tree nobody can fully enumerate. The census says this is the road that produced 25 corrective builds.
What it risks: the fourth restart, later, at higher cost — Ben's stated fear: "no matter what we do it's just going to keep breaking."

### Road B — rebuild to the Machinery Document

The honest case: the rebuild assembles the EXISTING mechanics as intended under the Overview/Compilation, builds TO `SYNC-FM-MACHINERY-2026-12-21.md` and nothing else, face from Ben's template — never new invention, never a redrawn face. The cast, their jobs, and their interaction are in the machine from the first line instead of bolted on. Every decision in the new tree is one the Machinery Document names, so the tree stays debuggable — Ben's own reason. The benches (which encode his rulings) and the scope papers carry over as the rebuild's test suite and spec; what is discarded is the accumulated CODE, not the learning.
What it costs: the phone-proven whole must be re-earned — a rebuild has no on-air proof until it airs, and the lineage's proven pieces (Phonon path, own-origin video, fill, queue retention) must each be re-proven on the phone in the new tree. It is the larger single piece of work.
What it risks: a rebuild scoped loosely becomes restart number three repeating itself. The guard is the one Ben already set: the Overview checked, the Compilation complete, the Machinery Document as the sole spec, and no improvisation by any hand.

### Remmy's recommendation: Road B — the rebuild

Reasons, from this account's evidence: (1) the fork's deciding gaps are absences (cast interaction, content-aware transitions) — a correction road still has to BUILD them, so "correct what exists" does not avoid building; it only chooses the worse foundation to build on. (2) The census is the record's own verdict: a quarter-century of builds, ~45% corrective, with interactions going unnamed even in honest build reports — the tree's decision set is no longer enumerable, which is Ben's debuggability test, failed on evidence. (3) The one thing a rebuild usually loses — the settled scope — is this time written down first: Overview, Compilation, Machinery Document. That is the difference Ben named between this restart and the two before it.

### Decisions awaiting Ben (named, not improvised)

1. The fork itself: Road A or Road B.
2. If Road B: the UNSETTLED parts in the Machinery Document (each marked there) — notably interaction-segment length, and where presenter profiles live (tree vs. station home file).
3. Bumper outcome logging: the account could not close the last distance on "zero bumpers heard" (§3) because no tree records bumper production outcomes. Whether the rebuild carries that diagnostic is Ben's call at the ruling.

*End of the Account. Stage 2 (building) HOLDS for Ben's ruling on the fork.*

---

*Corrections (2026-12-21, Alex's examination, incorporated by Remmy's hand): §1.3 — the NEWS share now reads 50.9% overnight (27/53) and 48.0% combined (49/102), replacing the combined "51%" as first written; the presenter distribution now reads 14 hours with zero presenter slots, 10 with exactly one, none with more, replacing "14 of 24 hours have zero or one." Neither correction touches the account's findings. Alex's honesty note stands against this account's own census: the 25-of-55 band-aid count is a report-based count, not independently established by the documents alone.*
