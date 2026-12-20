# sync fm 6.13.0 — THE PROGRAMME · build report (2026-12-20)

Built per SYNC-FM-6.13-PROGRAMME-SCOPE-2026-12-20.md
(Ben's tap, 2026-12-20 02:15; shelved at
Q420/ainternet-shelf sync-fm/ commit fd2ba41f), with
the AMENDMENT of 2026-12-20 02:23 (vocal bumpers,
shelved at commit 36abdd0d) folded in at Ben's word
mid-build. Base: the 6.12.3 tree, copied to
syncfm-6130 and never edited in place.

## The deliverable

- APK: `apk/builds/sync-fm-6.13.0.apk` — attachment
  label exactly `sync-fm-6.13.0.apk`.
- Size: 71,311,281 bytes. MD5:
  fbd7e3c7a569717163cc0cf590e09f2d.
- Badging (aapt2): package `ca.mrnight.syncfm51`,
  versionCode 44, versionName 6.13.0, minSdk 26,
  targetSdk 36.
- Signer (apksigner): SHA-256
  497a1704232fe11a85c0963a85bbb2082e806d6f83ec0aa0d26fd1bf10cf97dd
  — the established Slice 0 signer, unchanged.
- Drawer label: "SF 6.13 · THE PROGRAMME" (build
  line: "SF 6.13 · THE PROGRAMME · BUILD 6.13.0 ·
  VERSION 6.13.0"). Hold-music cache name:
  airport_lounge_51.mp3.
- Payload: 36 self-contained assets (73,247,441
  bytes — the Phonon essentials and the 32 roster
  voices, as 6.9 staged them) and Ben's keys as
  assets/embedded-keys.txt, 142 bytes, injected at
  packaging from the upload path; content never
  opened, printed or copied into the tree.
- The face asset is byte-identical to 6.12.3's
  (md5 8e743505c4903741f04fe1529033b3c9 in both
  trees): the face did not change in this build.

## Benches

bench-6.13.0-2026-12-20 (the 6.12.3 suite carried):
**TOTAL: 1054 PASS, 0 FAIL** — the 1002 carried,
plus ProgrammeBench's 52.

Identity pins updated under named headers:
FaceliftBench §6 ("SF 6.13 · THE PROGRAMME", the
6.13.0 pair, airport_lounge_51) and VideoLayerBench
§2 (the ORIGIN pin is the new package's origin,
https://ca.mrnight.syncfm51/). Two further pins
were re-aimed by name, both because the programme's
sanctioned second use of the proven layer arrived:
VideoLayerBench §5 (the layer's GONE standings are
three now — created, card-stopped, programme-ended)
and FixesBench §5 (the host's base-origin loads are
two now, both the layer's, both under
VideoLayer.ORIGIN — the card's playerPage and the
programme's programmePage). ProgrammeBench pins:
the rundown encoded whole (§1), the clock (§2),
one-ahead targeting (§2), slot-source routing (§3),
word targets (§4), the register discipline for
posts and videos (§5), the mirror pick (§6), the
video find (§7), the wiring (§8), the free stream
standing untouched (§9), and the amendment's
bumpers (§10).

One bench limit, named: Mirror's parse of the
Arctic Shift JSON is pinned by source, not
exercised — the bench classpath's org.json is the
SDK stub, the same limit the suite has always had
with the Writer's response parsing. The phone's
framework carries the real implementation the
Writer already runs on air.

## The schedule as encoded

ProgrammeSchedule.java carries the Overnight
Edition whole: **12 chunks, 53 slots** — NEWS 27,
STORY 7, VIDEO 4, MUSIC 9, PRESENTER 6. Chunks in
order: Midnight Transmission, After Hours, The
Rabbit Hole, The Archive, Curious Minds, First
Light, The Morning Frequency, The Daily Briefing,
The Conversation, The Discovery Hour, The Long
Listen, The Midday Exchange. Each slot carries the
document's own brief, its minute, and its routing
(strand hint / subreddit shelf + FRINGE label /
video query + length band / ambient measure). The
document's three two-kind bullets (01:45, 05:45,
11:45) stand as two slots each at the same minute
— that is how 50 bullets become 53 slots. The
schedule is encoded in code; the legacy
programmes.txt machinery (Programme.java and the
writer loop's word-band path) stands untouched and
unconsulted by the programme.

## The machinery

- **Mode.** ProgrammeSwitch (SharedPreferences
  "station", key "programmeOn", default off) is
  read at engine start. On: the writer thread runs
  the programme producer and a director thread
  runs; the voice path's take reads the programme
  queue. Off: nothing of the programme stands and
  the stream is 6.12.3 exactly (benched, §9).
  The switch's face is the drawer's own card
  **06 · PROGRAMME**.
- **Production.** One chunk ahead at chunk scale:
  the producer's targets are the chunk on air and
  the next (ProgrammeSchedule.productionOrder). A
  chunk airs slot by slot as its items stand; a
  slot that fails is swept once more at the
  chunk's end, then stands unfilled — production
  never blocks the speaker, and a dry programme
  queue falls to the standing dry discipline (hold
  music, GATHERING face, the bridge line). The
  clock is the wall clock: the director abandons
  the chunk under direction at the hour's turn,
  wherever it stands.
- **NEWS slots** are the proven engine: the
  gather is the slot's strand hint where Scout's
  registry holds it ("general" otherwise — hints:
  general, science, space, technology, movies for
  the entertainment slots, sicamous for the
  regional one), validate/markTold in produceOne's
  own order (marked before the segment stands),
  the Writer's standing segment path at the slot's
  band. Bulletin slots write two stories as one
  segment in the guest voice, as the stream's
  bulletins do.
- **STORIES — the mirror client** (Mirror.java):
  Arctic Shift, keyless, as probed —
  `https://arctic-shift.photon-reddit.com/api/posts/search?subreddit=<name>&sort=desc&limit=25`.
  The pick is the longest untold, non-stickied post
  with selftext of at least 1,500 characters,
  walking the slot's subreddits in their order;
  the gist handed to the Writer is capped at 7,000
  characters. The Writer adapts the post under the
  slot's FRINGE label — the writing is ours, the
  post is never read raw. The Morning Frequency
  roundup picks twice at the news band, the
  register's mark keeping the second pick from
  repeating the first.
- **VIDEO — the find** (VideoFind.java): keyless
  search of YouTube's public results page; the
  candidates are read out of the page's
  videoRenderer spans (ID, title, lengthText where
  carried); the pick is the first candidate whose
  duration fits the slot's band and whose ID the
  register has not told. A candidate with no
  length carried is never picked. No fitting
  video: the slot stands unfilled — no intro, no
  outro, the chunk airs without it.
- **VIDEO — the airing.** The video item stands
  between a presenter intro and a closing link,
  both written at production on the video's title
  and theme only — the outro asserts nothing the
  video said or showed. The director waits for
  the speech ahead to drain (programme queue
  empty, audio slot empty, nothing playing, the
  render loop parked) before the request crosses
  to the face on StationState's programme seam
  (progVideoId / progVideoSeq / progVideoState /
  progVideoCancelSeq). The face stands the video
  in the proven native layer on a new page,
  VideoLayer.programmePage — an IFrame-API player
  under the app's own origin; card 05's proven
  bare-iframe page is untouched. **End detection:**
  the player reports over ProgBridge (state 0 =
  ended, 1 = playing; any error = error). The
  station's pause is pushed into the player as it
  flips. **Error discipline:** on error, on a
  bounded timeout (the video's length + 120 s),
  on a skip, or at the hour's turn, the face takes
  the layer down, the surface reports the segment
  ended, and the programme moves on — no video can
  wedge the programme. Unlike the card's route, a
  programme video never stops the station.
- **MUSIC slots** are the ambient bed to their
  measure (240 s): the director waits the measure
  in unpaused time after the drain; the bed sounds
  by the standing hold-music contract (running,
  unpaused, no voice over it).
- **The register** (ProgrammeRegister.java): its
  own book, programme-told.txt beside the stream's
  book — `post:<id>` / `video:<id>` lines. Posts
  and videos are marked at production, before
  airing, in produceOne's standing order. No
  duplicates across the twelve hours.
- **Word-target conversion.** The rundown's
  rotation table at the station's established
  speech pace, 140 words a minute: news 2–4 min →
  300–550 words; stories 4–8 min → 550–1100;
  commentary/presenter 1–3 min → 150–400; the
  community roundup at the news band, 300–550;
  music 240 s of ambient; interviews 600–1500 s;
  documentaries 1200–2400 s. First-pass
  calibrations, as the paper names them.

## The amendment — vocal bumpers, as built

Bumpers.java carries the discipline's pure core:
three forms (the station's name, the programme's
name, the hour's identity) rotating across the
broadcast; a 6–25 word band (a few seconds at the
station's pace); the join rule; and the broadcast's
used-texts book. In the chunk machinery a bumper is
its own item kind (ProgItem.BUMPER), produced with
the chunk under the same one-ahead discipline:
produceChunk sounds a boundary bumper at the
chunk's head — naming the station, the programme
and the hour — and a bumper ahead of any slot whose
kind differs from the last slot that stood. The
Writer writes each bumper fresh (Writer.writeTask)
at the bumper band; the text is claimed in the
used-texts book before it stands — a repeated text
is written once more, and if it still repeats the
join stands bare: no bumper text sounds twice in a
broadcast. Bumpers are spoken in the standing cast,
host and guest character alternating. The director
feeds bumpers to the voice queue as speech, under
the same laws as any segment. Programme mode only:
the free stream's writer loop carries no bumper
anywhere (benched, §10), and bumpers never touch
the opening flag or the label chain — a bumper is
a join, not a segment.

## Deviations from the paper, by name

- **Minute marks order and size the slots; the
  wall clock governs chunk boundaries only.** At
  switch-on a chunk airs from its head, not from
  the current minute's slot — the paper's clock
  reading ("pressing play at 02:20 joins The
  Rabbit Hole") is honoured at chunk scale, and
  the rundown's minutes stand as the slots' order
  and measures within the hour.
- **Programme mode replaces free-stream
  production for the run** (the writer loop is not
  entered), and programme dry spells fall to the
  standing dry behaviour rather than mixing the
  free stream underneath — the mode is the mode,
  whole, as the paper's "a mode, not a
  replacement" cuts both ways.
- **The Diag cycle record does not advance in
  programme mode** — produceOne is not running;
  the 6.7 diagnostic readout is a free-stream
  instrument, as it was built.
- **Guest voice in programme:** only the
  bulletin-of-2 NEWS segments and alternate
  bumpers carry the guest override, mirroring the
  stream's own casting; all other programme
  segments are the host voice, as the paper's "no
  voice-casting changes" directs.
- **Story floor:** a mirror post needs 1,500
  characters of selftext to be picked (a story
  slot's 550–1100 words cannot be adapted from
  less), and the Writer's gist is capped at 7,000
  characters — builder's calibrations, named here
  for the test broadcast to judge.

## Files

- Tree: apk/syncfm-6130 (new classes:
  ProgrammeSchedule, Mirror, VideoFind,
  ProgrammeRegister, ProgrammeSwitch, Bumpers;
  Writer.writeTask added; VideoLayer.programmePage
  added; StationState's programme seam;
  PlaybackService's producer/director; the face's
  programme video path; the drawer's card 06).
- Build script: apk/manual/build_syncfm6130.py.
- Benches: bench-6.13.0-2026-12-20.
- Shelved to Q420/ainternet-shelf under sync-fm/:
  this report and build_syncfm6130.py (commit
  hashes in the handoff).
