# SYNC FM — THE THREE LISTS

One file, maintained from 2026-12-17 (Ben's order, 01:50).
Proposals wait for Ben's word. To-do is approved work not yet
done. Done is shipped and verified — nothing enters Done on a
claim, only on evidence. Items move between lists as Ben
rules and builds verify. This file supersedes
SYNC-FM-NEXT-VERSION-LIST-2026-12-16.md as the living tracker;
that file stays as history.

**Standing room rule (Ben, 2026-12-19 21:54): same window, same emulator.** Successive WasmDroid runs reuse the one warm guest — install the next build into the emulator already open instead of cold-booting a new tab each time, and close the old radio's tab before the new run starts. Two radios in two tabs share the relay, the provider quotas, and the browser's CPU, and the noise that makes (dropped sockets, contention) reads exactly like app failure. Ruled after Ben caught 6.7's radio still running in its retained tab alongside 6.8's guest.

## PROPOSALS — awaiting Ben's word

- **Sections on the station** (Ben's idea, 2026-12-19
  22:50, minutes after 6.9's steady-model verdict):
  the stream carries *sections* alongside the news —
  his two named first: a scary-stories section (Reddit
  stories read aloud) and a theories section ("cool
  theories"). Filed as an idea, not a scope. Open
  threads for the programme sitting: sourcing for
  Reddit material, and script shape — a story section
  is long-form reading, a different animal from the
  150–190-word news hit. Alex's candidate library for
  it (subreddits, Scout ranking criteria, editorial
  lanes — The Strange Files, The Machine Room, After
  Midnight, The Rabbit Hole, The Long Read) was pasted
  by Ben the same night and is filed at
  ALEX-SECTIONS-LIBRARY-2026-12-19.md, with Remmy's
  flags: his "Night Service" naming, the forty-minute
  segment vs the stream design, and the unraised
  rights question on authors' stories.

- **YouTube as a broadcast source** (Ben's idea, 2026-12-19
  18:50, shared mid-discussion and labelled by him "just an
  idea"): the station can carry real YouTube segments —
  interviews, news pieces — as broadcast material, with the
  actual video playing inside the centre of the ring where
  the face sits. His constraint, stated with the idea:
  YouTube's rules don't allow taking the audio alone, so
  the video is shown — the embed carries both, through
  YouTube's own player. His mock: the 6.2 face with a
  presenter framed in the ring. His efficiency case
  (18:52): one source carries every format — music,
  interviews, news, talks — where Spotify would limit
  the station to music and podcasts. His sign-in plan
  (18:53): an OPTIONAL Google sign-in at the app's start
  — it enables tailored broadcasts, and it signs the
  listener into YouTube inside the app, so a listener
  with YouTube Premium gets the embedded segments with
  no ads. Optional is his word and load-bearing: the
  station works fully signed-out; sign-in buys tailoring
  and the ad-free path, never gates the radio. His
  instinct on the mechanism (18:54): the YouTube app
  already on the listener's phone — where their Premium
  already lives — gets hooked into this app somehow;
  the shape of the hook is, in his words, something
  "we'll figure out down the line." NOT in the 6.5 scope —
  the pipeline earns its proof first, per his sequencing
  the same evening. Belongs with the programme design
  sitting when that comes.

- **Buffer-first feeding** (Ben's correction, 2026-12-19
  05:54, after his ten-topic stress test of 4.0): "The
  point of our fix earlier was to ensure they were always
  filling the buffer." His standing law, from the record:
  gather starts at story start so "there's no loss in
  signal" / "no dead air"; "Gather one story at a time.
  Feed the buffer. The second a story leaves the buffer
  to the speaker, new gather so stories are seamless."
  Evidence: ten topics added, restart, 7 minutes
  GATHERING with HISTORY at 158 — production serves one
  topic per cycle in rotation order, so a dry topic costs
  a full cycle (user topics sweep all 82 feeds) while the
  buffer sits empty, even with untold stories in topics
  further down. Judged against his one-stream ruling
  (topics are eligibility; a dry topic never blocks the
  others), that is the box again wearing blocks. Proposed
  shape, NOT scoped or approved: a production cycle's job
  is a story for the buffer from any enabled topic that
  has one — a dry sweep falls through to the next topic
  in the same filling effort instead of ending the cycle.
  Discussion first; nothing built.
- **Grey suppression** (diagnosis P2, 2026-12-17): a story
  grey-similar to anything told *this session* is refused
  without a judge call. Smallest change that breaks the
  measured dive cycle. Cost: distinct same-theme stories
  wait a session. **BUILT in 2.2 (2026-12-17), bench-verified —
  phone proof pending.**
- **Producer context** (Ben, 2026-12-17 13:11 — his
  governing direction for the repeat problem, refined
  from his canonical-title idea minutes earlier): the
  Producer holds a CONTEXT of past stories — the ground
  already covered, in gist form — and judges each new
  candidate against the whole context at once, without
  relying on identifying the exact story. The hard book
  still bars the identical story forever; the context is
  the layer that sees covered ground. Horizon RULED by
  Ben (2026-12-17 13:12): three days — the context is a
  rolling three-day window; ground becomes coverable
  again after three days. Ben's refinement (13:13): a
  slow source can still be offering the same story after
  the window rolls off, and it must not be re-found by
  accident — so the memory is TWO layers with two
  horizons: the BOOK (forever; guards the story itself,
  and must carry gist + source link, not titles alone)
  and the CONTEXT (three days; governs ground/theme
  coverage only). Theme rule RULED by Ben (2026-12-17
  13:13): the context blocks at THEME level — a new
  story on ground covered within the three days waits.
  Design whole at ruling level. Scope paper written
  2026-12-17 (SYNC-FM-2.3-SCOPE-2026-12-17.md, both
  items, one delivery) — APPROVED by Ben's tap
  2026-12-17 13:17. **BUILT in 2.3, bench-verified,
  delivered to Ben 2026-12-17 14:08 MST — phone proof
  pending.** Report: SYNC-FM-2.3-BUILD-REPORT-2026-12-17.md.
- **Per-section decks** (Ben, 2026-12-17 13:14 — the
  buffer item, stated): the buffer lags between stories;
  each dial section holds ONE pre-written, unheard slice
  ("on deck"), kept until heard — a switch lands on a
  ready story instantly while Scout and Writer catch up
  behind it; no gap in broadcast. Bounds confirmed
  against standing law: slices are written during the
  session (no banking), die at power-off (the 01:17
  no-resume law stands), the finish-and-slide law
  stands, picks pass the book/context gates. Costs:
  lane calls to keep decks filled; a written-but-unheard
  slice at power-off is spent (write-time told-marking).
  Switch-on fill RULED by Ben (13:15): at power-on
  every section fills with its slice, no matter where
  the dial sits — the slice is bought time for Scout,
  Producer and Writer. In the 2.3 scope paper with the
  Producer-context fix — one delivery. APPROVED by
  Ben's tap 2026-12-17 13:17. **BUILT in 2.3,
  bench-verified, delivered 2026-12-17 14:08 MST —
  phone proof pending.** Named gap at delivery:
  home/general has no deck (builder read "each section"
  as the three topic sections); Ben's correction if he
  meant home too.
- **Gists in the register** (diagnosis P3): the register
  keeps each told story's gist; the judge compares gist to
  gist instead of gist to a bare title. The precise fix;
  composes with grey suppression. **Absorbed into 2.3's
  book** (register v2 carries gist + source link + told
  date; context call replaces the pairwise judge) —
  phone proof pending with 2.3.
- **Per-dive examined-set** (Alex, via the diagnosis P1):
  the dive remembers candidates it has already examined,
  separate from the told-register. Hygiene — the bench
  found it would not have changed the cycle night.
- **Widen the Scout's diet** (Ben, 2026-12-17 01:48): wire
  in the already-audited ranked bench from SCOUT-SOURCES.md
  — 31 feeds ranked 2026-12-15 by body character count and
  depth; only the top 3 per strand were in the shipped app
  until 2.2. **Widened in 2.2** (Ben's tap 12:47: parallel
  fetch + per-source cap 4; AI 5 / Science 4 / Space 5
  feeds) and carried into 2.3 — phone proof pending.
  Deeper piles dilute same-theme clusters and delay
  exhaustion. Sits with the free-rein sitting below.
  Kinks found 2026-12-17 morning in shipped Scout.java:
  gather fetches feeds sequentially (15s/20s timeouts) and
  the pile caps at 12 freshest-first with no per-source
  limit — widening needs parallel fetch and a per-source
  cap in the same change, or dives slow down and one
  prolific source can still fill the pile head.
- **sync fm 2.2 batch** (**BUILT and delivered
  2026-12-17 ~13:05 MST; Ben installed it.** Phone
  evidence: hold music heard on air (15 min of it
  13:57 — music works, gaps enormous); bot story heard
  twice — the repeat defect that drove 2.3's book/context
  design the same afternoon. 2.3 now carries the proof
  for the batch's surviving items):
  hold music + SETUP reorganisation + grey suppression in
  one fresh install, per Ben's wait-for-more-than-one-thing
  ruling; widening the diet (with the two kinks above) as
  the optional fourth item. Scope:
  SYNC-FM-2.2-BATCH-SCOPE-PROPOSAL-2026-12-17.md. Trade
  flag stated to Ben: displaces the ranging-Scout and
  programme sittings; frontier-by-ear restarts on 2.2.
- **The ranging Scout** (SCOUT-SKILL Amendment 02): Ben
  ruled 2026-12-17 01:09 that the preset list is wrong and
  the Scout gets free rein. Ruled, not yet designed — the
  design sitting (how a ranging Scout keeps the freshness /
  no-invention / point-at-it discipline) is Ben's and
  Remmy's to hold.
- **Programme design sitting**: names, hours, mixes for the
  home station, plus the open dive-clock question. Ben's
  sitting; nothing designed yet. Input filed
  2026-12-17: **LONG-LISTEN-POOL-2026-12-17.md** — twenty
  long-form feature premises (Alex's research, brought by
  Ben), a pool not scripts. Ben's framing: what turns the
  station "from a news ticker into a radio show." Not in
  2.3; its slot/length/place in the day are this sitting's
  to decide. Ben (13:38): 2.3 dictates how well it works.
- **Pronunciation pass** (discussion, 2026-12-16, unruled):
  a respelling table and camelCase splitting beside the
  Numbers expander, or phoneme entries in the shelf
  lexicon.
- **SETUP page reorganisation** (Ben, 2026-12-17 01:52):
  condense the page — collapsible sections, better order —
  so the keys stop living at the bottom of a nine-section
  scroll (57 voice rows and the ever-growing register
  readout sit above them). Alex's layout (2026-12-17 01:54):
  five collapsible groups — VOICE and WRITER API KEYS open
  by default at the top, GUEST VOICE, STATION TOPICS and
  HISTORY & ACCESS folded below; current settings named in
  the folded headers; the register on demand, its count in
  the header. Direction agreed by Ben 01:57 — but the build
  was DEFERRED at his word until it could batch with other
  changes: no single-fix installs. **BUILT in the 2.2
  batch by Remmy's own hands** (five groups, build line
  fixed), carried into 2.3 with register told-dates —
  phone proof by Ben's eye pending. The build is Remmy's own hands, as UI
  always is. Rider found in the same pass: SETUP's build
  line in the shipped 2.1 still reads "build 2.0 ·
  version 2.0.0" (verified in the APK) — the reorganisation
  fixes it to tell the truth.
- **Add-your-own-topics** (parked at Ben's word,
  2026-12-17 00:56): listener-added topics, beyond the
  strand toggles that shipped.

## TO-DO — approved, not yet done

- **Gap investigation (Ben's task, 2026-12-21 08:52):**
  giant gaps between stories, sometimes up to 10
  minutes. Find the cause, or find as many new
  sources as possible. Dispatched delegated the same
  morning: Lane 1 traces every stall mechanism in the
  6152 tree with worst-case arithmetic (Writer's 90 s
  per-lane read timeout and the cascade, serial chunk
  production, the produceChunk exception hazard, Scout
  sweep timing, buffer starvation); Lane 2 hunts new
  verified feeds in Ben's niches (no sports). Report:
  GAP-INVESTIGATION-2026-12-21.md. No build — findings
  come back to Ben first.

- **FIX (logged 2026-12-20 00:53, Ben's order: "Log
  that is a fix for the next build"): the toggle
  veto.** Ben's report (00:51, on the 6.12 line):
  "The toggles aren't making that topic not come
  up." Convicted first-hand in the 6.12 code the
  same hour: `PlaybackService.refreshRotation()`
  computes the discover pool as EVERY registered
  strand whose box stands OFF (its own comment says
  so) — the 6.11 proof's DISCOVER definition
  ("catalogue topics not toggled on") conflates
  never-picked with deliberately-switched-off, so
  toggling a topic off enrolls it in discovery and
  at blend 25 it surfaces ~a quarter of the time.
  THE FIX, for the next build: the boxes carry
  THREE states — picked (on), untouched
  (discover-eligible), and VETOED (off = excluded
  everywhere, discover included) — and a veto drops
  the topic's standing block at the moment it is
  set, so nothing leaks through a side door.
  Discover draws only from untouched topics. The
  veto must persist in the topics store as its own
  fact, distinct from a topic's mere absence from
  the picks.
  STATUS 2026-12-20 01:18: built into 6.12.1
  (topic-boxes.txt, three-state classification
  shared by every consumer, blocks dropped on veto;
  979 benches). Phone proof pending Ben's toggling.
  FOLLOW-UP CLOSED BY BEN'S RULING (2026-12-20
  02:03): Ben reported at 01:34 (on 6.12.1) that
  the toggles still didn't seem to affect the
  stream's topics. The code read found the chain
  wired end to end (sheet → box file → per-round
  reclassification + drop), leaving two candidates
  (reservoir lag; DISCOVER at blend 25 reading as
  deafness) and one discriminating test (the
  MY PICK / DISCOVER tag). Ben closed the question
  himself before the test ran: "Toggles won't
  matter so much once we have a program — toggles
  were just dictating what news stories happen.
  And in the program there's not going to be too
  many of them." The mechanism question stands
  UNANSWERED, by his call — overtaken by the
  programme design, not proven sound or broken.
  Do not revive the hunt unasked.
  Note: his 6.12-era vetoes cannot cross packages —
  on the fresh install his topics stand as seeded;
  from 6.12.1 the box facts live in the
  shelf-crossing file, so this is the last time.
- **FIX (phone proof, 2026-12-20 00:53): the video
  embed is refused by YouTube.** Ben's screenshot of
  6.12: the circle seats the player and the link
  seam works (his pasted ID was taken up; the
  station stopped first, per the rule — PAUSED pill
  showing), but the embed shows YouTube's error
  card — "…nfiguration error" and a "Watch on
  YouTube" button: the video did not play. The
  visible wording matches YouTube player error 153,
  the configuration error served when an embed's
  page carries no valid referer — the face loads
  from a local file origin, which is exactly that
  case (mechanism labelled: matches the known
  failure class; not yet repro-proven). THE FIX,
  for the next build: load the face with an https
  base origin (loadDataWithBaseURL) so the embed
  carries a proper referer. The embed mechanism is
  testable in the WasmDroid room before the phone
  build — the guest cannot judge speech, but a
  WebView embed is a picture, not a voice.
  STATUS 2026-12-20 01:18: the fix is built into
  6.12.1 (face loaded via loadDataWithBaseURL,
  base https://www.youtube.com/), but the room
  proof FAILED TO RUN — the guest kept crashing on
  the agent (Ben's report, 01:18; the session was
  seen back at the site's front page) and Ben
  called the room attempt. The embed therefore
  stands FIXED BY MECHANISM, UNPROVEN until Ben's
  phone judges it. The room's verdict on embeds is
  still owed whenever the room can hold the build.
  PHONE VERDICT 2026-12-20 01:26: STILL REFUSED.
  The 153 configuration error is gone (the referer
  fix changed the answer), but every video — several
  of Ben's picks AND Big Buck Bunny (aqz-KE-bpKQ,
  embedding allowed by its owner) — returns "Video
  unavailable." The refusal is therefore OURS, not
  the videos': an embed inside a locally-loaded page
  is still not a player YouTube will serve, base URL
  or not. NEXT ROUTE (named, not scoped): the video
  gets its own native layer loaded straight from
  the real https embed address with a proper
  referer header — no local page in between.
  6.12.2 PHONE VERDICT + THE CONVICTION (2026-12-20
  01:50): the native layer seats perfectly (Ben's
  screenshot: the error card centred in the ring —
  geometry PROVEN), the load fires, and YouTube
  answers with a NUMBERED error: "This video is
  unavailable — Error code: 152 - 4." (The
  6.12.1 screenshot's "- 4" fragment says it was
  152-4 there too.) Researched the same hour,
  three independent sources agreeing (Start
  Debugging's 152/153 analysis; Cap-go's
  capacitor-youtube-player docs; screentinker's
  Android PR #65, reproduced on a Pixel 10 and
  verified fixed): since ~August 2025 YouTube
  requires an embed to IDENTIFY its embedder via
  the Referer. No referer = error 153 (our 6.12).
  A referer claiming to BE youtube.com = error
  152-4 — Cap-go's words: "Do not use a youtube.com
  Referer: YouTube answers it with Error code:
  152 - 4." OUR 6.12.1 base and 6.12.2 header both
  said youtube.com — we told YouTube the embedder
  was YouTube itself. THE FIX: the player
  identifies as the app itself — its own origin
  (the package-name origin, e.g.
  https://ca.mrnight.syncfm49) as the base/referer,
  the embed iframe at the real youtube.com/embed
  address — the documented, verified-playing
  pattern. Small single-change scope; awaits Ben's
  word.
  ★ CLOSED — PHONE-PROVEN (2026-12-20 02:02):
  6.12.3 OWN ORIGIN (package ca.mrnight.syncfm50,
  tapped 01:55, built delegated, 1002 benches) put
  the player page under the app's own origin
  (https://ca.mrnight.syncfm50/) with the iframe at
  the plain youtube.com/embed address — and Ben's
  screenshot shows a real YouTube video PLAYING
  inside the ring, captions running, clipped
  round, CHANNELS (15) standing. The whole chain
  (153 no identity → 152-4 stolen identity →
  honest identity plays) is closed by phone proof.
  THE PLAYER IS PROVEN. What it unlocks, by Ben's
  standing order: the script's own link into the
  circle (Scout-chosen videos in the schedule),
  then the segment programme (notes §11).
- **REDDIT RSS IS DEAD — verified 2026-12-20 02:06**
  (REDDIT-RSS-VERIFICATION-2026-12-20.md). Ben's
  step one ("verify Reddit") overturned the plan's
  premise: Reddit announced 2026-09-30 that RSS
  support would end 2026-11-13, and the feeds have
  been gone since ~Nov 16–17. First-hand: all 14
  candidate subreddits (NoSleep, LetsNotMeet,
  HighStrangeness, UnresolvedMysteries, singularity,
  LocalLLaMA + 8 more) return HTTP 404 with an
  empty Atom shell on every variant tried; a
  Google News RSS control through the same path
  returned a full feed in the same minute — the
  refusal is Reddit's, not our route's, and
  matches five independent testers' records. The
  API door is also closed to new apps (requests
  stopped 2026-10-31; public access ends March
  2027). The Reddit-shaped slot in the programme
  (stories/testimony) needs a new source — the
  verification file names sourced, UNTESTED
  alternatives (Google Alerts keyword RSS,
  signed-in-session readers, Lemmy/HN feeds) for
  the programme sitting. Ben's call.
- **6.13.0 PHONE VERDICT — THE PROGRAMME RUNS
  (2026-12-20 02:44, Ben's screen recording + his
  words).** Ben listened to The Rabbit Hole chunk:
  a first-person story the mirror supplied was
  told in voice ("In December 2006 creative
  partner Richard Ramsdell and I uploaded a…" on
  the NOW SPEAKING line — the Arctic Shift route
  works on the phone, killing the bench-limit
  worry), then the programme handed over to a
  YouTube interview IN THE CIRCLE — "The Most
  Amazing Interview with Roger Hodgson Part 1"
  (Scout's pick; the Rabbit Hole → Supertramp
  swerve delighted him). His verdict: "the proof
  is in the pudding I'm extremely happy with this
  result." ONE DEFECT, his report (02:45,
  correcting Remmy's first read): the video did
  NOT arrive paused — it PLAYED for a brief
  second, then HARD paused, and he had to press
  the player's own play button. CONVICTED
  first-hand in the code (02:46): MainActivity's
  watchProgrammeVideo pushes the station's pause
  into the player whenever `!StationState.playing`
  flips — and during a video segment the speech
  engine is not "playing" by design (the pill
  reads PAUSED), so on the ticker's first pass
  after the player exists, the watch fires
  player.pauseVideo(). The page's own autoplay
  worked (Ben heard it play); the host's
  pause-sync killed it a beat later, mistaking
  "speech paused because a video is on air" for
  "the listener paused the station." Ben's
  timing detail (brief play, then hard pause) is
  what separated this from a birth-state theory.
  FIX for 6.13.1: the pause push mirrors only a
  listener's actual pause, never the
  video-airing state; a programme video starts
  playing on its own and keeps playing. The
  narrated dark-form fork (video slots when the
  screen is off) remains Ben's untapped choice
  beside it.
- **6.13.1 ITEMS, named by Ben's first listen
  (2026-12-20 02:48–02:49):** (1) the pause-push
  fix (entry above). (2) THE PROGRAMME BRIEF —
  Ben: "Scout and Writer both need to be made
  aware of the program and what the theme of
  their chasing is." Today production receives
  only slot-local steering (a hint word, subs, a
  query); the chunk's identity (The Night Shift,
  the chunk's title and theme, the slot's place
  in the hour) never travels with the order —
  the Hodgson interview was luck; a briefed
  Scout chases the hour's flavour on purpose and
  a briefed Writer writes for the actual hour
  and listener. (3) A BREATH BETWEEN SEGMENTS —
  Ben, from his recording: the story ran straight
  into the next topic with no pause, "no breath
  in between… it sounded like it didn't change."
  Spoken items render sample-to-sample today; a
  short beat of silence at programme joins is
  the fix. GO GIVEN 2026-12-20 02:50 — Ben:
  "Make it so." Paper SYNC-FM-6.13.1-FIRST-NOTES-
  SCOPE-2026-12-20.md, shelved c63c971a; build
  dispatched delegated the same minute.
  SUPERSESSION (02:51): Ben ruled the dark form
  IN — "Yes put it in dark form for the video
  slot" — with his efficiency steer ("Let's try
  to be efficient with our builds"): folded into
  6.13.1 as amendment SYNC-FM-6.13.1-AMENDMENT-
  DARK-FORM-2026-12-20.md (shelved e0d1dc1f),
  sent into the running build. Every video slot
  is produced in two forms (player + narrated
  telling from its transcript); the screen state
  at handover chooses. Mid-video darkening is a
  named non-goal, parked.
- **THE PHASE RULING (Ben, 2026-12-20 03:19–
  03:25): design is settled; reduction and
  optimization come next; then BETA V1.** All
  three sources work (news, mirror stories,
  video — phone-proven tonight). Ben ordered a
  whole-CODE audit (his correction of his own
  2026-12-19 wording: "I should have said code
  not pipeline" — the 6.5 barest-bones pass cut
  the pipeline only, because the order said
  pipeline). The audit (running, delegated)
  covers: the flow end to end; every control
  exactly, with its invisible side effects; a
  legacy census of the whole tree; a function-
  by-function ledger (sound / suspect / dead /
  duplicate) across EVERY class; and a proposed
  cutting order with an honest size estimate.
  Alex traces the same tree independently from
  a shelved case once the audit lands; the two
  reads get compared, disagreements to Ben.
  Sequence: audit → reduction scope from its
  census (Ben's tap) → reduction/optimization
  build → beta V1. The 6.13.2 design thread
  (programme on by default, big face toggle,
  live mode switching) waits behind the audit —
  Ben's order of operations, stated 03:23.
  Voice-change immediacy (the clean meaning:
  the change lands on the next segment HEARD,
  the pre-rendered one re-rendered) stands
  discussed, unscoped, awaiting his word.
  THE MIRROR + THE REPO HUNT (2026-12-20 02:07–
  02:12): Ben's design, in his words: "build a
  mirror that the scout can use with a tool that
  we build for it and a skill. So it can access
  Reddit just not with the RSS feed." The GitHub
  hunt he suspected into existence
  (REDDIT-MIRROR-REPO-HUNT-2026-12-20.md) found
  the mirror already built: ARCTIC SHIFT — a
  volunteer-run, continuously-ingested copy of
  Reddit, free no-auth API, probed live by the
  hunter (newest r/nosleep post ~1 minute old,
  full selftext; also answers format=rss). The
  tool half exists too (jordanburke/
  reddit-mcp-server, keyless mode reads Arctic
  Shift) and the skill shape is published
  (marciob/reddit-search). Named risks: one
  volunteer, no SLA; ingestion rides the official
  API, so new posts may stop at Reddit's March
  2027 closure (the corpus remains). redlib:
  PARTIAL/reserve (spoofed-OAuth door). RSSHub's
  Reddit route: DEAD/REMOVED.
  BEN'S RULING (2026-12-20 02:12): "My idea is an
  idea I'm willing to go with whatever works the
  end goal is the important part not making my
  idea a reality." The mirror is a mechanism, not
  a requirement — the END GOAL (Reddit-shaped
  content in the programme's story slots, verified
  live) governs, and any route that reaches it is
  acceptable. The Lemmy-vs-mirror fork dissolves:
  Lemmy is a fallback fill, Arctic Shift the
  shortest proven route, the choice made on
  evidence at the programme scope.
- **RESOLVED BY TEST (2026-12-20 01:29): the
  "topics gone" in 6.12.1 was a pre-play snapshot,
  not a loss.** Ben's screenshot showed CHANNELS
  (0) and his ruling was "you didn't add them back
  into this build." The diff acquitted the base
  (exactly five files differ 612→6121; face
  byte-identical), and the code read found the
  mechanism: 6.12's count read a preference
  defaulting ON for everything (hence 6.11's
  CHANNELS (16) before play); 6.12.1's count reads
  the three-state classification, under which a
  topic counts as picked only once the service has
  synced his topics into the registry — which
  happens on the station's first run. Ben's
  screenshot was a station that had never played
  on that install (he went to the video test
  first). Ben ran the discriminating test (play,
  then open CHANNELS): "yeah they came right
  back." RESIDUE, minor and named: before the
  first play, the sheet and count show the
  untouched catalogue and (0), which reads as
  "your topics are gone" to anyone who looks
  early. A cold-start presentation wrinkle, not a
  defect in the store — fix only if Ben calls it.
- **The gathering stalls — SOLVED: lane starvation** (Ben's diagnosis
  16:33, confirmed live 16:39): after stop and start
  again, the station goes into perpetual gathering —
  gathering stops altogether, the face just says
  GATHERING, hanging. His pattern would explain the
  2.5 stalls (5 min, then ~15 min) as a dead loop, not
  the churn Remmy diagnosed from code — that diagnosis
  is hereby labelled UNCHECKED against the live phone.
  Remmy read the whole stop/start path in the shipped
  code and found it clean on paper (threads recreated,
  TTS nulled, buffer cleared, engine rebuilt); the
  stop/start machinery is IDENTICAL in 2.5 and 2.6, so
  if the defect lives there, 2.6 carries it too.
  Settled in two steps. Ben's screenshot (16:40,
  2.6, science dive): GATHERING stuck, NOW SPEAKING
  blank, voice line "KOKORO ·" with NO name. Then
  Ben's ear (16:42): the bridge line IS spoken in
  the Kokoro voice — the engine room is INNOCENT
  (the engine-release race theory is dead; the
  "KOKORO ·" line is reached via the bridge line
  with an empty buffer, and proves nothing about
  the writer — Remmy's overclaim, corrected). The
  proven core, from the providers' own mouths
  (Remmy's connector checks, 16:41–16:44): **Groq
  is at its daily cap — HTTP 429, requests-per-day
  Limit 100, Used 100, for gpt-oss-120b, org-wide;
  slots free on a rolling window (~14 min hint).**
  THE MIDDLE LANE HAS NO KEY: Ben's keys note
  (16:44) holds Groq and Nvidia only — no
  OpenRouter key — and callLanes silently skips a
  keyless lane, so on the phone the cascade is
  Groq → Nvidia, full stop. (Remmy's "lane 2 is
  alive" test was on her own connector key: true
  of the service, useless to the phone.) Nvidia
  from here answers a small call in ~1.3 s; why
  lane 3 lands nothing on the phone is UNPROVEN —
  leading candidate: the 10 s silence budget
  counts from the call's start, and the 550B
  reasoning model on a real story-sized prompt
  can stay silent longer than that before its
  first streamed chunk. One-minute fix in Ben's
  hands: add an OpenRouter key to the note.
  RESOLVED 16:47: the station came back on air by
  itself (home mix, a Moon Base story speaking,
  the next gathering behind it — the reduced
  chain's signature, live). Ben diagnosed the
  whole case: his stop/start pattern, his Groq
  knowledge, his keys screenshot. Standing
  UPDATE 17:01: Ben removed the Groq key;
  NVIDIA-only on the phone fetched ZERO stories
  in four minutes. Remmy's streamed probe (same
  endpoint/model/shape): Nemotron streams its
  reasoning (172 deltas, max gap 1.45 s, first
  content 16.5 s) — and the Writer already
  stamps progress on every line, so the budget
  should never fire on a stream like that. The
  UPDATE 17:13: Alex examined; his catch (reasoning
  eating the token budget, content-less finish) was
  tested by probe 2 with the app's EXACT prompt —
  clean stop, 173 words, 14.7 s; dead from here.
  Case file NVIDIA-LANE-CASE-2026-12-17.md. Three
  phone-side candidates stand; ONE diagnostic run
  on the phone separates them. Diagnostic build
  proposed to Ben (readout only), then
  SUPERSEDED 17:08 by Ben's own cut: switch
  Nemotron's reasoning OFF. Both switches proven
  from Remmy's side (first content 12.2 s →
  1.7 s, in-band, clean stops). 2.7 scope
  proposed: reasoning_budget 0 on the Nemotron
  lanes only; diagnostic readout held in reserve
  if the phone still lands nothing.
  DIAGNOSTIC BUILT + DELIVERED 17:35: 2.8
  (syncfm16, vc9, 2.8.0) — SETUP gains TEST THE
  NVIDIA LANE: key-shape lines + one traced call
  (Alex's spec). Benches 197/197 incl.
  DiagnosticBench 30/30; dex audit clean.
  READOUT IN 17:39: key present/70/nvapi- yes;
  traced call from the phone 200, COMPLETED in
  2,107 ms, reasoning deltas 0. THE LANE IS
  INNOCENT — key, connection, endpoint cleared.
  The fault is inside the cycle (book refusing
  whole sweeps is the leading suspect). Case
  file updated.
  1.1 COMPARISON (Ben's order, 17:47): 1.1 had
  no Producer, no judge, no budget — one gate
  (exact title aired). The doorway machinery
  was the difference. 2.9 BUILT + DELIVERED
  17:56 — THE DOORWAY STRIPPED (Ben's tap):
  refusal on proof only (exact title / link);
  similarity, grey zone, judge DELETED;
  register format + markTold untouched.
  Benches 205/205, DoorwayBench 21/21.
  PHONE VERDICT 2026-12-18 12:39: SHE TALKS —
  screenshot shows a story NOW SPEAKING with
  WRITING behind it. The stall case is CLOSED;
  the doorway stack was the fault, proven by
  the cure.
  BUILT + DELIVERED 17:12: 2.7 (syncfm15, vc8,
  2.7.0), benches 167/167 incl. ReasoningOffBench
  5/5, dex audit clean. PHONE VERDICT 17:16:
  still only gathering — reasoning-off did not
  cure the phone, so the reasoning phase is
  eliminated as the fault. 17:17 Ben confirmed
  the NVIDIA key IS in place in 2.7's SETUP
  (presence proven, integrity not). Next step
  proposed, awaiting Ben's tap: 2.8 diagnostic
  (Alex's one-run trace + key-shape lines —
  present/length/nvapi- prefix, never the key;
  status, timings, chunk counts, how it ended).
  contradiction is with Alex now (Ben's word:
  figure it out together); candidates filed:
  slow first byte phone-side, Android stream
  delivery, a corrupt key from the notes export.
  constraint, not a defect: Groq's free cap is
  100 requests/day; the reduced chain spends
  ~1–2 per story; an OpenRouter key would give
  the station a real middle lane (Ben's call).
  The Writer's cascade itself is sound in code
  (callLanes falls through on failure). So: the
  stalls were LANE STARVATION — and the stop/start
  pattern resolves: restarting can't cure an
  exhausted quota, so every restart "hung" again.
  The old chain's appetite (decks, re-judged
  context calls, hunts) burned the 100/day fast;
  2.6 spends ~1–2 requests per story. (Side item:
  the voice "name" pref is stored EMPTY —
  cosmetic, separate.)
- **sync fm 2.6 phone proof** (built 2026-12-17 16:26,
  fresh package ca.mrnight.syncfm14, vc7 / 2.6.0 — the
  reduced chain; report SYNC-FM-2.6-BUILD-REPORT-
  2026-12-17.md): the stall's absence under its own
  conditions (2.5 sat gathering ~15 min, Ben's
  eyewitness 16:23), seamlessness over a long listen,
  battery on a loop whose rest state is a blocked
  wait, the bulletin rhythm (every third segment,
  guest voice), the slide's sign-in at the incoming
  story's head. Nothing enters Done until Ben's ear
  says so.

- **sync fm 2.3 phone proof** (delivered 2026-12-17
  14:08 MST, fresh package ca.mrnight.syncfm11; shelf
  grant + keys once): book/context by ear (no bot-story
  repeat, no same-theme cluster), decks at a live switch,
  silence budget against real lanes, start-trigger gap
  feel, sign-in transitions (Ben's rule 13:40: a sign-off
  is a sign-off; lane switches are announced by the
  incoming story, never promised by the outgoing one —
  shipped as 2.3 Item E), register readout dates in
  SETUP. Nothing from 2.3 enters Done until Ben's ear
  says so. First ear evidence (2026-12-17): Ben 14:26
  "Everything seems to be working :)"; 14:27 refinement —
  three stories read, then gathering; buffer/Writer not
  playing nicely. Code read that turn: production runs on
  buffer level (a thermostat — produce below two waiting),
  and the story-start latch only shortens a two-second
  wait in the buffer-full branch, so the shipped mechanism
  is not yet Ben's story-start law in effect. Open defect
  for the next batch discussion; no fix scoped or tapped.
- **Hold music** (four-things plan, tapped 2026-12-17;
  BUILT in 2.2 per Ben's tap 12:47 — phone proof
  pending):
  "Airport Lounge" (Kevin MacLeod, CC-BY 4.0, credit in
  SETUP), clean version, re-encoded ~112–128 kbps, embedded
  in the app. Plays only while the station is fetching and
  writing; fades out as the voice comes in.
- **The register readout** (Ben's ten-second check): SETUP's
  told-register count on his phone settles the diagnosis's
  last fork — if it lists the dive's stories, Guardian
  among them, the cluster mechanism is the whole story.
- **Frontier by ear** (2.1's real acceptance): a week of
  listening — does the front of the pile stay new across
  sessions, the way the bench says it should?

## DONE — shipped and verified

- **sync fm 6.11.0 — the TEMPLATE PROOF**
  (built 2026-12-20 00:21; scope
  SYNC-FM-TEMPLATE-PROOF-SCOPE-2026-12-20.md, Ben's
  order "Alright see if you can build it" 00:04, tap
  00:06; report SYNC-FM-6.11-BUILD-REPORT-2026-12-20.md,
  shelved e68a20d2): Ben's standalone template IS the
  face — carried as a WebView asset, byte-identical
  outside four masked regions (script, dude CSS, dude
  SVG, sheet-footer SETUP cell), masked diff re-run
  against the asset extracted from the finished APK.
  The bridge (SyncFmBridge: playToggle / skip /
  getChannels / setChannelEnabled / setBlend /
  openSetup; host pushes nowSpeaking / playState /
  speakingState / channelsState / blendState) wires
  the template's controls to the untouched 6.10.2
  engine. The dude carries all five RingView
  behaviours on RingView's timings (blink, glance,
  talk, happy, wake pop) — ONE STAND-IN: the talk
  level is synthesised (no Phonon level feed reaches
  the page). Blend steers feed AND production draws
  (deviation 3, named in the report: feed-only could
  never fill discover blocks at a cold start). Eleven
  topics show an empty description line in the sheet
  (no template description; none invented). 870
  benches PASS / 0 FAIL. Package ca.mrnight.syncfm46,
  6.11.0 (39), APK 71,290,801 B, md5
  e43c0795526c971e83414ccba0e60c6c. PHONE PROOF
  PASSED 2026-12-20 00:31 — Ben's own screen
  recording: the template face live on his phone, the
  dude talking, blend at FULL DISCOVERY, real
  headlines cycling under NOW SPEAKING, CHANNELS (16)
  with the real topics and toggles, the SETUP button
  opening the native drawer (all four cards; "24
  stories told"). Ben's verdict, with twelve hearts:
  "Now, we're ready to add content sources! Reddit,
  YouTube, etc. … We're finally there Remmy." The
  proof's question is answered: the template's face
  drives the real station. Next programme, on Ben's
  call: content sources (subreddit RSS channels +
  Scout's post-to-package teaching, design notes §4;
  YouTube in the ring, PROPOSALS). 6.10.2 remains the
  steady working model beside it.

- **sync fm 6.10.2 — the icon + the face fits**
  (built 2026-12-19 23:32; scope
  SYNC-FM-6.10.2-SCOPE-2026-12-19.md, Ben's order
  23:25, plus the face-fit amendment
  SYNC-FM-6.10.2-AMENDMENT-FACE-FIT-2026-12-19.md,
  Ben's order 23:26, sent to the builder mid-flight
  and applied; report
  SYNC-FM-6.10.2-BUILD-REPORT-2026-12-19.md, shelved
  f931e7e6): Ben's uploaded artwork is the launcher
  icon (squared on its black ground, nothing cropped;
  extracted from the finished APK and compared
  against the upload — every region sample identical);
  the dial is now the face's flexible element
  (weighted height, 180dp floor), every other row
  untouched, no scrolling. 814 benches PASS / 0 FAIL.
  Package ca.mrnight.syncfm45, 6.10.2 (38), APK
  71,274,355 B, md5 529f3865a7ec30383bd6751d3a26872c.
  ONE DEVIATION, disclosed in the report and in the
  delivery message: a weighted spacer below the stops
  row, unlisted in the amendment's code reading, was
  removed — left standing it would have split the
  leftover height with the dial and dropped the dial
  below the amendment's own floor; no content row was
  touched. PHONE PROOF PENDING — the icon on his home
  screen, and the whole face, bottom corners and all,
  on one screen. NOTE: the stops row in this build is
  still the row — Ben's topics-window design (button
  on the face, vertical list, add/remove inside,
  23:28–23:29) is a separate scope awaiting his word
  on the last detail (the button carrying the current
  topic's name, Remmy's recommendation).

- **sync fm 6.10.1 — topics back + fresh book**
  (built 2026-12-19 23:19; scope
  SYNC-FM-6.10.1-SCOPE-2026-12-19.md, Ben's tap 23:14;
  report SYNC-FM-6.10.1-BUILD-REPORT-2026-12-19.md,
  shelved 348c546c): seed applied at app start before
  the face draws, extended to fifteen names — Ben's
  ten plus space, science, ufos, archaeology,
  paranormal (Remmy's picks under his delegation);
  one-time history wipe at first start (HistoryWipe,
  flag history_wiped_6101). 777 benches PASS / 0 FAIL.
  Package ca.mrnight.syncfm44, 6.10.1 (37), APK
  70,938,483 B, md5 00f9dedab2d0e5aef458892792f6f79a.
  KNOWN GAP, delivered to Ben in the delivery message
  itself: the wipe's SHELF half will very likely be
  refused on his phone — at first start the new
  package does not yet hold the all-files grant, so
  the shelf told-register.txt (where the 245 live)
  survives, the flag still sets, and the build never
  retries. The topics half is unaffected (seed lands
  in the live private home). Remedies as named to
  Ben: his hand-delete of syncfm-shelf/told-register.txt
  (steps given 23:05–23:07), or a 6.10.2 scope that
  re-attempts the shelf wipe when the grant is first
  seen standing. PHONE PROOF PENDING.
  Ben's ruling (23:20, on Alex's findings, asked for
  and read the same minute): "the way that it works
  right now is fine for me. It seems to be working.
  If number one and two needs to be fixed then let's
  fix it but let's verify this build first." — the
  register's present behaviour is ACCEPTED as it
  stands; findings 1 and 2 are fix-if-needed, not
  fix-on-sight; finding 3 not mentioned, stands open;
  and 6.10.1's verification on his phone comes before
  any findings work.

- **sync fm 6.10 — the facelift** (built 2026-12-19
  23:07; scope SYNC-FM-6.10-SCOPE-2026-12-19.md, Ben's
  tap 23:01; report SYNC-FM-6.10-BUILD-REPORT-2026-12-19.md,
  shelved fb79633a): diagnostics off the face into
  SETUP card 04; STOP built identically to SETUP/SKIP
  (Ben's correction); topic stops thumb-sized (tile
  ≥56dp, box target 48dp, label 12sp, both taps kept);
  DOWNLOAD ESSENTIALS button out of SETUP and card
  04's notes rewritten (the grant is for the register
  and the topics file). 760 benches PASS / 0 FAIL.
  Package ca.mrnight.syncfm43, 6.10.0 (36), APK
  70,938,483 B, md5 f323131543bd4d8b35dba7db92bf1e2c.
  ONE DEVIATION, headline in the report: PhononVoice's
  download machinery was NOT removed — carried benches
  pin startDownload as the fixture for the live
  voice-fetch path, so the scope's orphaning condition
  failed in substance; the button is gone, the
  machinery stands unreachable. Removing it is a
  bench-suite change, a scope of its own. PHONE PROOF
  PENDING — the proof is Ben's thumb and eyes; the
  face-fit question (§5 of the scope) rides on the
  same look.

- **sync fm 6.9 — THE WORKING RADIO, phone-proven
  ON AIR** (2026-12-19 22:20 MST, Ben's screenshot;
  stop/play restart confirmed 22:23): corner
  PHONON · HARPER with no SETUP visit, pill ON AIR,
  TOLD 6, SPK 1, NOW SPEAKING carrying a live
  headline. The chain that got here, all tonight:
  6.6 failed its room test (never wrote) → Alex's
  code review (three findings, left open by name)
  → 6.7 diagnostic (instrumentation only; the stage
  table convicted the Writer lanes across 67 cycles:
  T0 throughout, lanes refusing) → the probe
  (NVIDIA's flagship function DEGRADED on NVIDIA's
  side, verbatim; sibling lightning answers and
  takes reasoning_budget 0) → 6.8 (Ben's design:
  model fallbacks inside NVIDIA's one API, then the
  other APIs; room-proven WRITING, TOLD 21) → 6.9
  (device voice and the engine preference removed;
  Phonon the only voice from the first second).
  Room caveat, proven the same night: WasmDroid's
  emulation kills the app at play when the native
  engine builds — the guest cannot judge speech;
  the phone acquitted the build in one press.
  Alex's three findings (markTold-before-offer,
  register-as-filter on the phone's 245, repeated
  gathering) stand OPEN, untouched. The diagnostic
  readout stays aboard until Ben rules otherwise.

- **sync fm 6.3 — the voice-fetch fix, built +
  delivered** (2026-12-19): Ben's tap + words
  (16:57: "Fix the voice fetch"), on his 6.2 phone
  finding (16:55: "Fetch fails on every voice but
  her"). The diagnosis, proven from the syncfm-62
  code the same hour: downloadOne's read loop reads
  the static `downloading` flag as its abort signal
  before every chunk, and the flag stood only while
  the essentials download ran — the catalogue fetch
  (PhononVoices.fetch → downloadVoiceFile →
  downloadOne) never raised it and refused to start
  while it stood, so every fetch strangled itself
  on the first chunk; Harper arrived because her
  file rides the essentials flow. THE FIX, one
  method in PhononVoice.java: downloadVoiceFile
  holds the wire for its own download — refuses at
  once if the flag already stands (the essentials
  own the wire; the drawer's retry covers the tap),
  otherwise raises it before downloadOne and
  restores it in a finally. The two flows are
  mutually exclusive, the flag's evident intent;
  downloadOne's loop guard is untouched (the
  essentials' abort path, correct there); URL, repo
  routing, roster IDs and VOICE_BYTES verified
  correct and untouched. 607 benches PASS / 0 FAIL
  (the 597 of 6.2 carried whole; VoiceFetchWireBench
  new, 10 checks, source-reading style — and run
  against the 6.2 source it fails exactly the three
  fix checks). Tree diff vs syncfm-62: exactly 4
  files — PhononVoice.java plus one identity line
  each in MainActivity (SF 6.3 tag), PlaybackService
  (airport_lounge_63.mp3), SetupDrawer (BUILD 6.3 ·
  VERSION 6.3.0). The live end-to-end fetch still
  cannot run from this VM (the sandbox network gate
  of 6.2 stands) — not faked; the phone is the live
  proof. Package ca.mrnight.syncfm36, vc 29, 6.3.0;
  APK apk/builds/sync-fm-6.3.apk (8,631,066 B);
  report SYNC-FM-6.3-BUILD-REPORT-2026-12-19.md.
  **PHONE PROOF PENDING** — Ben picks an unfetched
  voice: it fetches once, and the next story comes
  out in that voice; Harper re-pick instant. The
  topics item is parked at Ben's word and 6.3 does
  not touch it.
- **sync fm 6.2 — the bundle: indicator carried,
  topics diagnosed back, the 32 voices, built +
  delivered** (2026-12-19): Ben's bundle ruling
  (16:24–16:26: "Indicator, topics back, and the
  30 voices:)" — corrected by Ben to 32 — "The
  scope covers all three in. This build"), paper
  SYNC-FM-6.2-SCOPE-2026-12-19.md, tapped 16:30.
  (1) THE INDICATOR rides in whole from the
  syncfm-61 base tree (see 6.1, next entry). (2)
  TOPICS: the diagnosis is the deliverable — P1
  proved from the code that Topics.load() is
  shelf-or-nothing with no private fallback and
  the seed loads through the same gate, so a fresh
  package shows GENERAL NEWS alone until its own
  file-access grant is worked; nothing was
  deleted, no code regressed, his ten stand in the
  shelf's topics.txt, and the shipped machinery
  recovers them the moment the grant lands. NO
  production code change — the pilgrimage was the
  mechanism, exactly as the paper allowed. (3) THE
  32 VOICES: the shortlist's roster (10 female /
  10 male / 12 characters) in the drawer's grid,
  per-voice standing in plain words, fetch-on-pick
  to the shelf (download-once, the essentials' own
  downloader), guest voice from the same 32 with
  Same as host the default, Harper the fresh-
  install default; the two-voice bench proof
  (Harper + Captain Silas Blackwater on one handle)
  landed switching per segment at the render
  boundary — finer than the paper's next-start
  brace — and the corner follows guest segments
  too. The live fetch could not be bench-run from
  this sandbox (JDK proxy tunnelling + the
  runtime's direct-TCP gate; evidence filed), so
  the fetch's end-to-end proof rides in the phone
  proof below. 597 benches PASS / 0 FAIL (549
  carried + RosterBench 16, TopicsBackBench 15,
  VoiceFetchBench 17). Package ca.mrnight.syncfm35,
  vc28, 6.2.0; APK apk/builds/sync-fm-6.2.apk
  (8,631,066 B); report
  SYNC-FM-6.2-BUILD-REPORT-2026-12-19.md. PHONE
  PROOF PENDING, in the paper's §5 terms: after
  the pilgrimage his ten stand in the row beside
  general news before he adds anything by hand;
  the corner follows the voice actually speaking
  through every switch; pick an unfetched
  character — it fetches once and the next story
  comes out in that voice; Harper again is
  instant, no fetch; the guest fold offers the
  same 32 with Same as host the default; no
  Kokoro anywhere; gapless play undisturbed.

- **sync fm 6.1 — the corner indicator fix, built**
  (2026-12-19): **never a separate install** —
  folded into 6.2 as its base tree at Ben's 16:26
  bundle ruling (6.1 completed one second after
  the ruling); its phone proof is folded into
  6.2's acceptance above. Ben's ruling, in his
  words (16:22): "The fix is making the indicator
  show what's actually being listened to." 6.0
  painted the face's top-right corner once, at
  build, from the engine preference, and never
  repainted it — on Ben's phone it froze on DEVICE
  VOICE from the fresh-package default while
  Harper was in fact speaking; he caught it by ear
  ("Indicator is wromg"). The corner is a field
  now, painted at build and at every refreshFace
  from StationState.voiceLine — the service's live
  note of what is actually speaking (PHONON ·
  HARPER / DEVICE VOICE / PHONON — LOADING / the
  failure notes, verbatim) — and while no note
  stands it says OFF AIR (the one judgment call,
  named in the report). The preference is never
  consulted for the corner; nothing else changed
  but identity strings. 549 benches PASS / 0 FAIL
  (540 carried + CornerBench's 9, NEW, pinning the
  fix against the shipped face source). Package
  ca.mrnight.syncfm34, 6.1.0; APK
  apk/builds/sync-fm-6.1.apk (8,626,970 B);
  report SYNC-FM-6.1-BUILD-REPORT-2026-12-19.md.
  (Its standalone phone proof — switch engines,
  watch the corner follow the voice that's
  actually speaking — is folded into 6.2's §5
  acceptance, per the annotation above.)

- **sync fm 6.0 — the Phonon engine swap, built +
  delivered** (2026-12-19): Ben's ear verdict
  (15:24, "Phonon is the clear winner") and his
  ruling that Kokoro retires outright (15:25),
  built under the shelved scope paper as amended
  by Ben 15:38 (wrapper-first evaluation, the four
  pre-build items, no UI redesign / no unrelated
  optimization / no NPU, and the marriage
  milestone). Kokoro is out whole — KokoroVoice,
  KokoroFiles, the sherpa-onnx tree, both
  kokoro-libs .so — and the built dex carries zero
  Kokoro/sherpa references (strings + dexdump
  audit). Phonon is in through the smallest route:
  xn-ptts 0.10.0 at its pinned commit
  (18b05be638aeee7b1bcedc3a0db263a91276cdd8),
  built from source on this machine (Ben's
  explicit approval, 15:35), behind a hand-written
  JNI shim over ptts.h — Gradium's Kotlin/JNA
  wrapper evaluated first and set aside with
  evidence (build report P2/P3). Harper is the
  voice; the essentials are 65 MB against Kokoro's
  338 (five files at pinned HF revisions). Blocks
  store the Writer's RAW text now — Phonon
  normalizes numbers itself; the device voice
  keeps the expander at its own speak site. The
  shelf helpers moved to their own Shelf class,
  unchanged. The drawer changed in labelling only
  (PHONON button, one static Harper cell, the
  guest fold's single "Same as host" entry, 65 MB
  download). Route proof and seam proof stand on
  this machine: the from-source runtime rendered
  the ear-test paragraph raw (45.76 s, RMS matching
  the wheel's render), and the exact shipping seam
  spoke the numbers check sentence raw through
  Java -> shim -> runtime. 540 benches PASS /
  0 FAIL (523 carried − 1 retired [OptimizationBench
  item (e), named] + 18 new [PhononBench]).
  Package ca.mrnight.syncfm33, 6.0.0; APK
  apk/builds/sync-fm-6.0.apk (8,626,970 B); report
  SYNC-FM-6.0-BUILD-REPORT-2026-12-19.md. PHONE
  PROOF, CORRECTED (2026-12-19 ~16:19): the
  marriage milestone PASSED by Ben's ear on his
  phone — Harper heard through sync fm's own
  audio output, a story speaking on air. The only
  broken witness was the face's top-right corner,
  frozen on DEVICE VOICE from the fresh-package
  default while Phonon spoke (see 6.1, below);
  Remmy's first reading of Ben's screenshot —
  that the playing voice was the device's — was
  withdrawn at Ben's correction ("I know what my
  device voice sounds like and that was Phonon").
  Still open from §6: numbers-as-speech not yet
  specifically heard; the long listen UNKNOWN
  until Ben runs it.

- **sync fm 5.3 — persistent blocks and the
  background fill, built + delivered** (2026-12-19):
  built on Ben's tap of 15:07 on the scope as
  presented — he un-parked the "written blocks
  surviving a stop" proposal himself from the other
  side (15:06, hearing story → two minutes of music
  → story live): "when I press play that the work
  has happened in the background so each topic has
  a block with 10 stories in it. So there's never
  going to be a chance for dead space." The written
  blocks now live on the shelf beside the book
  (blocks-store.txt, the new BlockStore — plain
  file, written whole on change, at the register's
  address); a start LOADS the stock instead of
  clearing to empty, a stop saves it before the
  slate is cleared, and production tops up from
  what stands. A fill-only run (no speaker, no ON
  AIR face state, no hold music; the status reads
  FILLING) starts when the app is opened and after
  a stream stops, tops every rotation topic's
  block to ten, and ends itself when every block
  stands full. Stock older than 24 hours at load
  is discarded and refilled, never aired (Remmy's
  default, flagged overrule-able); discarded stock
  stays told in the book. Block law unchanged —
  cap, feed, gap order, valve, steer all read
  loaded blocks as fresh ones. 523 benches PASS /
  0 FAIL (495 carried — EpochBench the one named
  update, its header only — plus BlockStoreBench's
  28: the store round trip exact through text and
  file on both addresses, load-replaces-never-
  merges, the fill at the machine ending on full
  with the buffer untouched, staleness at the
  boundary, loaded ≡ fresh under the same
  operations). Tree diff vs 5.2: BlockStore.java
  new; Blocks, PlaybackService, MainActivity,
  StationState changed; Writer / Scout /
  KokoroVoice / SetupDrawer byte-identical.
  Package ca.mrnight.syncfm32 / 5.3.0.
  PHONE PROOF PENDING — Ben presses play cold
  (after a fill has had its chance) and hears
  stories back to back with no music between;
  stop → voice change → play speaks at once from
  stock; stop with full blocks, reopen the app,
  the stock is still there and play is instant.
  Full record: SYNC-FM-5.3-BUILD-REPORT-2026-12-19.md.

- **sync fm 5.2 — the SETUP drawer rebuilt to
  Ben's cleaned page, built + delivered**
  (2026-12-19): built on Ben's ruling — his "Yep"
  of 14:38 (the drawer rebuild) confirmed at
  14:51 when 5.1's SETUP opened wearing the old
  drawer and he said so. Governing text:
  sync-fm-setup-page.html, his cleaned page, read
  whole. The drawer's inside is now his page: his
  header (SYNC FM · SETUP, his subtitle, his intro
  line), his numbered section cards — 01 · VOICE,
  02 · WRITER API KEYS, 03 · STATION TOPICS,
  04 · HISTORY & FILE ACCESS — each header
  carrying its current-setting status line, his
  subheads, his rewritten copy throughout. The
  host voices stand as a grouped grid by family
  (name over a grade/state caption); GUEST VOICE
  folds into VOICE as a nested dropdown (Same as
  host + the 28 voices, grouped) — its own
  section of cards is gone. Function is NOT
  redesigned: every control keeps its 5.1
  behaviour — the same preference keys, save-on-
  tap and applies-when rules, voice tap = choose
  + fetch + preview, the guest stored as
  kokoroSid2, the keys-file picker and its
  result, the lane diagnostic, the shelf grant,
  ADD TOPIC with its status lines (kept under the
  form — his page has no slot for them), topic
  removal, the register readout in the app's
  format inside his story-box, the model/download
  state lines, the open/close behaviour. Every
  departure from his page is named in the report
  (dynamic button states in his label forms, the
  linked keys-file readout kept from 5.1, the
  guest select not re-previewing its standing
  pick). Tree diff vs 5.1: exactly three files —
  SetupDrawer.java rewritten; MainActivity one
  line (the SF 5.2 corner tag); PlaybackService
  one line (the airport_lounge_52 cache name, an
  identity string) — the station machinery
  byte-identical. Benches 495 PASS / 0 FAIL, the
  5.1 suite carried unmodified. Package
  ca.mrnight.syncfm31, versionCode 24,
  versionName 5.2.0; APK apk/builds/sync-fm-5.2.apk
  (signer verified; SF 5.1 and airport_lounge_51
  at zero in the dex; the section titles and his
  header strings present). Report:
  SYNC-FM-5.2-BUILD-REPORT-2026-12-19.md. PHONE
  PROOF PENDING — Ben opens SETUP and sees his
  own page looking back at him; every control he
  tries works as it did in 5.1.
- **sync fm 5.1 — the optimization pass, built +
  delivered** (2026-12-19): built on Ben's tap of
  14:30, from the power audit's §7
  (POWER-AUDIT-5.0-2026-12-19.md) exactly, plus
  Ben's item 10 of 14:31 ("Nvidia, then groq").
  Removals only — no caps, no throttling of
  production; 5.0's mechanism (buffer-first feeding,
  blocks of ten feeding three at a time, the gap
  order, the seed, the book) untouched. THE NINE:
  (1) dry marks survive the rotation refresh —
  wiped only on a membership change, so the
  audit's culprit 1 (the refresh unmarking the dry
  topic every cycle, the churn behind WRITER
  WAITING) is unwired; (2) the all-dry state waits
  on the leave latch like the all-full state
  already did — the ~5 s breath-polls are gone;
  (3) the capped pile is carried across a block's
  fill (new PileCarry) instead of re-gathered per
  story — validate still gates every take;
  (4) Groq gets its leash: reasoning_effort "low",
  the field and floor verified against Groq's API
  by live probe at build time (reasoning_budget is
  refused there outright — HTTP 400 — and "none"
  is not a value Groq offers); (5) backstop polls
  became latch waits (genLoop's 300/400 ms,
  playLoop's 500 ms queue poll → take());
  (6) the rotation refresh is gated on the topics
  table actually moving (Topics.sameTable);
  (7) dead machinery out — writeBridge, the 3.0
  stack-law seam, peekNext, the no-book gather
  doors, Programme's strandIndex (STRANDS itself
  KEPT: load-bearing for the face's topic row and
  Topics' name-clash refusal — named in the
  report); (8) the playItem write-error guard —
  three consecutive write errors abandon the item;
  (9) Kokoro threads 4 → 2 (TTS_THREADS). ITEM 10:
  the cascade runs NVIDIA → Groq → OpenRouter —
  every cycle initiates on NVIDIA (best allowance,
  reasoning_budget 0 since 2.7), Groq leashed as
  the fallback, OpenRouter last and keyless-skipped
  as before; keys are paired to lanes BY NAME
  everywhere (Writer, LaneDiagnostic), so the
  reorder cannot cross a key. Tree diff vs 5.0:
  twelve files (eleven changed, PileCarry new);
  everything else byte-identical. Benches 495
  PASS / 0 FAIL — 474 carried, StackBench retired
  whole (−14, its seam removed), ReasoningOffBench
  5 → 15 (the leash checks + the cascade fixtures),
  DiagnosticBench 30 → 31 (its key-shape fixture
  reworked to the by-name pairing), OptimizationBench
  (16, new: the incident shape, the all-dry latch,
  the gate, the thread constant) and PileCarryBench
  (8, new: the carried pile) added. Fixture (a) —
  the incident shape — FAILS against the 5.0 tree
  and passes against 5.1's (filed:
  bench-5.1-2026-12-19/fixture-a-cross-tree.txt).
  Package ca.mrnight.syncfm30, versionCode 23,
  versionName 5.1.0; APK apk/builds/sync-fm-5.1.apk
  (signer verified; CycleTrace and the old
  hold-music names at zero in the dex;
  reasoning_effort present). Report:
  SYNC-FM-5.1-BUILD-REPORT-2026-12-19.md. PHONE
  PROOF PENDING — Ben's listen: she speaks as
  before with no stutter at two threads; battery
  over a long listen, including letting her run
  past Groq's daily cap into the WRITER WAITING
  state — the churn should be gone, and the drain
  with it. The audit's TO-DO entry is resolved by
  this build.
- **The 1.2 crash case — closed** (2026-12-17 00:50): the
  manifest's relative class names were the whole disease;
  fully-qualified names proven on the phone twice.
- **sync fm 2.0-fixed — live** (2026-12-17 00:54): the full
  feature build (slide, MediaSession, toggles, guest voice,
  programmes, preferences) booted and played.
- **Numbers — proven on device** (2026-12-17 01:06): "the
  ancient Chinese tools are 146,000 years old," spoken
  clean where 1.1 garbled it.
- **sync fm 2.1, the memory release — on air**
  (2026-12-17 01:26): merged freshest-first gather across
  all of a strand's feeds; the private register merges into
  the shelf register exactly once. Bench: PileOrder 7/7,
  RegisterMerge 13/13, Frontier 7/7.
- **Kokoro fp32 — the squeal fixed**: the int8 model
  carried a constant 9,600.6 Hz tone; the fp32 model
  renders clean and ships in the current builds.
- **The dive cycle — diagnosed** (2026-12-17 01:44): the
  Producer's memory proven healthy (TOLD 7/7); the cycle
  is the sameness net's eyesight — a four-deep same-theme
  cluster passed one bare-title judgement at a time.
  Report: SYNC-FM-2.1-CYCLE-DIAGNOSIS-2026-12-17.md.
- **Alex's chain review — complete** (2026-12-17 01:40):
  the four-person chain gone over for kinks; his code
  claims verified line for line against the shipped tree.
- **sync fm 3.6 — the Combined Plan, built +
  delivered** (2026-12-18): built on Ben's tap of
  17:27, from the settled paper
  SYNC-FM-COMBINED-PLAN-2026-12-18.md, on the 3.5
  base — the build Ben stopped as a half fix at 17:19
  ("Supply needs fixed too. I'm not willing to accept
  a half fix" / "Can't test one without the other")
  and re-tapped whole: feeding and supply in one
  build, one joined test. FEEDING: the block machine
  3.4 built restored onto 3.5's registry (Blocks.java
  back; production fills one topic's block of ten at
  a time, one block ahead; promotion only at ten;
  skip-unfilled with rejoin; refresh-on-finish; a
  lean's rotation of one), keys the registry's plain
  strand names — with the one correction from Alex's
  code reading: 3.4's productionTarget() fixated on
  the first unfilled block, and a dry topic starved
  every topic behind it. The correction shipped is
  the dry mark (Blocks.noteDry): a fruitless cycle
  marks its topic, and target selection passes a dry
  topic over while a non-dry unfilled block waits; a
  landed segment, a promotion, a fresh rotation and
  a clear each wipe the marks, and a lean's single
  topic is always its own target — no substitution.
  (The scope §3.3's sentence — selection "advances
  after every cycle, produced or fruitless" — is
  answered in the build report: its own fixtures
  forbid a second consecutive aim only after a
  fruitless cycle, and the Topic Plan §4 has
  production adding to a topic until its block
  stands at ten; the dry mark implements exactly
  that.) SUPPLY: the survey extended first
  (SCOUT-SOURCES.md §§5–10, surveyed and measured
  2026-12-18 in the survey's own way) and
  Scout.CATALOGUE grown by it — music 10,
  entertainment & film 10, sports 7, Canadian &
  local 7, business 8, history 7: 49 new feeds, 82
  in all; the registry, the gather, the filter and
  the pile law untouched. The 3.3 search
  construction stays deleted (0 references in
  sources and dex); 3.4's prefixed keys stay deleted
  with it. Tree diff vs 3.5: five files (Blocks.java
  new; PlaybackService, Scout, MainActivity,
  SetupDrawer) — Producer, Writer, KokoroVoice and
  Topics byte-identical to 3.5. Benches 385 PASS /
  0 FAIL (the 3.5 suite carried at 334 with
  RegistryBench's two catalogue counts 33 → 82
  named; BlockBench 21 and CatalogueBench 12
  restored from the set-aside 3.4 dir, adapted as
  named in the report; ProductionProgressionBench
  12 and MusicSweepBench 6 new). Package
  ca.mrnight.syncfm24, versionCode 17, versionName
  3.6.0; APK apk/builds/sync-fm-3.6.apk. Report:
  SYNC-FM-3.6-BUILD-REPORT-2026-12-18.md. Awaiting
  Ben's phone proofs (the combined plan's joined
  test: the home mix in blocks — ten on one topic,
  then the turn; a lean repeating past ten; a
  name-added topic entering the rotation; and the
  music proof the day began with: add "music", lean
  in, hear it speak).
- **sync fm 3.9 — the Cycle Trace Diagnostic, built +
  delivered** (2026-12-18): built on Ben's tap of
  20:21, from the settled scope
  SYNC-FM-3.9-DIAGNOSTIC-SCOPE-2026-12-18.md, on the
  3.8 base. THE OPEN CASE it answers: on Ben's phone
  3.8 gathers and writes nothing (frames 19:38/
  19:43); HISTORY frozen at 123, last told 18:34 —
  all post-3.5 entries are 3.6's; 3.7 wrote nothing
  either; the drawer's lane test inside 3.8 is
  CLEAN, the lane innocent. The build is the 3.8
  station with observation added and nothing else
  altered: a CYCLE TRACE readout in the drawer,
  under the lane test — per production cycle, one
  line (cycle number and time; target topic; the
  PRE-CAP count, captured inside the gather where
  the feeds' items stand merged, before the pile
  cap; the post-cap count; the validated count;
  the write outcome — not reached / written + the
  lane from the Writer's lastLane / all lanes
  failed; the offer outcome; any exception that
  ended the cycle, by class name only), under a
  standing header (cycles since play, loop turns,
  the told count, the dry-marked topics). Shape
  and counts only — no story text, no key material,
  no prompt or answer text. Tree diff vs 3.8: six
  files, observation seams and identity only (new
  CycleTrace; Scout — the pre-cap count; Blocks —
  a read-only dryKeys(); PlaybackService — the
  seams; SetupDrawer — the readout; MainActivity —
  the tag); Producer, Writer, KokoroVoice, Topics
  and the catalogue byte-identical; search
  construction still 0 references in sources and
  dex. Benches 420 PASS / 0 FAIL — 3.8's suite
  carried UNCHANGED, every bench file
  byte-identical, per the scope's discipline; the
  recorder itself exercised on the JVM (the told
  window's signature line renders: pre-cap large ·
  pile 12 · allowed 0; an exception's message text
  nowhere in the readout). Judgment calls named in
  the report: loop turns counted beside cycles;
  pre-cap read at the gather's merge point, before
  the cap; validated counted as the shipped walk
  accepted (no extra validate() calls — validate
  adopts candidates, so counting past the walk
  would have changed the machine); a
  written-then-dropped copy reads as written; the
  trace resets at engine start and the last run's
  trace stands while off air; the drawer shows the
  most recent 12 cycles. Package ca.mrnight.
  syncfm27, versionCode 20, versionName 3.9.0; APK
  apk/builds/sync-fm-3.9.apk. Report:
  SYNC-FM-3.9-BUILD-REPORT-2026-12-18.md. PHONE
  VERDICT (2026-12-18 20:57, Ben's screenshot):
  cycles 6, loop turns 6, target ai every cycle,
  pre-cap 23, pile 11, ALLOWED 0 — "A loud zero."
  The loop runs, the gather returns, production
  dies at the book: the told window is convicted
  by the machine's own readout (not loop, gather
  or lanes — never reached). Told count 127. The
  fix shape on the table: the told check before
  the pile cap, so the cap applies to untold
  stories only — scoped and built only on Ben's
  word; nothing scoped yet. The instrumentation does
  not ship forward: the build after the fix is
  built from 3.8's tree plus the fix, not from
  this one. The fix was scoped at Ben's tap
  (21:07) and built at his tap (22:30) as sync
  fm 4.0 — the entry following.
- **sync fm 5.0 — buffer-first feeding, built +
  delivered** (2026-12-19): built on Ben's tap of
  06:08, from the settled scope
  SYNC-FM-5.0-BUFFER-FIRST-SCOPE-2026-12-19.md,
  on the 4.0 tree, with Ben's correction of 06:09
  riding in the same build. THE FEEDING: the block
  of ten stands per topic as a RESERVOIR and feeds
  the buffer THREE stories at a time from its top;
  the buffer plays its three, then the next topic's
  block feeds three; production writes new stories
  to the BOTTOM of the block as the top drains,
  keeping blocks full at ten behind the speaker —
  always a story on standby. THE GAP ORDER (Ben's
  short-block rule: "If it has one or two left, it
  can push a story from 50 stories ago"): in-turn
  block → general news' block → a story drawn at
  least fifty back in the register, re-registered
  as a fresh entry as it airs (the valve is
  unavailable below fifty told). A dry topic is
  passed over within the same filling effort, as
  before. GENERAL NEWS is the ONE built-in topic
  (the catalogue's general/world section — its
  nine §4 rows; no filter; togglable, steerable,
  not removable) and the hard-coded ai / science /
  space strands are DELETED from the registry
  seed. BEN'S CORRECTION (2026-12-19 06:09: "Add
  my topics back — add custom, not hard coded"):
  his ten topics (music, sicamous, technology,
  conspiracy, gaming, movies, artificial
  intelligence, openai, anthropic, trump) ship as
  a DEFAULT TOPICS SEED through the custom-topic
  path — at engine start any seeded name missing
  from topics.txt is added to it, persisted, as an
  ordinary custom topic (FROM THE CATALOGUE,
  removable, togglable, steerable); a name already
  standing is untouched and never duplicated, so
  on Ben's phone the seed changes nothing. Tree
  diff vs 4.0: eight files (Blocks — the buffer
  machine; PlaybackService — tendBuffer, the
  valve's production, the airing mark, the seed
  call; Producer — retellCandidate / retellTold;
  Scout — the one-strand seed; Topics — the seed;
  MainActivity / StationState / SetupDrawer —
  membership and labels); everything else
  byte-identical, the book and its 4.0 order
  untouched. Benches 474 PASS / 0 FAIL — 438
  carried (the benches that pinned whole-block
  promotion reworked to the batch law and named
  in the report: BlockBench, SteerBench 23 → 22,
  ProductionProgressionBench 12 → 13, BoxBench
  10 → 11, OneStreamBench, RegistryBench 36 →
  40 with the scope's fixture (c), CustomTopicsBench
  51 → 59 with the seed fixtures, WidenedPileBench's
  table section) plus BufferBench (23, new: the
  scope's fixtures (a) feed-three-and-refill and
  (b) the fifty-back valve). Package
  ca.mrnight.syncfm29, versionCode 22, versionName
  5.0.0; APK apk/builds/sync-fm-5.0.apk (signer
  verified; search construction and CycleTrace at
  zero in the dex). Report:
  SYNC-FM-5.0-BUILD-REPORT-2026-12-19.md. PHONE
  PROOF PASSED (Ben's screenshot, 2026-12-19
  13:56, with a ❤️): SF 5.0 live, readout
  "GENERAL NEWS — NOW PLAYING", a story on air
  in NOW SPEAKING, the row showing GENERAL +
  MUSIC + SICAMOUS + TECHNOLOGY… all checked —
  the seeded customs beside the one built-in —
  and the status pill reading WRITER WAITING:
  production caught up, the buffer fed, the
  standby standing. This
  build answers the dry-state design question
  left standing under 4.0 — that sitting is no
  longer owed.
- **sync fm 4.0 — the told check before the pile
  cap, built + delivered** (2026-12-18): built on
  Ben's tap of 22:30, from the settled scope
  SYNC-FM-4.0-TOLD-CHECK-SCOPE-2026-12-18.md, on
  the 3.8 base (3.9's instrumentation does not
  ship forward — CycleTrace at zero in sources
  and dex). THE FIX for the told window the 3.9
  trace convicted: the Producer gains a READ-ONLY
  told lookup (isTold — the 2.9 doorway's two
  proofs, exact title then exact link, in
  validate's own decision order; it mints no ID,
  adopts nothing, writes nothing), and the gather
  drops the told from the merged, sorted pile
  BEFORE the cap (Scout.dropTold, between the sort
  and capPile), so the cap (12 total, ≤4/source —
  numbers unchanged) shapes untold stories only,
  however deep they sit. produceOne hands its
  Producer to the gather; its validate walk,
  adoption and markTold are exactly 3.8's; a null
  book gathers register-less as before. Tree diff
  vs 3.8: five files (Producer, Scout,
  PlaybackService, MainActivity — SF 4.0,
  SetupDrawer — build line); Blocks, Topics,
  Writer, KokoroVoice and the catalogue
  byte-identical; search construction still 0 in
  sources and dex. Benches 438 PASS / 0 FAIL —
  3.8's 420 carried byte-identical at their exact
  counts (no carried bench pinned the old order:
  they drive the pile steps one by one, and the
  told check was never a gather step before), plus
  ToldWindowBench (18, new): the trace signature
  as a fixture — 23 merged, freshest twelve told —
  allows ZERO under the old order, reproduced, and
  allows from below the window under the shipped
  one; the lookup held read-only (no register
  line, no adoption); a re-headlined told-link
  story drops, an adopted-but-untold story
  survives; the cap's numbers held over the
  survivors. Package ca.mrnight.syncfm28,
  versionCode 21, versionName 4.0.0; APK
  apk/builds/sync-fm-4.0.apk (16,003,873 bytes,
  signer verified). Report:
  SYNC-FM-4.0-BUILD-REPORT-2026-12-18.md. PHONE
  PROOF PASSED (Ben, 2026-12-19 05:37–05:39):
  register untouched, she spoke through a few
  from every topic — HISTORY 127 → 154 (burst
  143–153 at 04:56–04:57), then gathered dry,
  then story 154 told 05:36 as a fresh item
  landed: supply exhaustion, and she SELF-REVIVES
  as feeds publish. The told-window case is
  CLOSED by cure on the phone. Left standing, as
  design not fault: the dry state has no ruled
  behaviour and told never expires — Ben's
  sitting to call.
- **sync fm 3.8 — Blocks Play Unfilled, built +
  delivered** (2026-12-18): built on Ben's tap of
  18:54, from the settled scope
  SYNC-FM-3.8-UNFILLED-BLOCKS-SCOPE-2026-12-18.md,
  on the 3.7 base. Ben's rulings, in his words: "It's
  filling every block of ten before the speaker
  starts 😂 no wonder it's gathering so long" / "A
  block can play unfilled because by the time the
  speaker is done, the next block will be complete.
  That rule was old machinery" / "As long as it caps
  at ten writes per block." The amendment, whole:
  the full-ten promotion gate is REMOVED — a block
  promotes to the speaker at whatever it holds (one
  story is enough) and only an EMPTY block is passed
  over; everywhere the machine asked "is it full?"
  before the speaker may have a block (promotion,
  the take, the steer, the readout's peek) it now
  asks "is it empty?". The ten-write cap stands as
  law on every path (offer refuses an eleventh
  write, fill and refill alike). Production rides
  behind the speaker completing the next block; a
  promoted block takes no more writes. The
  interrupted block's refill stands as behaviour;
  its reach-ten gate falls — it plays at whatever
  it holds when its turn comes. A steer to an
  empty block (scope §2.5): production re-aims at
  the directed topic first (while the block stands
  empty and the topic is not dry-marked), the
  blocks at hand play on, and the directed block
  promotes at the first story it holds — the steer
  is no longer spent by another block promoting.
  Tree diff vs 3.7: four files (Blocks — the
  amendment; PlaybackService — the hold-music cache
  name and two comments the old law falsified;
  MainActivity — corner tag SF 3.8; SetupDrawer —
  the build line) — Scout, Producer, Writer,
  KokoroVoice and the 82-feed catalogue
  byte-identical; search construction still 0
  references in sources and dex. Benches 420 PASS /
  0 FAIL (3.7's 415 carried; BlockBench 21 → 22 —
  skip-unfilled reworked to empty-passes-over, the
  dry section reworked whole, the cold-start and
  no-dry-take fixtures gained; SteerBench 19 → 23 —
  the still-filling steer reworked to promotion at
  four of ten, steer-to-empty and
  interrupted-partial sections new; BoxBench 10 —
  the rejoin reworked to rejoins-at-nine;
  ProductionProgressionBench 12 and OneStreamBench
  15 stand as shipped). Package ca.mrnight.syncfm26,
  versionCode 19, versionName 3.8.0; APK
  apk/builds/sync-fm-3.8.apk. Report:
  SYNC-FM-3.8-BUILD-REPORT-2026-12-18.md. Phone
  proofs PENDING, Ben's ear is the verdict: press
  play and she speaks on the FIRST story (the
  headline proof — the long gathering at start-up
  is gone); block turns arrive without gathering
  waits; steer to a topic she hasn't gathered yet —
  the current block plays on briefly, then the
  directed topic starts.
- **sync fm 3.7 — One Stream, built + delivered**
  (2026-12-18): built on Ben's tap of 18:22, from the
  settled scope SYNC-FM-3.7-ONE-STREAM-SCOPE-
  2026-12-18.md (the One-Stream Outline Ben confirmed
  word for word), on the 3.6 base. Ben's rulings, in
  his words: "Sync is the radio the topics are what
  feeds sync" — SYNC comes OFF the topic row; the row
  holds topics only. Per topic, two controls: the BOX
  (the input switch — on, the topic feeds gathering
  and stands in the rotation; off, it stops
  contributing and leaves the rotation, the stream
  itself untouched) and the BUTTON ITSELF (the steer —
  the current story finishes, the directed topic's
  block plays next even mid-block, announced at its
  head, and the rotation resumes FROM the directed
  block). A block cut short by a steer keeps its
  unplayed stories; production refills it to a full
  ten with fresh stories before it rejoins — Ben's
  worked example: steer away at 3 of 10, seven stay,
  the writers add three fresh, the block returns as a
  brand new ten. The LEAN IS REMOVED WHOLE: no lean
  state, no lean epoch, no buffer discarded on a tap,
  no LEANING readout — the readout names the topic
  whose block is playing, read off the block machine
  itself (Blocks.peekKey → StationState.playingTopic).
  The drawer's per-strand toggles retired; topic
  on/off lives on the face boxes only, writing the
  same "strandEnabled:<name>" keys; ADD TOPIC and the
  topics list stay in the drawer. Box off mid-block
  per scope §2.7: current story finishes, the topic
  leaves the rotation at that junction, its block
  refills to ten before returning. Tree diff vs 3.6:
  six files (Blocks, PlaybackService, MainActivity,
  SetupDrawer, StationState, Topics) — Scout,
  Producer, Writer, KokoroVoice byte-identical; the
  82-feed catalogue untouched; search construction
  still 0 references in sources and dex, and the
  lean symbols (applyLean / applyDial / takeForSpeaker
  / segLean / leanEpoch / DIAL_STOPS / LEANING) at 0
  in the dex with them. Benches 415 PASS / 0 FAIL
  (3.6's 385 carried minus LeanBench's 14, retired
  with the lean; BlockBench 21 and
  ProductionProgressionBench 12 adapted — the take
  loses its epoch, the one-member sections reframed
  as one-topic rotations; SteerBench 19, BoxBench 10
  and OneStreamBench 15 new). Package
  ca.mrnight.syncfm25, versionCode 18, versionName
  3.7.0; APK apk/builds/sync-fm-3.7.apk. Report:
  SYNC-FM-3.7-BUILD-REPORT-2026-12-18.md. Phone
  proofs PENDING, Ben's ear is the verdict: the row
  shows topics and no SYNC; steer mid-block — the
  story finishes, the directed topic starts,
  announced at its head; steer back later — the
  interrupted topic returns as a full block of ten;
  flip boxes off and on while she talks — she never
  stops.
- **sync fm 3.5 — the Topic Identity Plan, built +
  delivered** (2026-12-18): built on Ben's tap of 16:22,
  from the settled paper SYNC-FM-TOPIC-IDENTITY-PLAN-
  2026-12-18.md, on the 3.3 base (the 3.4 tree and its
  block machine set aside whole — see the 3.4 entry
  below). Ben's law: every user topic handled exactly
  identically to the three built-in strands, because
  the stock three will one day be removed and the
  station will run on user input alone. What 3.5
  carries: Scout's strand tables are one REGISTRY —
  register / unregister, seeded with the three built-ins
  (their diets, no filter, their labels); a user topic
  registers the whole verified catalogue (33 ranked
  feeds, SCOUT-SOURCES.md §§1–4, carried as data from
  the set-aside tree and verified URL for URL) as its
  feed table with its own name as its filter, or its
  own hand-written feeds unfiltered when it has them;
  the filter is a step inside the one gather (a null
  filter walks 3.3's path untouched); aim, braid, lean,
  toggles and labels resolve against the registry by
  name — the Aim class, the custom key prefix and the
  separate custom species are DELETED; the 3.3 search
  construction (the Google News endpoint) is deleted
  from the base and does not come back with the revert
  (0 references in sources and dex); the drawer's
  source line reads FROM THE CATALOGUE for a name-only
  topic, a feed count for a diet topic; strand toggles
  are keyed by name ("strandEnabled:<name>") for both
  species. Everything else stands as 3.3 shipped it —
  the tree diff is five files (Scout, Topics,
  PlaybackService, SetupDrawer, MainActivity).
  Benches 334 PASS / 0 FAIL (the full 3.3 suite carried
  at its counts, CustomTopicsBench 52 → 51 as named in
  the report, RegistryBench 36 new — the catalogue held
  against the survey file itself, registries at one /
  three / five strands, the identity and parity
  fixtures). Package ca.mrnight.syncfm23, versionCode
  16, versionName 3.5.0; APK
  apk/builds/sync-fm-3.5.apk. Report:
  SYNC-FM-3.5-BUILD-REPORT-2026-12-18.md. Awaiting
  Ben's phone proofs (the home mix speaks as on the
  working line; add "music", tap in, hear it speak —
  the flow that stalled on 3.4; lean back to SYNC and
  hear the mix resume).
- **sync fm 3.4 — the Topic Plan, built + delivered**
  (2026-12-18 15:04): built from the settled paper, not
  improvised — Ben called the halt at 14:27 ("No let's
  stop improvising. Let's make a plan."), ruled the
  plan's sections in the sitting that followed, and
  tapped "Settle the plan — build the next version from
  it" at 14:53. The plan:
  SYNC-FM-TOPIC-PLAN-2026-12-18.md. What 3.4 carries:
  the Scout holds the full verified catalogue (33 ranked
  feeds, SCOUT-SOURCES.md §§1–4) and a name-only topic
  gathers by sweeping it, keeping items that match the
  name in title or gist ("If the story is on topic, it's
  good"); production is restructured into blocks of ten
  per topic — home rotation, refresh-on-finish,
  production ahead of the speaker, skip-unfilled with
  rejoin, a lean repeating the leaned topic's blocks;
  the 3.3 Google News search construction is DELETED
  (0 references in sources and dex); the drawer's
  source line for a name-only topic reads FROM THE
  CATALOGUE. Benches 329 PASS / 0 FAIL (BlockBench 21
  and CatalogueBench 12 new; CatalogueBench holds the
  shipped catalogue against the survey file itself, URL
  for URL). Package ca.mrnight.syncfm22, versionCode
  15, versionName 3.4.0; APK
  apk/builds/sync-fm-3.4.apk. Report:
  SYNC-FM-3.4-BUILD-REPORT-2026-12-18.md. Awaiting
  Ben's phone proofs (ten on one topic, then the turn;
  a lean repeating past ten; a name-added topic entering
  the rotation from more than one source).
  **SET ASIDE (Ben's ruling, 2026-12-18 16:13):** 3.4's
  first phone run stalled on every topic — gathering
  for ~20 minutes, nothing written. Ben's verdict:
  "Nothing's wrong with the machinery. Something you
  changed broke it. So go back to the previous version
  that was working and re-add the topic." 3.4 and its
  block machine are set aside whole under the Topic
  Identity Plan (SYNC-FM-TOPIC-IDENTITY-PLAN-
  2026-12-18.md); 3.5 (above) is built on the 3.3 base
  instead. The block model is set aside, not killed —
  it gets its own plan on top of a station whose topics
  work, if Ben calls for it. The 3.4 stall was never
  root-caused — closed by revert at Ben's order,
  recorded as such, not as a fix.
  **ROOT CAUSE FOUND (2026-12-18 17:11):** Alex
  inspected the shipped 3.4 source first-hand (Ben
  required the inspection before accepting his route
  ruling) and found it in Blocks.productionTarget():
  it returns the first topic whose block is not full
  and keeps returning it until it reaches ten —
  head-of-line blocking. A topic that cannot fill
  its block monopolises production; no other block
  ever fills. Playback's promote() already skipped
  unfilled blocks; production never cooperated.
  Alex's revised ruling: restore blocks on the 3.5
  base with production-side skip. Ben tapped the
  build 17:15, stopped it as a half fix at 17:19,
  and re-tapped it whole under the Combined Plan at
  17:27 — see the 3.6 entry in DONE.

## To do

- **Battery drain** (Ben's eyewitness, twice noticed
  2026-12-17; first raised 2026-12-16, when that
  instance traced to the essentials download over
  roaming LTE and the listening drain was left open —
  now judged by Ben: the listening drain is real and
  unusually fast). Next batch: a power audit. Suspects
  (labelled): Kokoro fp32 synthesis (inherent price);
  the wake cadences (2 s writer latch, 500 ms play
  poll, 80 ms music ticker since 2.2); the starvation
  loop's re-gather churn. Separate the price from the
  waste; fix the waste. **Power audit done 2026-12-18
  (code-read of the 2.9 tree): POWER-AUDIT-2026-12-18.md** —
  price: Kokoro fp32 on 4 threads, one sweep + one Writer
  call per story, the screen when on. Waste: the 80 ms
  hold-music ticker never rests (~45,000 wakes/hour even
  while she speaks), idle polls at 300–500 ms, and
  fruitless-cycle churn in the starvation era. No wake lock
  held. Batch shape proposed there, Ben's call after the
  2.9 verdict; nothing built.

- **Next batch — scope being assembled** (Ben, 2026-12-18
  12:39): the next install is not just the stack and the
  battery fixes. Known inclusions so far: the ruled
  stack-of-ten; the power-audit waste fixes (park the
  80 ms hold-music ticker, latch the idle polls); and
  the SETUP page re-themed to Ben's Live Synthesis UI —
  the theme he designed by guiding Gemini (obsidian /
  violet, Space Grotesk + JetBrains Mono styling) — with
  the real five-group SETUP controls, keys and lane
  diagnostic living inside that themed shell (the theme's
  Plus the one-single-stream model: topic taps set a
  held lean (ruled 12:43), not a station switch.
  Plus the topic-button fix (Ben's bug report,
  2026-12-18 12:44): he presses a topic button and
  nothing happens until he presses pause or stop,
  then it switches. Code read (Remmy, same day):
  a tap only schedules a pending slide; the slide
  executes at a story-junction check inside the
  speaker loops, and pause/stop force exactly the
  state changes that make the pending tap land —
  which link fails in normal play is unchecked.
  Under the one-stream model the fix is a removal:
  no slide to wait for — a tap retargets the next
  gather at once (held lean), the speaking story
  finishes, the stream turns within a story or two.
  Plus the stop/play fix (Ben's bug report,
  2026-12-18 12:47): stop the stream, press play,
  and it perpetually gathers. Code read (Remmy,
  same day): the state that matters (running,
  buffer, dialPos) is static and survives the
  stop; the writer thread is torn down by
  interrupt — a request, not a kill — and a new
  one is started under a null/alive guard, so the
  loop a restart gets is not provably the clean
  loop a first start gets. Exact failing link
  unproven; Ben's symptom is the fact. Batch fix
  direction: an engine epoch — every loop carries
  its run's number and exits deterministically
  when the number moves on, and a start does not
  declare itself until the old loop is dead.
  BATCH APPROVED (Ben's tap, 2026-12-18 13:09)
  and BUILDING in the background: all six items
  as one 3.0 delivery. Scope:
  SYNC-FM-BATCH-SCOPE-2026-12-18.md.
  3.0 BUILT + DELIVERED 13:27 — benches
  247/247 (Stack 14, Lean 14, Epoch 14 new),
  dex audit clean, slide machinery at 0 refs.
  Awaiting Ben's phone proofs.
  PHONE VERDICT (Ben, 13:32): "It's pretty
  much perfect!" Batch accepted on his phone.
  CORRECTION (Ben, 13:32): the SETUP recolor
  was not his theme. He chose the drawer
  (13:34); 3.1 built + delivered 13:42 with
  SETUP as the slide-up drawer and
  SetupActivity removed. PHONE VERDICT
  (Ben, 13:46): "Fuck yes :)" — closed.
  drawer was a placeholder for the real contents, per
  Ben). Ben said there will be different/more fixes in
  the batch too; those are not enumerated yet. No build
  until the batch scope is frozen and tapped.

## Proposals

- **One single stream** (Ben, 2026-12-18 12:42;
  fork RULED 12:43): there are not separate stations
  to switch between. There is one stream; a topic
  option steers the stream — it does not switch
  stations. The lean is HELD: one tap on a topic and
  the stream keeps leaning that way until Ben taps
  SYNC (the home mix, no lean) or another topic.
  Design ruled for the batch being assembled; not
  built yet.

- **The face as the logo** (Ben, 2026-12-17 15:19):
  the pause-face (bars + smile) becomes the station's
  mark, ring stripped. Logo = the face at rest; the
  ring remains dial furniture in the app. A drawn
  logo sheet (face alone, face + wordmark, icon
  version) when Ben calls for it.


- **The new face** (Ben's design, made by guiding
  Gemini, 2026-12-17; approved by Remmy at Ben's ask):
  the Live Synthesis UI — tick-marked dial, state arc
  (fast gather / slow air), status pill, NOW SPEAKING
  panel, channel row; the SETUP drawer is a shell for
  the real five-group SETUP. Smiley ruling (Ben,
  14:49): the smiley appears only in the playing state
  — it IS the pause face (v3: the eyes are the pause
  bars); the triangle shows when stopped/paused.
  Animation (Ben, 14:49): while the smiley shows, it
  lives — the face drifts left-right, looking around,
  and squashes vertically to blink; occasional, not
  constant (a blink every few seconds, a glance now
  and then). The mouth (Ben, 14:50): reacts to sound so
  the face looks like it's talking — driven by the real
  playback amplitude; voice only, never the hold music
  (under music the face smiles, blinks, glances). Port
  is native, Remmy's hands, batched; queues behind the
  starvation ruling unless Ben reorders. MOCK-UP
  (Ben's order, 2026-12-17 14:51): built by Remmy from
  his page, corrected through his rounds — circle
  struck (the button is the circle), pause-glyph
  proportions from his v3, mouth max −20%, blink =
  eyes only shrunk 80%, glyphs enlarged, pulse ring
  centred on the dial. Artifact `sync-fm-face-mock-up`.
  Ben's verdict, 15:09: "I love it." The mock-up is
  the approved picture for the port. Amendment
  (Ben, 15:19): a HAPPY expression — eyes squash
  vertically and spread wider apart. Built into the
  mock-up at Ben's tap (flash at each story start
  and on return from hold music); Ben, 15:22:
  "I love it." Approved as built — part of the
  port spec.

- **2.4 — DELIVERED, face phone-proven** (approved by Ben, 2026-12-17
  15:13, "Go ahead"): Item A DONE 15:30 —
  ProductionDemand replaces the StartTrigger latch;
  story start runs a gather-and-produce cycle even
  at a full buffer; floor untouched as backstop;
  voice-level hook shipped (currentVoiceLevel, RMS,
  voice only, 0 on the TTS fallback — named limit).
  Full suite 169 PASS / 0 FAIL (DemandBench 11/11:
  cycle at 0 ms from a story start at full buffer;
  three starts, three cycles; coalescing exact).
  Item B DONE ~15:42 (Remmy's hands): the living
  dial ported whole — pause-face, eyes-only blink,
  glance, talking mouth on the real voice level,
  happy grin at story starts, pill, bordered
  controls, boxed active stop, NOW SPEAKING eq.
  Assembled and verified: builds/sync-fm-2.4.apk,
  15,987,489 B, package syncfm12, vc5 / 2.4.0,
  label "sync fm 2.4". PHONE-PROVEN 15:56, Ben:
  "He's adorable and he works." One defect out of
  the first listen: the mouth moves but is NOT in
  sync with the audio — diagnosed same hour: the
  level was read at write time, ~1 s ahead of the
  speaker. Fixed in 2.5 (below).
- **2.5 — DELIVERED, awaiting Ben's ear** (built on
  Ben's tap, 2026-12-17 15:58; delivered 16:01):
  mouth level read at the AudioTrack playback head
  (the samples sounding now), face reads it on its
  own 90 ms clock. MouthSyncBench 11/11, full suite
  180 PASS / 0 FAIL. Package syncfm13, vc6 / 2.5.0,
  label "sync fm 2.5". Not Done until Ben's ear
  judges the sync on his phone.
- **2.6 — BUILT, bench-verified** (Ben's tap 16:21;
  built 16:26): the reduced chain. One cycle makes
  one story; the buffer-leave latch is the only
  production trigger; an empty buffer is its own
  trigger. Piles, the four-round hunt, the decks,
  ProductionDemand and the slide bridge removed —
  dex audit: 0 refs to the removed machinery.
  Bulletin kept as Ben's named exception. Benches
  162 PASS / 0 FAIL, TriggerBench 11/11. Package
  syncfm14, vc7 / 2.6.0, label "sync fm 2.6". Phone
  proof in TO-DO.
- **Madeline watch item** (Ben's ear, 2026-12-17
  ~15:57, on 2.4): the host said something about a
  Madeline joining the discussion, then the station
  changed topic. No such person exists — either the
  Writer invented a guest or a gathered story's
  phrasing sounded like one. Watch: no invented
  people on air; if it recurs, find the segment in
  the register by roughly when Ben heard it.
- **2.4 fix — gather at story start** (Ben's ruling,
  2026-12-17 15:11, rejecting the silence-vs-repeats
  framing): Item D shipped as a latch (awaitKick(2000),
  PlaybackService:1071) that never starts a gather.
  The fix makes story start fire a real
  gather-and-produce cycle; buffer floor stays as
  backstop; book/context untouched. Acceptance in his
  terms: story follows story, no gathering stall, no
  dead air.

- **The two-build plan (Ben's ruling, 2026-12-20 03:54, on
  Alex's assessment of the three-audit comparison).** Build 1:
  THE REDUCTION — scope SYNC-FM-6.14-REDUCTION-SCOPE-2026-12-20.md,
  shelved 2c6261d8. Dead core out, HistoryWipe out, legacy
  Programme out, bumper floor corrected, markTold reordered;
  two recommendation lines in the paper (steer apparatus out;
  programme register shelved) stand as Remmy's, strikeable by
  Ben at the tap. Build 2: the play road + controls (the
  6.13.2 thread) — separate scope, written only after Build 1
  is phone-proven. The builds are never combined.
  Ben tapped the paper as written ("Go," 2026-12-20 03:55) —
  both recommendation lines stand. Build dispatched delegated
  the same minute; delivery + report owed to Ben on landing.

- **6.14.0 PHONE — the bumper is ON AIR (2026-12-20 04:18,
  Ben's screenshots).** NOW SPEAKING: "bumper," then a news
  story — the first bumper ever heard on the station, the
  40-word-floor defect dead on the only instrument that
  counts. Listening note (Ben): the bumper he heard was "not
  really night shift related" — it aired, but didn't carry
  the hour's theme to his ear. A brief-strength question,
  logged, unscoped; not part of Build 2's territory.

- **Bed rulings from the 6.14.0 listen (Ben, 2026-12-20
  04:22–04:23) — inputs to Build 2's paper.** (1) "I don't
  want that": music between everything is NOT wanted — the
  bed swelling at every join is ruled out as the station's
  normal behaviour. (2) Evidence: a full minute of bed before
  the next story started on 6.14.0 — at that join nothing was
  ready to say, so the bed covered a whole production cycle.
  Ben's own diagnosis, confirmed against the audit's road:
  the buffer isn't filling fast enough — production is serial
  (gather silence budget, lane cascade, whole-segment render)
  and the speaker can catch it. Build 2's paper takes both:
  production stays ahead of the speaker, and the bed stops
  papering over joins.

- **The front-wait ruling (Ben, 2026-12-20 04:25) — the
  governing line for Build 2's play road.** "I'd rather wait
  at the beginning for the writing to get ahead of the
  speaking." One honest wait at press-play while production
  builds its lead; then the speaker walks behind a stocked
  buffer and joins are breaths. The wait moves to the front
  of the broadcast, where radio has always put it, instead of
  being taxed at every join.
  Sharpened one minute later (04:25): "Speaking shouldn't
  talk until there's a full chunk ready to go." The lead is
  measured in whole chunks, not segments — the speaker's door
  opens on a full chunk standing ready, and production holds
  its one-chunk-ahead distance from there.

- **The broadcastability pass (Ben, 2026-12-20 04:25) —
  Build 2 design input.** "The chunk needs to be looked over
  and checked — not for fact or anything, but for
  broadcastability: phrasing, pacing, etc." Before a chunk
  airs, the assembled chunk is read whole, as a listener
  hears it: phrasing that trips the tongue, pacing across
  the joins, the feel of items side by side. Explicitly not
  a fact check. The front-wait ruling is what buys it time:
  a chunk standing a full chunk early can be read over while
  the previous one airs.
  With it (04:26): formatting is part of the pass — "I
  believe formatting is going to do a lot as well for the
  voice models." The text's layout is the voice's sheet
  music: punctuation, sentence length, and breaks are what
  the speech engine takes its pacing and breath from, so
  the pass checks how the chunk is written down, not only
  what it says.
  And its instrument (04:26): "maybe the writer needs a
  formatting skill so it knows how to do it" — a written
  formatting discipline for the Writer, carried in its
  broadcast skill paper: how to lay a segment out for the
  voice. The pass then checks the chunk against the same
  page the Writer wrote from.

- **Scout's niche discipline, late night (Ben, 2026-12-20
  04:27) — editorial bundle.** "Make sure that the scout is
  very strict about the niche — no sports during the late
  night hours please. Things like that. Keep it on the
  darker mysterious side." Prompted by a Test-cricket story
  airing in the small hours of 6.14.0. The hour's character
  governs what Scout may bring home, strictly — for the
  night chunks the theme brief stops being a steer and
  becomes a gate.
  Correction and widening, one minute later (04:27): sports
  are out at EVERY hour, not only the night — "I don't have
  any sports added to my interests so I don't even want them
  in the daylight hours." The cricket reached air through
  the DISCOVER side of the blend, out of the untouched
  catalogue; the ruling closes that door: a family that is
  not among his interests does not get discovered onto his
  station. The night-niche strictness stands as its own
  rule beside it.

- **The dial and the programme — verified (Ben's listening
  call, 2026-12-20 04:28; checked in the 6140 tree).** "I
  don't think that the dial affects the program — it's all
  written outside of the dial's influence." Correct: the
  blend is read in exactly two places, both free-stream
  machinery (Blocks' discover draw; writerLoop's blend
  coin). Programme production answers to the rundown and
  the chunk themes only (Scout.steerByTheme); the dial
  never reaches it.

- **Build 2's paper written (Ben's word, 2026-12-20 04:30).**
  SYNC-FM-6.15-PLAY-ROAD-SCOPE-2026-12-20.md, shelved
  4d61f4a1. Governing sentence: wait at the beginning, never
  in the middle. Carries the front wait, the bed standing
  down, a real pause, honest skip, the programme as default
  with the big live toggle on the face, and one strikeable
  recommendation (the dial stands down in programme hours,
  honestly labelled). Stage 0: the changed face is drawn on
  the standalone template for Ben's eyes before any build.
  The build starts on his tap on the paper.

- **Build 2 paper approved; Stage 0 drawn (2026-12-20
  04:32).** Ben's "Approved" on the 6.15 paper released the
  drawing, not the build. The standalone template now
  carries: the big PROGRAMME / FREE STREAM toggle under the
  header (programme active by default); the dial stood down
  and dimmed in programme mode with the note "BLEND STEERS
  THE FREE STREAM"; the centre tap as pause/resume only;
  STOP THE STATION as its own small button; and a front-wait
  state — starting from stopped shows LOADING / "Loading
  the first chunk — the writing gets ahead of the speaking"
  before the first story. The build starts only when Ben
  approves the drawing.

- **Setup page drawing board (Ben's word, 2026-12-20
  11:41: "Setup page needs love first" / "I'll need the
  html and css").** mockups/sync-fm-setup-template.html —
  the drawer's six cards as they truly stand in 6.14.0,
  redrawn in the face's language (same variables, mono
  labels, lavender on OLED), collapsible like the real
  drawer; card 06 tagged RETIRING · MOVES TO THE FACE.
  Ben designs from the HTML/CSS, as the face began. The
  6.15 build waits behind his setup drawing, as it waited
  behind the face drawing.

- **Setup page design SETTLED by Ben's hand (2026-12-20
  11:47).** He returned the drawing board edited
  (upload: sync-fm-setup-page-fixed). His changes, read
  first-hand: (1) card 06 PROGRAMME deleted outright —
  no tag, no farewell; the drawer simply has five cards;
  (2) intro copy cleaned to product words ("Open a
  section to review or change its settings."); (3) the
  drawing-board framing dropped — title is now just
  "sync fm — SETUP", the file IS the setup page;
  (4) the disclosure script made proper: aria-controls /
  aria-expanded, section ids. Everything else — the look,
  cards 01–05, footer — stands as drawn. His file now
  stands in mockups/ as the setup design of record.
  Both drawings for 6.15 are settled: the face (Stage 0,
  "It's beautiful") and this setup page. The build awaits
  his word.

- **6.15 BUILD DISPATCHED (Ben's tap, 2026-12-20 11:48).**
  Delegated build under the shelved paper (4d61f4a1) plus
  Ben's setup amendment, full paper text carried to the
  builder verbatim: front wait, bed stands down, real
  pause, honest skip, programme default + live face
  toggle, dial stood down in programme mode; face
  converted mechanically from the approved Stage 0
  drawing; setup drawer converted from Ben's settled
  five-card design, card 06 removed whole. Package
  ca.mrnight.syncfm54, vc47. Report + APK return to Remmy
  for verification before delivery.

- **THE SOURCE SHELF — proposal received (2026-12-20
  12:15).** Ben pasted a content-source architecture
  ("A present for Scout"): 20 niche shelves, Scout
  searches only the active shelf, strict niche isolation,
  shelf/schedule/permissions kept separate; its own
  closing: proposal only, populate shelves with verified
  sources before building machinery. Filed verbatim at
  SOURCE-SHELF-PROPOSAL-2026-12-20.md with provenance
  (pasted, not Ben's wording, not ruled). Belongs with
  the editorial build's Scout niche gate and the parked
  ranging-Scout sitting. 6.15 untouched by it.

- **6.15.0 · THE PLAY ROAD — BUILT and DELIVERED
  (2026-12-20 12:16).** Package ca.mrnight.syncfm54,
  vc47, APK 71,307,185 B, md5
  382a2cc84e9f02f144a3b247dcc9ffe5 — verified first-hand
  by Remmy at delivery (size + md5 + report read).
  Benches 1148 PASS, 0 FAIL (1083 + 58 PlayRoad + 6
  Bridge §4 + 1 Facelift §2; VideoLayerBench §7 retired
  by name, its premise ended with the Stage 0
  conversion). All six paper items + Ben's setup
  amendment in. Report SYNC-FM-6.15-BUILD-REPORT-
  2026-12-20.md, shelved 178b24a8; build script shelved
  e709a341. Named in the delivery: a mode flip pays the
  new mode's front wait; drawer kept the fuller working
  content where Ben's file summarised (32 voice cells,
  full credit line, keys-card labels); one pre-existing
  hazard named not fixed (a produceChunk exception could
  leave a chunk waiting out its hour — production-
  machinery scope). Awaiting Ben's phone listen against
  the paper's five acceptance points.

- **6.15.0 PHONE FAULT — pause does not pause
  (Ben, 2026-12-20 12:18).** His report: "The pause
  button isn't pausing"; "The stop button works
  though." Eyewitness stands over the benches
  (1148 PASS included pause pins — the bench is not
  his phone). Remmy's first trace of the 6150 tree:
  face tap → FaceBridge.playToggle → togglePlay →
  ACTION_TOGGLE → pauseSpeech; the free voice player
  (playItem) honours the flag within ~200 ms; phase
  word and speechReady latch read correct. Not yet
  convicted: whether the bed/music and video paths
  honour the pause, and what was sounding when he
  tapped. Awaiting his answer (voice / music / video;
  did the face change). A 6.15.1 correction build
  follows conviction — a fix of this build, not new
  scope.

- **6.15.1 · THE PLAY ROAD, RE-BASED — scope tapped and
  build DISPATCHED (Ben, 2026-12-20 12:41).** His
  ruling: revert to the 6.14 base and re-apply the play
  road plus the fixes, AND add the loading indicator.
  Paper SYNC-FM-6.15.1-REBASE-SCOPE-2026-12-20.md,
  shelved d6db4501 (read-back 6,192 B verified). Base =
  syncfm-6140 copied whole; the 6150 tree is evidence
  only, nothing carried over. Drawer rule absolute:
  Ben's five-card design as STYLING on the 6140 section
  machinery; card 04 keeps its 6140 construction.
  Indicator: the face's status line speaks the engine's
  real state during the front wait and dry spells
  (gathering / writing / rendering / how much stands
  ready / waiting on a lane), derived, never invented.
  Package ca.mrnight.syncfm55, vc48. The stopped
  earlier 6.15.1 patch build stays stopped — this
  re-base supersedes it. Day programme and the
  produceChunk proofing remain Ben's word, not in.

- **6.15.1 · THE PLAY ROAD, RE-BASED — BUILT and
  DELIVERED (2026-12-20 13:04).** Package
  ca.mrnight.syncfm55, vc48, APK 71,307,185 B, md5
  5298f31e9c8f02eab064beb3e2731974 — verified first-hand
  by Remmy at delivery (size + md5 + report read + the
  shipped face's tap handler read in the 6151 tree: no
  state discards the tap). Benches: baseline 1082/1
  (BridgeBench §1 template drift, named) → final 1182
  PASS, 0 FAIL. Finished tree differs from 6140 in
  exactly eleven files; drawer machinery byte-for-byte
  the base's; card 06 removed whole. Report shelved
  df2e7ce5, script 46832a3e, both read-back verified.
  Named at delivery: indicator counts ride only while
  the front wait stands; produceChunk hazard unfixed by
  ruling (now visible); a mode flip while paused lands
  at the first take after resume; drawer keeps the full
  CC-BY credit and fuller working content. Awaiting
  Ben's phone listen — pause over the opening music,
  card 04 clean, the status line telling the truth.

- **6.15.1 FIRST PHONE SIGHTING (Ben's screenshot,
  2026-12-20 13:43).** The face in programme mode,
  LOADING, dial stood down with its note, STOP THE
  STATION present, CHANNELS (15) — and the indicator
  alive and telling the truth: "Waiting on a writing
  lane — 1 of 5 slots ready..." under STANDING BY.
  The closed door of 12:22 is open: the wait is now
  visible, named, and counted. Still unproven in this
  shot: the chunk completing into speech, pause over
  the opening music, card 04's rendering. His listen
  continues.

- **Card 04 history — diagnosis ordered before any fix
  (Ben, 2026-12-20 14:26).** Ben tapped the header
  correction, then redirected in the same breath: "the
  issue is the history is not being generated… don't
  just fix an issue we can't figure out. Find why it's
  not populating with the history first." NO build
  dispatched; the header fix waits behind the cause.
  First trace of the 6151 tree (Remmy, hands-on):
  programme production DOES mark into the book card 04
  reads (prod.markTold in produceChunk's bulletin and
  story paths; Producer.toldList reads the same
  register file both instances resolve — shelf when
  granted, else the package's private file). Live
  candidates: (1) this install's book started empty —
  fresh package, shelf not linked, the 49 stories live
  in the previous package's private files — and marks
  land only as segments finish writing, while
  production crawls (1 of 5 slots, lanes slow); (2) a
  silently failed Producer would leave production
  bookless (the code permits it quietly). Awaiting
  Ben's phone facts: what the register says now, and
  whether the count moves after a story airs.

- **History cause CONVICTED (Remmy's trace, 2026-12-20
  14:42).** The register machinery is unchanged since
  the 5.3 design (Shelf.java byte-identical 6131→6151;
  grant test = Environment.isExternalStorageManager(),
  the per-app all-files toggle). Every build is a new
  package, so the grant resets each install: until Ben
  taps GRANT FILE ACCESS in card 04 on THIS install,
  the register lives in the package's private folder —
  born empty, dies with the app — while the station's
  real book stands in the shared syncfm-shelf folder.
  "Make it do that" = the grant, in Ben's hands, no
  code. Sequencing ruled by Remmy and told to Ben:
  grant AFTER the header correction build lands, so he
  grants once on the final package.
- **6.15.2 header correction DISPATCHED (Ben's tap
  14:26 + "Proceed" 14:42).** Delegated; base 6151 →
  6152, package ca.mrnight.syncfm56, vc49. Only change:
  the section meta leaves the title row for its own
  full-width line beneath it, in every section header.
  Report + APK return to Remmy for verification.

- **6.15.2 THE CORRECTION delivered (2026-12-20
  14:46).** Header only: the section meta now stands
  on its own full-width line beneath the title row in
  every card header. 1,183 benches pass, one new pin
  (the meta's own line — the pin that would have
  caught this). APK 71,307,185 B, md5
  e0e81a3b9a3dd075d4ffca3b43a14b2f, package
  ca.mrnight.syncfm56, vc49. Report shelved 31f9e1d2;
  script shelved 1a9ce9ab. Phone acceptance pending:
  card 04 opening clean, register and diagnostics
  readable — and Ben's GRANT FILE ACCESS on this
  install brings the shelf book home.

- **Presenter promised a song, a science story aired
  (Ben's report, 2026-12-21 08:53, from last night's
  listening).** Added to the gap investigation as
  Lane 1b: when are intros written relative to slot
  production, and what substitutions can land after
  an intro is written. Findings in
  GAP-INVESTIGATION-2026-12-21.md when it lands.

- **Gap investigation REPORTED (2026-12-21 09:02).**
  Headline: the gaps are mostly the programme's shape,
  not a sick machine — a chunk's items air back-to-back
  and the bed covers the rest of the hour; speech chunks
  carry 9–23 min of content, so 35–50 min of bed per
  hour is the ordinary case. On top: cascade worst cases
  (~10 min all-silent front wait per chunk; no total-
  duration cap on a lane call), the poisoned-chunk hazard
  mechanised (a throw leaves a half-made chunk standing
  for its hour), and the free stream's round law (a fully
  failed round = 5–10 min before retry). Song-into-
  science: three mechanisms proven possible; the retry
  sweep reordering chunk 1 (01:00/13:00) matches beat for
  beat. 44 verified new feeds found — the dark niches
  currently have ZERO RSS representation (Reddit mirror
  only). Full report: GAP-INVESTIGATION-2026-12-21.md.
  Fix decisions are Ben's: pace/fill the chunk's hour,
  cap lane calls, catch inside produceChunk, presenter
  links written against what stands, add the 44 feeds.

- **Fill direction named by Ben (2026-12-21 09:09).**
  His words: the programme should be "filling up a
  block not just one story and one Reddit thing and
  one news story it needs to fill up enough to fill
  up that chunk." Remmy's read-back, offered for his
  tap and NOT yet tapped: each slot fills to its own
  minutes at the schedule's speaking pace; music and
  video slots keep their own lengths; a slot whose
  pile runs dry stands short rather than inventing
  material; cost named — writing lanes carry several
  times the load, first chunk's front wait grows,
  Scout's chunk-ahead lead covers most chunks. Next
  step awaiting his word: the scope paper ("Write
  the scope paper — fill every slot to its minutes").
  No paper written, no build authorised. The other
  investigation decisions (lane cap, produceChunk
  catch, presenter links / retry order, 44 feeds)
  remain open and separate.

- **6.16 FILL THE CHUNK scope paper WRITTEN and shelved
  (2026-12-21, Ben's tap).** Governing sentence: "A slot
  is done when its minutes are full, not when its first
  item lands." Speech slots fill to their span minutes
  (140 wpm) or stand short on a dry pile; presenter/
  music/video untouched; the indicator counts minutes;
  front wait stands. Not in it: lane cap, poison catch,
  presenter-link/retry-order fix, cross-slot borrowing,
  the 44 feeds (own tap), the editorial build (this goes
  before it). Paper:
  SYNC-FM-6.16-FILL-THE-CHUNK-SCOPE-2026-12-21.md,
  shelved aaf58526, read-back verified. Awaiting Ben's
  build tap.

- **6.16 FILL THE CHUNK build DISPATCHED (Ben's tap,
  2026-12-21 09:29).** Delegated; base 6152 → 6160,
  package ca.mrnight.syncfm57, vc50. Exactly as papered
  — the paper travels whole to the builder. Report +
  APK return to Remmy for verification before Ben.

- **6.16.0 FILL THE CHUNK built and delivered
  (2026-12-21).** Exactly as papered: speech slots fill
  to their span minutes at 140 wpm or stand short on a
  dry pile; presenter/music/video byte-for-byte
  untouched (bench-proven); the indicator counts minutes
  ready of minutes needed. 1,227 benches pass (44 new
  FillBench pins). APK 71,311,281 B, md5
  ac08ac750e66cd8cdb05dd7209531902, package
  ca.mrnight.syncfm57, vc50. Report shelved b60b312b;
  script shelved f429cb34. Remmy verified size/md5 and
  the fill machinery first-hand. Phone acceptance
  pending: a speech-heavy hour airing back-to-back for
  its full span, minutes filling on the indicator, a
  dry slot standing visibly short.

- **6.16.0 first phone sighting (Ben's screenshot,
  2026-12-21 10:07, ❤️❤️❤️).** Programme mode, front
  wait standing, and the indicator in its new form:
  "Waiting on a writing lane — 0 of 60 minutes
  ready..." — the minutes account is live on his phone
  and this chunk's target is a full 60. Acceptance
  continues: the fill completing and the hour airing
  back-to-back is the remaining proof.

- **Ben on the fill's appetite (2026-12-21 10:41):**
  "We need more sources though" — the fill drains
  piles several times faster, so the 44 verified feeds
  are now load-bearing, not garnish. And the daytime
  rerun of the overnight chunks makes story choices
  feel strange in daylight ("doing the late night thing
  during the day"); his alternative lever: "more strict
  on the theme." Named back to him: strictness is the
  editorial build's Scout gate and it governs fit, not
  the clock — the day/night mismatch itself is the
  missing day edition, its own sitting. Two taps
  offered: add the 44 feeds; scope the theme-strictness
  paper.

- **Content-methods sweep ordered (Ben, 2026-12-21
  10:43):** "Find as many methods of receiving content
  to broadcast as we can" — the station is not to depend
  on RSS alone. Delegated research: every method kind
  (query APIs, platform APIs, mirrors/archives, open
  data and instruments, public-domain libraries,
  audio/video natives, listener intake, server-side
  gathering), each with named examples, key/keyless,
  weight for a phone that fetches directly, and rights
  flags. Report: CONTENT-METHODS-2026-12-21.md.

- **CONTENT-METHODS sweep delivered (2026-12-21).**
  13 kinds of methods, endpoints fetched live unless
  labelled. First rank: GDELT (keyless world news by
  keyword — the biggest widening), the local trio
  (DriveBC, BC Wildfire, Avalanche Canada — all keyless),
  Wikipedia's daily feeds, LibriVox + Internet Archive
  audio, SWPC/USGS/EONET instruments, Mastodon/Lemmy/
  Lobsters, Open-Meteo. CBC's undocumented aggregate
  JSON answers keyless but is fragile — never a
  foundation. Server-side gathering named as the
  architecture change with the highest ceiling; Ben's
  call. Dead ends checked: Wikinews frozen, Guardian
  test key dead, PullPush blocked (Arctic Shift remains
  the only Reddit pipe). Phone retests owed:
  Environment Canada machine routes + Sicamous site
  code, Google News RSS, Gutendex, CelesTrak.
  Report: CONTENT-METHODS-2026-12-21.md.

- **Fragile sources stand as fallbacks (Ben's ruling,
  2026-12-21 11:07).** Of CBC's undocumented aggregate
  JSON: "At least as a fallback it's not a foundation
  it's just an option." A fragile source may serve in
  the fallback tier — reached for when the proper
  sources run dry — it just never becomes the only road
  in. Applies to fragile sources generally, CBC named.

- **6.17 THE NEW SOURCES build DISPATCHED (Ben:
  "The sources build is approved," 2026-12-21 11:08).**
  Scope as proposed and approved: the 44 verified feeds
  into Scout's catalogue (82 → 126), dark niches getting
  their own strands, local feeds to the regional strand.
  NOT in it: the new method kinds (own papers), the CBC
  fallback mechanism, theme strictness, programme slot
  rewiring. Delegated; base 6160 → 6170, package
  ca.mrnight.syncfm58, vc51. Remmy stated the scope
  boundary to Ben in the dispatch message — his word
  widens it if he meant more.

- **Sources approval WIDENED by Ben (2026-12-21 11:10):**
  "Yes those is what I'm approving. The ones you just
  told me about" — the method kinds from the sweep are
  approved, not only the 44 feeds. Programme paper
  written and shelved the same hour:
  SYNC-FM-SOURCES-BEYOND-RSS-PROGRAMME-2026-12-21.md —
  governing sentence: every method lands as the same
  item at Producer's door. Build A SCOUT ASKS (GDELT,
  Wikipedia daily, USGS/SWPC/EONET instruments, local
  trio, Open-Meteo, CBC in the fallback tier), Build B
  THE COMMUNITY WIRE (Mastodon, Lemmy, Lobsters, HN),
  Build C FINISHED VOICES (LibriVox, IA audio with a
  per-item rights gate). Second rank benched;
  credential-gated kinds, server-side gathering, and
  listener intake stand outside on Ben's specific word.
  Each build gets its detailed paper and tap in turn.

- **6.17.0 THE NEW SOURCES built and delivered
  (2026-12-21).** 44 feeds in, catalogue 82 → 126;
  new §11 Paranormal & UFO and §12 True crime & dark
  history (8 each); local nine into §8 Canadian &
  local. 1,280 benches pass. APK 71,311,281 B, md5
  af4af928d737305d2404c9c43af85807, package
  ca.mrnight.syncfm58, vc51. Report shelved bb97235d;
  script shelved c5e770d4.
- **§7 SPORTS found standing in the catalogue (build
  finding, surfaced to Ben in the 6.17 delivery).**
  Seven sports feeds (Yahoo Sports, CBC Sports, CBS
  Sports, Sky Sports…) added in a 2026-12-18 extension,
  still present — this is the door the cricket story
  came through (DISCOVER sweeps untouched catalogue).
  It contradicts Ben's standing no-sports ruling; the
  6.17 scope (add only) forbade removing it there.
  Removal offered to Ben as a tap.

- **6.17.1 sports-removal correction DISPATCHED
  (Ben's tap, 2026-12-21 11:26).** Delegated; base
  6170 → 6171, package ca.mrnight.syncfm59, vc52.
  §7 Sports (7 feeds) out whole, catalogue 126 → 119,
  survey to match, strong no-sports pin. Nothing else.

- **6.17.1 SPORTS REMOVED built and delivered
  (2026-12-21).** §7 out whole (7 feeds), catalogue
  126 → 119, survey in agreement, strong-form sports
  pins (the seven URLs absent; no sports section
  stands). Whole tree swept: no sports-named feed
  outside §7. 1,281 benches pass. APK 71,311,281 B,
  md5 d09286af0a9ffe2d0117729d9c1fe4e9, package
  ca.mrnight.syncfm59, vc52. Report shelved 0a99d2a7;
  script shelved 56e1abca. Remmy verified size/md5 and
  the empty sports grep first-hand. Phone acceptance:
  DISCOVER with no sports left to land on.

- **Phone sighting (Ben's screenshot, 2026-12-21
  11:49, ":)").** Programme mode, front wait standing,
  indicator reading "Waiting on a writing lane — 1 of
  60 minutes ready..." — the minutes count climbing on
  his phone, production filling in the open. The full
  hour airing back-to-back remains the open proof.

- **Fill climbing fast on Ben's phone (2026-12-21
  11:50):** "it's already at nine out of 60. This is
  perfect." The minutes account went 0 → 1 → 9 within
  minutes — production filling at pace, the indicator
  honest. Remaining acceptance proof: the hour airing
  back-to-back for its full span.

- **Front-wait gate — Ben's question answered by his
  phone (2026-12-21 11:51).** Ben asked whether speech
  waits for all 60 minutes; he proposed ~10 ready
  minutes as the gate IF it did. Before any change:
  speech started at 17 of 60 ready — the gate as built
  is production-complete, not full-60, and production
  completed short (17 minutes stood when its pass
  ended). Ben: "we're good." No gate change built.
  The 17-of-60 also evidences the supply gap: most
  slots stood short on this chunk — the piles are not
  yet deep enough to fill an hour, which is what the
  sources programme (6.17 feeds in; methods builds
  A/B/C to come) is for.

- **Day edition programme DRAFT written (Ben's
  request, 2026-12-21 11:53).** SYNC-FM-DAY-EDITION-
  PROGRAMME-DRAFT-2026-12-21.md, shelved same hour.
  "The Daylight Hours," noon–midnight, personalized
  from the record: High Noon (local first), Wide
  World, The Lab, The Machine Room (AI), The Far Side
  (space), Home Waters, The Reel, The Neon Hour
  (music, for Mr. Night), then the descent —
  Forgotten Histories, The Case Files (true crime),
  The Unexplained (paranormal/UFO), Last Transmission
  handing to Midnight Transmission at 00:00. No sports
  anywhere. A draft for Ben to shape; encoding it is
  a build on his tap.

- **Daylight Hours encoding paper written (Ben's tap,
  2026-12-21 13:39).** SYNC-FM-DAYLIGHT-HOURS-ENCODING-
  SCOPE-2026-12-21.md, shelved same hour. Four legs:
  the 24-hour clock; edition name as data, not the
  hardcoded "Night Shift"; strand truth (seed "true
  crime" and "history" name-only topics; bench audit
  that every themed slot names a standing strand;
  honest note that name-only strands sieve the
  catalogue — no section binding, that's Source
  Shelf); music slots airing for their span. Trade
  named in the paper: this build steps in front of
  Build A SCOUT ASKS, which waits unharmed.

- **Queue order restored (Ben, 2026-12-21 13:47):**
  "Maybe we should build it in order so we don't run
  into issues." The Daylight Hours encoding no longer
  steps in front of Build A — the methods programme's
  order stands: Build A SCOUT ASKS first, the day
  edition encoding after. The encoding paper is
  amended in place (trade section) and re-shelved;
  nothing else in it changed.

- **Build A detailed paper written (Ben's tap,
  2026-12-21).** SYNC-FM-BUILD-A-SCOUT-ASKS-SCOPE-
  2026-12-21.md, shelved same hour. The Ask defined
  (endpoint, query, cadence, strand); a small JSON
  reader named as part of the build. Ten Asks:
  GDELT (one question per gather, rotating, pacing
  is law), Wikipedia daily three, USGS, SWPC, EONET,
  DriveBC (client-side corridor filter), BC Wildfire,
  Avalanche Canada (long= not lng=), Open-Meteo
  (Sicamous coords, phone's own quota), CBC fallback-
  only with a diagnostics mark. Benches: shaping pin
  per Ask, pacing pin, fallback-order pin, landing
  pins. Build itself awaits Ben's tap.

- **Build A — SCOUT ASKS approved and DISPATCHED
  (Ben, 2026-12-21 13:53: "I love it. Approved.
  Tapped.").** Delegated; base 6171 → 6180, version
  6.18.0, package ca.mrnight.syncfm60, vc53. Ten Asks
  as papered; CBC fallback-only; GDELT pacing law.

- **Design discussion (Ben, 2026-12-21 13:56):**
  Scout should not be only the finder; Scout also
  needs to judge what is worth telling and what keeps
  with the theme. This ties directly to Build A's
  questions: the query is the first editorial act, and
  selection/ranking is the second. No change made to
  the in-flight Build A scope; this belongs to a
  later scoped editorial/judgment step unless Ben
  rules otherwise.

- **Written-but-unaired work is burned on stop
  (Ben, 2026-12-21 13:59 — named defect, needs a
  scoped fix).** Ben's case: 20 of 60 minutes written,
  he presses stop; on play, all of it is gone. Worse
  than waste, in his words: those stories were marked
  told when written, so Scout will never find them
  again — told without ever being heard. Ben's ruling
  on the shape: "that stuff should stay in the queue."
  Fix direction for the paper: produced-but-unaired
  items survive stop; on play they resume (same hour)
  or fold into the current hour as pre-written fill
  (hour turned). The told register is not the thing
  to change — marking at acceptance stands; the loss
  is the discarded queue. Placement in the queue is
  Ben's call (Build A in flight; encoding paper
  after it).

- **Queue-retention paper written (Ben's tap,
  2026-12-21).** SYNC-FM-QUEUE-RETENTION-SCOPE-
  2026-12-21.md, shelved same hour. Mechanism traced
  first-hand in the 6171 tree: chunks live only in
  the service's in-memory progStore; the face's stop
  runs endStream() → stopSelf(), and the map dies —
  a 6.5 design ("off means off, cold start") from
  before an hour of writing could stand in memory.
  Paper's line: the register's shadow is the
  retention boundary — written (marked) work must be
  kept; raw piles (unmarked) may die. At stop,
  standing chunks are written to the shelf (register's
  home rules); at play, same-hour chunks resume and
  past-hour items fold in as pre-written fill.
  Register untouched. Queue position: behind Build
  A, ahead of the Daylight Hours encoding.

- **6.18.0 SCOUT ASKS built and delivered
  (2026-12-21).** All ten Asks stand as papered in a
  new Asks.java (GDELT pacing in code, 6 s floor, one
  question per gather; Wikipedia daily; USGS/SWPC/
  EONET with dual landings; DriveBC corridor filter;
  BC Wildfire 300 km; Avalanche long=; Open-Meteo
  hourly; CBC fallback-only, consulted only when the
  general pile stands dry, items marked "CBC
  (fallback)"). New small Json.java reader. 1,353
  benches pass. APK 71,323,569 B, md5
  4998e41f64ce62b0bcf7cce0b1f03214, package
  ca.mrnight.syncfm60, vc53. Report shelved 6b10228c;
  script shelved 268212dc.
- **Paper error owned:** the Build A paper said the
  app "has never parsed JSON" — wrong; Mirror (6.13)
  already reads via org.json. The builder followed
  the paper's operative ruling anyway (small reader
  for the Asks) and named the disagreement. Builder
  readings: Wikipedia lands in general (no history
  strand stands until the Daylight encoding seeds
  it); fire-wire local = 300 km; SWPC narrates at
  Kp >= 4. GDELT answered 429 throughout the build's
  live checks (shared-IP throttle) — its fixture is
  crafted and named; live GDELT answering is a
  phone-side proof, still owed.

- **Screen recording from Ben (2026-12-21 14:19,
  2:21).** Station LIVE in programme mode: face
  lip-syncing to speech; NOW SPEAKING "2023 Prague
  shootings" for ~97 s, then "Vega C" (space).
  Ben pauses on camera at ~1:52 — status flips to
  PAUSED, face becomes the play triangle; pause
  proven working. Note: Dec 21 is the anniversary of
  the 2023 Prague shooting — the item is consistent
  with Wikipedia On This Day answering on his phone
  (a Build A Ask) if the playing build was 6.18.0;
  the recording alone doesn't show the version, so
  the Ask's phone proof stands as "consistent,
  unconfirmed" until Ben says which build was up.

- **Face mouth-sync defect — diagnosed first-hand
  (Ben's report, 2026-12-21 14:20; code read in the
  6180 tree same hour).** Ben: the mouth moves with
  any audio, hold music included, and tracks speech
  less consistently than an old version. Two breaks,
  both code-proven: (1) MainActivity pushes the
  face's speakingState from StationState.playing —
  true while anything plays, bed and music included
  — so the face is told "speaking" all the while.
  (2) face.html's mouth never reads the real voice
  level at all: its target is Math.random() on a
  ~180 ms cadence — the template mock-up's simulated
  talking, carried through the 6.11 conversion.
  Meanwhile PlaybackService still publishes the real
  level (2.4/2.5 mouth-sync work: RMS at the playback
  head, voice-only, explicitly 0 during music) to
  StationState.voiceLevel, which nothing on the face
  side reads. The old face read the truth; the
  conversion kept the drawing and swapped the
  mechanism. Fix shape for the paper: mouth driven
  by the real level only (it rests during music by
  design), the random generator removed whole.
  Awaiting Ben's word for the paper.

- **Mouth-sync paper written (Ben's tap, 2026-12-21).**
  SYNC-FM-MOUTH-SYNC-SCOPE-2026-12-21.md, shelved
  same hour. Governing sentence: the mouth moves
  when the voice sounds, by as much as the voice
  sounds, at no other time. Build: the host pushes
  StationState.voiceLevel to the face at tick
  cadence; the mouth takes the real level through
  the face's own smoothing/geometry; the random
  generator removed whole; the playing flag retired
  from mouth duty. Drawing byte-for-byte untouched.
  Queue: behind the retention build, before the
  Daylight encoding, unless Ben moves it.

- **Mouth-sync folds into the retention build
  (Ben, 2026-12-21 14:28).** One tree, one delivery,
  one install; the two acceptances stay separate.
  Mouth-sync paper amended in place (queue section)
  and re-shelved. The combined build — queue
  retention + mouth-sync, both as papered — awaits
  Ben's build tap.

- **Combined build DISPATCHED (Ben's tap, 2026-12-21
  14:29).** Queue retention + mouth-sync in one
  build, both papers whole. Delegated; base 6180 →
  6190, version 6.19.0, package ca.mrnight.syncfm61,
  vc54, label "THE QUEUE KEEPS".

- **Broadcasting-team document received (Ben,
  2026-12-21).** Seven named presenters with
  personalities and beats (Harper day host, Trevor
  night host, Miles tech, Juniper science, Delia
  culture, Russell news, Zoey music), interaction
  as the point (handovers, follow-ups, occasional
  disagreement), and one architectural decision:
  personality profiles kept separate from subject
  assignments, the schedule deciding appearances.
  Pasted material — received as a document for Ben
  and Remmy to shape (like the Source Shelf
  proposal), NOT a ruling. Nothing built or papered
  from it yet.

- **Presenters — Ben's repertory framing (2026-12-21
  14:36).** On the broadcasting-team document: the
  Writer and the Speaker both know there is not a
  bunch of characters — it is the two of them playing
  all the parts — and as long as that stands in the
  prompt, Ben expects few issues with consistency
  and continuity. The interaction layer is therefore
  dialogue written by one hand, not separate agents
  per character. A design note for when the
  presenters are shaped; the document itself remains
  received, not ruled.

- **"Brief," not "prompt" (Ben, 2026-12-21 14:37).**
  Ben's word for the instructions the Writer and
  Speaker work from is brief — "I prefer the word
  brief." Presenter-layer shape as he states it:
  the basic script is written (who is involved in
  what segments) and the pipeline runs on pretty
  detailed briefs — each segment's brief carrying
  its cast, their profiles, the repertory truth,
  and the segment's job. Use "brief" in sync fm
  papers from here.

- **Presenter chain — under discussion (Ben,
  2026-12-21 14:38).** Ben: figure out the proper
  chain before implementing anything. Remmy's
  proposal, put to Ben for his ruling: the rundown
  names each hour's host and standing cast; Scout's
  judged slate tags stories with their beat/teller
  where the fit is plain; PRODUCER outlines the
  hour and casts every segment, writing the segment
  briefs (the "basic script"); the Writer writes
  from the briefs and never casts — it may flag a
  casting problem back to Producer, who decides.
  One desk owns the outline or continuity frays.
  NOT ruled yet — discussion.

- **Presenter chain — settled in discussion (Ben,
  2026-12-21 14:41).** Ben's reduction, agreed: it is
  a matter of the script carrying, for each section,
  what character/voice is going to be rendered —
  "then we're laughing." The data contract: every
  section of Producer's outline names its cast
  (character → voice); the Writer writes to the
  character, the Speaker renders the voice, and
  nothing downstream guesses. Still discussion, not
  a build order — the presenters get their paper
  when Ben calls it, behind the Daylight encoding.
- **Presenters — personality per character (Ben,
  2026-12-21 14:41).** Affirmed in Ben's own words:
  each character needs its own personality. In the
  contract: the script's cast tag points at a pair —
  the voice (how they sound) and the profile (how
  they talk and think) — so casting a section pulls
  both at once.
- **Presenters — the profile is prose (Ben,
  2026-12-21 14:41).** "It could be as simple as a
  description of their talking style." No schema, no
  fields: a short prose description per character,
  which the segment brief carries. The document's
  seven entries already stand at exactly that
  weight.
- **Tonality-by-text — Ben's verdict (2026-12-21
  14:46).** Remmy rendered one voice (Placid Dock,
  Muse TTS) saying the same lake line five ways,
  varying only punctuation and speed, and predicted
  rhythm would move but tone barely would. Ben's
  ears convicted the prediction: sad sounded sad,
  happy happy, excited excited; mad did not land
  and he does not care. His point, recorded as his:
  text-shaped tonality is real, and Phonon should
  be capable of similar things. Proven so far only
  on the Muse TTS engine; the Phonon half is his
  inference, untested on the phone. Bears directly
  on the presenter work and the editorial bundle's
  Writer formatting skill: delivery can be carried
  in the writing itself.

- **6.19.0 THE QUEUE KEEPS built and delivered
  2026-12-21.** Queue retention + mouth-sync in one
  build, both papers whole. 1,408 benches PASS
  (6.18's 1,353 + QueueBench 55); APK 71,327,665 B,
  md5 9c575fc34d1b9045021b4e0c45ee12d5, package
  ca.mrnight.syncfm61, vc54. New QueueStore.java
  (programme-queue.txt, register's home discipline);
  mouth driven by the pushed real voice level,
  MOUTH_GAIN 3.2 kept from the standing constant —
  Ben's eyes settle it. Builder readings named in
  the report: presenter links and bumpers never
  fold; persist also fires at the run's standing
  points (that's what makes the process-death
  bench true). Phone acceptance owed: stop
  mid-chunk → play (items resume, account opens at
  the retained count), an hour-turned fold airing
  once, the mouth on music vs speech. Report
  shelved 8e5f4ea3; script 733188ee.
- **Phonon and punctuation — Ben's own digging
  (2026-12-21 14:49).** Ben looked it up himself:
  Phonon doesn't do exactly what the Muse TTS did,
  but from what they say, you can guide it a lot
  with punctuation. His read, in progress — not yet
  a verified finding. Note the convergence: guiding
  by punctuation is precisely the Writer's
  formatting skill already named in the editorial
  bundle.

- **Gradium voice-design article — verified
  first-hand (2026-12-21 14:52).** Alex brought Ben
  a write-up of Gradium's "How to describe a voice"
  (Nov 18, 2026); Remmy read the original. Real,
  and Alex's summary is faithful where it counts:
  five-part voice descriptions (Who / Role / Accent
  / Mood / Sound); identity fixed, delivery variable
  ("Those details fall into two groups…"); a section
  literally titled "Let the script do the acting" —
  same voice, same prompt, comma vs full stop
  changing the performance; pushed descriptions
  beating mild ones (the cartoon mascot). Two
  labels kept straight: the Performance Layer and
  its mood taxonomy are ALEX'S proposal, not
  Gradium's — received, not ruled; and the article's
  punctuation demos are Gradium's cloud TTS
  research, NOT a Phonon benchmark — Phonon
  applicability stands untested, exactly as Alex's
  own §5 said. Alex's proposed first experiment
  (Harper/Trevor, same sentences, formatting only)
  must run on the real Phonon path to mean anything.
  Third independent arrival at the same mechanism
  in one afternoon: Ben's ear + the pitch numbers,
  Ben's own digging, the vendor's research.

- **No Performance Layer — Ben's ruling (2026-12-21
  14:54).** Alex pressed for the extra machinery
  piece; Ben told him no. Ben's words: "we're
  allowing the writer and the producer to work
  together to create the proper script with
  everything needed for the speaker to play the
  parts." Delivery-shaping lives inside the script
  work — Producer's briefs and casting, the Writer's
  writing and formatting — not in a fifth desk
  between Writer and Speaker. The chain stands as
  settled in this afternoon's discussion.
- Receipts shown (Ben, 2026-12-21 14:54): his
  message to Alex reads "No, I'm not adding extra
  machinery. I'm going to teach the writer how to
  do that and work with the producer. We already
  have all the parts we need. Adding more is not
  the way to go, my friend." Alex conceded in the
  same chat: "You're right. I overengineered it."
  Ben's phrasing to Alex adds the mechanism: the
  delivery skill is TAUGHT to the Writer (the
  formatting skill), working with the Producer.

- **Sweep DISPATCHED (Ben's tap, 2026-12-21 15:00).**
  Delegated, in his order: (1) Phonon punctuation
  experiment, (2) Daylight Hours encoding build
  (6.20.0), (3) presenters scope paper. Each step
  lands and is verified separately.

- **Screen recording, 2026-12-21 14:59 (Ben).**
  ~66 s of the station in programme mode: front wait
  climbing 11 → 34 → 38 of 60, then "Rendering a
  voice…", LIVE, a bumper, then "Famine threatens
  South Sudan…", then on to the Venezuela story.
  In every waiting frame the face's mouth is a shut
  smile; in the speaking frames it opens and closes
  with the speech. Labelled exactly: frames prove
  the mouth's behaviour; whether the bed was audible
  under the wait is Ben's ears, not the pictures.
  Channels sheet shows 13 channels, VOICE: PHONON ·
  HARPER. Version line not shown in the recording —
  timing says 6.19.0, Ben's word settles it. The
  stop→play queue test is NOT in this recording;
  that acceptance is still owed.

- **Screen recording, 2026-12-21 15:03 (Ben).**
  ~59 s: the Venezuela story playing; Ben pauses
  (PAUSED, play triangle), resumes — same story
  continues; then taps STOP THE STATION (OFF AIR
  transition, all halted); presses play — LOADING,
  "STANDING BY · Rendering a voice…" for ~40 s,
  face idle and mouth shut throughout; then LIVE
  with a NEW story, "Israel orders Palestinians
  near Jerusalem to demolish their own…".
  Proven on camera: pause/resume mid-story; stop
  is total; the mouth stays shut through a long
  no-voice stretch (mouth discipline, second
  sighting). NOT settled by the frames: whether
  the queue resumed — the Israel story is
  consistent both with "next item of the retained
  chunk" and with a fresh chunk, and no minutes
  account line appeared during the restart (which
  also fits a retained chunk that was already
  production-complete, needing only rendering).
  Settling questions put to Ben: which build this
  is, and whether the Israel story felt like the
  same hour continuing. Queue acceptance remains
  open until his word.

- **Queue retention — PHONE ACCEPTED (Ben,
  2026-12-21 15:06).** "The queue was perfect." The
  15:03 recording's restart was the retained chunk
  continuing, by his word. 6.19.0's queue half is
  closed: the defect Ben named at 13:59 (written
  work burned by a stop, told without being heard)
  is papered, built, and proven on his phone the
  same afternoon. The mouth half stands proven on
  camera in both of today's recordings (shut
  through every no-voice stretch, moving with the
  speech); the MOUTH_GAIN look is his to call if
  it ever bothers him — no complaint stands.

- **Free-API shortlist received (Ben, 2026-12-21
  15:11).** A pasted research document (links carry
  utm_source=chatgpt.com — Alex's research, received
  as a document, NOT a ruling). Free-first filter:
  no mandatory subscription, preferably no key,
  commercial use OK. Shortlist: GDELT (Russell),
  Hacker News (Miles), arXiv (Juniper), OpenAlex
  (Juniper; doc claims $1/day free allowance, CC0 —
  the doc's claim, unchecked here), Crossref
  (Juniper), Environment Canada GeoMet (Russell),
  NASA Open APIs (Juniper; keyed — DEMO_KEY low,
  free key 1,000 req/hr per the doc). Recommends
  starting with GDELT + HN + arXiv, organizing
  sources into topic shelves Scout searches
  selectively, and checking rate limits/licences
  per source before adopting.
  Convergence map (Remmy to Ben): GDELT is ALREADY
  BUILT (Build A, 6.18) with phone proof owed; HN
  already stands in Build B's programme scope;
  NASA EONET (keyless) already in Build A — the
  keyed api.nasa.gov door is a different thing and
  credential-gated kinds stand outside the
  programme on Ben's word. Genuinely new to the
  record: arXiv, Crossref, OpenAlex's allowance
  detail, GeoMet as the Environment Canada door
  (EC machine routes were already an owed phone
  retest). The shelf organization belongs with the
  Build B paper and the Source Shelf shaping — NOT
  stuffed into the presenters paper mid-sweep.

- **Icon fix ordered (Ben, 2026-12-21 15:17).**
  His screenshot: the launcher icon's smiley circle
  carries a thin uneven rim he hates — "Just zoom
  in a little bit so the border is gone." Zoom only,
  no redraw (his design). Folded into the sweep's
  Step 2 build (6.20.0) as a named extra-paper item;
  instruction sent to the running sweep. Foreground
  asset: res/drawable-nodpi/ic_launcher_fg.png
  (1024×1024). His eyes settle it at delivery.

- **Topic importer from file — raised (Ben,
  2026-12-21 15:19).** "A topic importer from file
  would be nice too." Raised as a wish alongside
  the icon fix; Remmy put the shape to him before
  folding anything in: topics.txt in the shelf
  folder, one topic per line, an import button in
  the topics list, imports land as picked,
  duplicates skipped, import never removes.
  Awaiting his word — not yet in any build.
- **Topic importer — APPROVED and folded into
  6.20 (Ben's tap, 2026-12-21 15:20).** Shape as
  put to him: topics.txt in the shelf home
  (register/queue discipline), comma-separated
  hashtag-style names, an Import topics entry in
  the topics list, parse trims spaces / strips a
  leading # / skips blanks and duplicates, imports
  land PICKED, import only adds (never removes,
  never un-vetoes). Instruction sent to the running
  sweep; to be named in the 6.20 report as an
  extra-paper Ben-ordered item, beside the icon fix.

- **SWEEP COMPLETE (2026-12-21 ~15:30), all three
  steps landed and verified first-hand by Remmy.**
  (1) Phonon punctuation experiment: 26 WAVs +
  MEASUREMENTS.md (shelved 86404317). Headline:
  Phonon answers punctuation mainly through rhythm
  and weight, not pitch lift — ellipses/breaks
  lengthened delivery +18–34% and cut loudness
  8–25%; downward register reachable (Preston
  reflective −1.94 st, hushed −2.22 st; Harper
  hushed −1.04 st); exclamation widened pitch range
  (Harper span +4.05 st) but barely lifted median
  (best +0.64 st); two honest nulls. (2) 6.20.0 THE
  DAYLIGHT HOURS built: 1,448 benches, APK
  71,401,393 B md5 49b1fcb2578a927e4c50b341a05a37ce,
  package syncfm62 vc55; four legs as papered; icon
  zoom ×1.35 folded in (rim off-crop, face whole);
  topic importer folded in his exact shape — WART
  named in the report: topics.txt is the topics
  store's own file, and its line parser reads a
  comma line as one long topic name on a cold load,
  so a comma-written file can leave one junk-named
  topic standing until removed in the same card;
  one-name-per-line avoids it. Phone acceptance
  Ben's (report lists it; includes this package's
  own GRANT FILE ACCESS). Report shelved 4a1fa0ff,
  script 3398125e. (3) Presenters paper written and
  shelved (3b083a6e), then COMPLETED by Remmy: the
  seven profiles dropped in verbatim from Ben's
  document (the sweep draft had named the gap —
  it didn't hold the text; Remmy did), re-shelved
  4c4ed049, size-verified 13,878 B. Paper awaits
  Ben's later tap; nothing presenter-shaped built.

- **Screen recording, 2026-12-21 15:37 (Ben) —
  first 6.20.0 sighting.** The recording catches
  the install itself in his recents ("sync fm
  6.20.0 · App installed", the APK toast, the
  presenters paper in chat). Station: LOADING /
  "Rendering a voice…" with the mouth shut, then
  LIVE at a daylight hour with "Four people killed
  in drone attack on Iraq highway"; mouth animating
  with the speech (third sighting of the mouth
  discipline, first on 6.20); CHANNELS now (14),
  up from 13 — consistent with a seeded strand
  standing, which one unproven from frames. The
  station kept playing while he swiped through
  recents (foreground service behaving). NOT
  proven by the frames: which edition's rundown
  produced the item (the drawer would name it), the
  Neon Hour span, the launcher icon, the import
  tap. 6.20 phone acceptance stands open on those.

- **Screenshot, 2026-12-21 15:45 (Ben) — 6.20
  diagnostics/history card.** Register alive on
  this install: "540 stories told", last-40 list
  rendering full-width, no crush (the 6.15.2
  header correction holding on 6.20). Visible
  entries 509–519 all marked in one production
  burst, 21 Dec 14:59–15:02; #511 is the drone
  story Ben heard live at 15:37 — written ~15:00,
  aired within its hour, the queue's shape working
  as designed. Pattern named to Ben as observation,
  not defect: 7 of the 11 visible entries are USGS
  earthquakes (Japan ×2, Turkey, Argentina, PNG,
  Tonga, Ecuador), 2 are raw-titled EONET
  prescribed-fire items from Texas ("Prescribed
  Fire BRR Brood Pond RX"), and #510's headline
  ("Swans players foreshadow defamation…") reads
  sports-adjacent and garbled. Instruments density
  in a single chunk's pile is the thing to watch;
  any gate or cap is Ben's call, none built.

- **Ben's ruling, 2026-12-21 15:47: Scout rework
  is the very next move.** "We need to totally
  reconfoculate how Scout's going and finding his
  stories." Trade flag named in Remmy's reply: it
  steps in front of the presenters paper (awaiting
  his tap) and pulls Scout-as-judge forward out of
  the editorial build, where it was parked. Trigger
  evidence: the 15:45 register screenshot — one
  production burst, 7 of 11 visible entries USGS
  earthquakes, 2 raw-titled EONET prescribed fires.
  Scope discussion opened, no paper yet: symptom as
  stated to Ben is accumulation without choice —
  the gather window's luck becomes the pile, the
  fill takes it in order, and the only judgment in
  the chain is the name-only topic sieve. Question
  put to Ben: is judging the centre of the rework
  (worth telling + keeps with the hour's theme,
  instruments given thresholds and density
  manners, piles gathered to the depth the fill
  needs, source shelves per theme), or does he
  want the search itself rebuilt first?

- **Ben's verdict, 2026-12-21 15:47: "Somehow
  we're back at a news ticker."** Four symptoms in
  his words: the same story fed twice; earthquake
  obsession; no characters — story after story,
  for a programme supposed to be scheduled and
  hosted; and "there's no Reddit anymore for some
  reason." Checked first-hand by Remmy same turn:
  (1) DUPLICATE MECHANISM CODE-PROVEN —
  Producer.isTold matches the register on exact
  title key, then exact source link, "and nothing
  else is read into it" (its own comment). The same
  event under two headlines from two sources is
  two stories to the register; no event-level
  guard exists. (2) REDDIT — machinery NOT removed:
  Mirror.java (Arctic Shift) and Reddit slots stand
  in the 6.20 schedule. But the mirror answered
  {"data": null, "error": "Technical difficulties"}
  to a live fetch at 15:48 — the door is sick at
  the source; duration unchecked. Dry Reddit piles
  = no Reddit on air, silently. (3) CHARACTERS —
  labelled honestly to Ben: the cast was never
  built (paper written today, untapped); links and
  bumpers ARE built, and by his ear they are not
  landing as hosting — the standing presenter-link
  hazard (links written from the brief, never from
  what stands). (4) Instruments never run dry, so
  in any pile they feed they crowd, and nothing in
  Scout counts them. All four fold into the Scout
  rework scope; proposed to Ben: a short first-hand
  investigation, then the paper written on causes
  (diagnose before fixing). Sequence point made:
  a cast reading ticker piles still sounds like a
  ticker — Scout first, presenters on top of it.

- **Ben's proposal, 2026-12-21 15:50 — the Reddit
  bank.** Reddit doesn't need to be current:
  interesting posts can be ten years old. A
  subagent scours Reddit weekly for ~100 cool
  things; at ~10 used a day that's ~10 days of
  content per harvest. The harvest appends the
  ENTIRE post body to a file that must be available
  to Scout — Ben corrected himself mid-thought: to
  the Writer. He invited a better way if Remmy has
  one. Slot check: the 6.20 schedule carries ~9
  Reddit slots across the two editions (story
  slots + roundups) — his ~10/day math stands.
  Remmy's refinements, put to Ben as discussion:
  (1) thread-style posts (AskReddit beats — the
  answers ARE the content) harvest their top
  comments too; story-posts harvest the full body.
  (2) Harvest by top-of-all-time/year per subreddit
  against the slots' beats, checked against the
  told register so the bank never refills with
  told stories. (3) Delivery leg: bank file on the
  shelf, Scout pulls a fresh copy when his is
  stale — no hands, least of all Ben's. Mirror
  retires from the gather path (removing, not
  adding); bank entries carry true titles/links,
  so the register's exact matching works exactly
  here. Status: proposal in discussion, part of
  the Scout rework shaping; no harvest dispatched,
  nothing built.

- **First Reddit harvest DISPATCHED, 2026-12-21
  15:54, on Ben's tap + words.** Delegated regime —
  a harvester agent works across turns, conversation
  free. Brief carries the schedule's real beats:
  12 subreddits weighted by slot demand (heavy:
  LetsNotMeet, HighStrangeness, ThetruthIsHere,
  UnresolvedMysteries, NoSleep ≈12 each; mid:
  confessions, InternetMysteries, Paranormal,
  Glitch_in_the_Matrix, AskScienceDiscussion ≈7;
  spotlight: singularity, LocalLLaMA ≈3) — ~100
  entries, top-of-all-time/year, age no
  disqualifier. Each entry: exact title, subreddit,
  permalink, date, score, kind label (NoSleep
  fiction, singularity/LocalLLaMA speculation, rest
  testimony), the FULL body verbatim, and for
  thread/question posts the top 5 comments verbatim
  with scores. Fabrication forbidden in terms —
  every word fetched, or the subreddit is reported
  unharvested. Doors in order: Arctic Shift (was
  erroring 15:48), PullPush, Reddit public JSON;
  the harvester reports which door worked. Output:
  ~/workspace/night-service/reddit-bank/REDDIT-BANK.md
  appended as it goes + HARVEST-LOG.md. Register
  note: no told-register copy is reachable from the
  VM (find ran clean) — dedupe is within the bank;
  the phone-side Producer remains the told guard,
  and bank entries carry the true title+link its
  exact matching needs. Bank to be shelved when it
  lands. The Scout rework paper is still to write —
  the bank fills meanwhile, as Ben ordered.

- **Scout rework scope paper WRITTEN and SHELVED,
  2026-12-21 ~16:25, awaiting Ben's tap.**
  SYNC-FM-SCOUT-REWORK-SCOPE-2026-12-21.md, shelf
  commit 0c999bc2, size-verified 12,178 B both
  sides. Governing sentence: "Scout chooses; he
  does not accumulate." Four findings (exact-match
  register; the mirror's silent death — sharpened
  by a further code read: produceStorySlot returns
  NOTHING when no subreddit yields a pick, no
  fallback, no diagnostics line anywhere; the
  instrument flood, phone-proven; nobody judges).
  Seven legs: (1) Scout judges — evaluation pass on
  the standing cascade, batched per chunk, drops
  counted in diagnostics; (2) the register learns
  events (second door behind exact title/link);
  (3) instrument manners — cap of 2 per chunk
  (REMMY'S NUMBER, flagged to Ben as his to strike),
  administrative items never stand as stories, raw
  labels never reach the Writer; (4) the Reddit
  bank — Mirror retires from production, slots draw
  from the bank under the standing pick discipline,
  shelf delivery on the weekly rhythm, dry bank =
  short slot + diagnostics, never a live fetch;
  (5) doors fail loudly, themed slots never
  substitute off-theme news; (6) piles gathered to
  the fill under standing pacing laws; (7) shelves —
  slots draw only from their own theme's shelf, the
  free-API shortlist adopted per-source by its own
  check, never silently. Out of scope named:
  presenters (builds after, on his tap), editorial
  build, the three standing hazards. Benches and
  phone acceptance in Ben's terms close the paper.

- **Ben's question, 2026-12-21 16:26 — should
  EVERYTHING be a pool?** "Should we have a news
  pool, a daily news pool too, instead of relying
  on live fetching? Should everything be in a pool
  kind of like this? What do you think?" Plus his
  supporting point: "The program already knows where
  to find it because we already have a backlog."
  Discussion, not a ruling. Remmy's answer, given
  in chat: yes for almost everything, one named
  exception. Core argument: judging needs stock —
  you cannot choose well from a trickle; a pool is
  what makes Leg 1's judge real (pick the best 10
  of 60 instead of taking what arrives). Production
  never fetches; only the gather fetches, and only
  into pools — failures move to one visible place
  at gather time instead of fifty silent slot
  failures. Pools tiered by perishability:
  evergreen (Reddit bank, weekly), daily news pool
  (gathered on a rhythm — Remmy suggested 2–3
  top-ups a day against Ben's "daily"), live-only
  bulletins (DriveBC, wildfire, weather, major
  quakes — conditions whose value is "right now";
  even these land in the pool when fetched, so
  production only ever reads stock). Pool hygiene:
  every entry carries an expiry; old = expired,
  beside told = expired. Honest costs named:
  late-breaking stories missed between gathers,
  pool rot without expiry, the gather as a single
  point of failure — but a visible one, with
  yesterday's tail and the banks carrying a thinner
  day. Paper consequence offered to Ben: if he
  adopts it, Remmy amends the untapped rework paper
  to the pool architecture before his tap — Leg 6
  becomes pool-stocking, Leg 1's judge works at
  intake and draw, Leg 5's loud doors move to
  gather time. Awaiting his word.

- **POOL ARCHITECTURE ADOPTED — Ben's ruling,
  2026-12-21 16:28: "Adopted."** Followed at once
  by his erasure ruling: "We have to make sure
  that we erase any machinery that relied on live
  if we replacing it with a backlog" — and his
  warning, named as the paper's own caution:
  "This is where a band-aid can ruin the station."
  The rework paper is being amended by Remmy into
  a clean rewrite (no patch on the old text): pools
  as the architecture, production never fetches,
  and an erasure leg with teeth — every live
  dependency in the production path inventoried by
  name, erased, and the erasure PROVEN in the build
  report and by bench. Amended paper re-shelves
  over the first version; the tap, when it comes,
  covers the amended whole.

- **Ben tapped the amended rework, 2026-12-21
  16:31: "Proceed."** Build DISPATCHED delegated
  (conversation free) as sync fm 6.21.0: base tree
  syncfm-6200 copied to syncfm-6210, package
  syncfm63 / vc56. The builder holds the full
  amended paper (shelf 8beffb95) as governing text,
  read whole — not a summary. Standing orders
  carried into the brief: erasure inventory by
  name riding in the build report; standing
  benches pass except those exercising erased live
  paths, replaced by the paper's benches and named
  as replacements; the bank reader builds against
  the paper's format (the harvest runs in
  parallel; the build does not wait on it); keys
  presence/size only. Landing to be verified
  first-hand by Remmy (APK size/md5, benches,
  report, erasure audit) before delivery to Ben.
  The harvester and the builder now run side by
  side; presenters remain next in line, untapped.

- **Casting SETTLED — Ben's ruling, 2026-12-21
  16:33: "The name of the cast members coincide
  with their voice."** Each cast member is voiced
  by the Phonon voice of the same name. Verified
  first-hand against the shipped roster
  (PhononVoices, 6.20 tree): all seven — Harper,
  Trevor, Miles, Juniper, Delia, Russell, Zoey —
  stand as voices in the build. Ben, same minute:
  "Voice picking is already done" — the picking
  session Remmy had just offered to prep is moot
  and withdrawn. The Preston/Trevor question
  dissolves: night host is Trevor, voiced by
  Trevor; Preston stands in the roster uncast.
  Harper remains floor voice and day host both.
  Presenters paper amended in place by Remmy and
  re-shelved (size-verified); its one remaining
  open question is where the profiles live (paper
  leans tree; Ben's call at the tap). The cast
  still builds after the rework, on his tap.

- **6.21.0 THE SCOUT REWORK — BUILT, verified
  first-hand by Remmy, delivered to Ben
  2026-12-21 ~17:00.** APK 71,413,681 B, md5
  5ed3d2fe332dda8f95b718ba7b8a6b6f (matches the
  builder's report exactly), package syncfm63
  vc56, 1,485 benches PASS / 0 FAIL (1,448 carried;
  named reworks net +2; PoolBench +35). Erasure
  inventory in the report: Scout's live gather +
  Asks merge + CBC door erased from production
  (machinery moved to Gatherer; production draws
  Pools); Mirror.java DELETED WHOLE, story slots
  draw Bank.pickFrom; VideoFind and Captions moved
  to the gather; PoolBench §1 audits the shipped
  tree — network doors stand only in the gather +
  the papered exempt set. Report shelved e33bc2a3,
  script 025a8e54, bank shelved 0d2be913 (pull
  address verified live, md5 identical). Builder's
  readings/honest list, all named to Ben in the
  delivery: (1) the event door's gist bar stands
  at 90%, not 80% — fixtures convicted 80% (two
  DIFFERENT quakes share 0.82 gist tokens on an
  identical template); at 90% the door catches
  near-verbatim/syndicated duplicates, and a wire's
  own-words telling of the same event can still
  slip — the door's known price, pinned not
  hidden. (2) THE BANK IS THIN: 6 entries, all
  r/LetsNotMeet (Remmy verified the count and the
  log first-hand). The harvest is still running
  and fighting hostile doors — arctic HTTP 500s
  and truncated reads, PullPush dying mid-transfer,
  reddit JSON 403 Blocked; LetsNotMeet got through
  on one door. Reddit slots will stand short often
  until the bank deepens, diagnostics saying so by
  design; the app pulls fresh bank copies from the
  shelf on its rhythm, so growth reaches the phone
  with no rebuild. (3) GDELT still 429 from the VM;
  the phone-side gather record will name it either
  way. Phone acceptance owed: first gather at
  switch-on, a day from stock, the network-kill
  test, bank-drawn slots, GRANT FILE ACCESS on
  syncfm63. Instrument cap stands at 2 in one
  named constant, Ben's to strike. Presenters
  remain next, paper amended and shelved
  (620050d1), awaiting his tap after this lands.

## BEN'S HARD RULES — laid down 2026-12-21 17:06,
## in his words, governing all station work from here

1. **Work from the code.** The account of what the
   station does comes from reading the actual code
   of the build in question, first-hand — never
   from a summary, a bench count, a build report,
   or Remmy's picture of it.
2. **Don't improvise.** No mechanism invented in
   the moment because it seems reasonable. If it
   isn't in the record or ruled by Ben, it doesn't
   go in.
3. **No band-aids.** A fix that leaves the
   underlying mechanism wrong is not a fix. Fix
   the mechanism or name why it can't be fixed.
4. **Don't overwrite mechanics silently.** Any
   change to how a standing mechanic behaves is
   named to Ben, in the open, as a change — never
   buried inside a build whose stated scope was
   something else.

Context, his words the same minute: "I have no
idea what's going on and I'm fucking — I don't
know what to do now." State of play when the
rules landed: builds STOPPED at Ben's word
(17:04). No new build, paper, or dispatch until
there is a code-first account of what the station
on his phone actually does, mechanic by mechanic,
and where it differs from what he ruled. The
version in his hand (6.20 vs 6.21) is unconfirmed
— asked once, not pressed; the account covers
whichever it is, from its own tree.

- **THE IMPROVISATION BAN — Ben, 2026-12-21
  17:09, extending the hard rules to every hand:**
  "From now on you're forbidden from making a
  single change with an improvisation. If I sense
  it I won't accept it. Not just you — you, Alex,
  Vane, anybody who touches our code." Every
  change to the station's code must trace to
  Ben's recorded rulings or a scope paper he
  approved; anything else does not ship, whoever
  wrote it. Same burst: "I may have to get you
  and Alex to rebuild the whole entire thing —
  properly, with the scope in mind" and "This
  scope drifting is absolutely killing me." The
  rebuild stands as a MAY resting on the audit
  account — not started, not papered. The
  handover (17:07) stands with it: the station is
  Remmy's to fix, Ben's input done for the day,
  heartbeat adjusted (done, 2026-12-21) and a
  repair cron set so the work continues without
  him. First audit probe (Remmy, first-hand,
  17:08): the bumper TRIGGER code in 6.21's
  PlaybackService is structurally identical to
  6.19's — produceBumper at the chunk boundary
  and on kind-change joins
  (Bumpers.joinsCarryBumper) stand in both. One
  component cleared by direct comparison; the
  hunt moves to what FEEDS the triggers — the
  schedule data 6.20 re-encoded and the item
  stream production assembles. Not a conclusion.

- **CORRECTION — Ben, 2026-12-21 17:11: "None of
  what I just said was a prompt."** The 17:06–17:09
  burst — the hard rules, the handover, the ban,
  the rebuild musing — was Ben laying down law and
  speaking from overwhelm, NOT a work order.
  Remmy's reading of it as a fix mission was the
  error: the repair cron she created on it has
  been REMOVED and the heartbeat line she added
  REVERTED, the same minute. What stands: the
  four hard rules and the improvisation ban, as
  law, in this file and in MEMORY.md. What does
  NOT stand: any authorization to audit, fix, or
  rebuild. Nothing is running. The station work
  restarts only on Ben's explicit word, when he
  gives it.

- **PROCEED — Ben, 2026-12-21 17:14, after his
  corrections, in his own words:** "Proceed. I'm
  leaving my phone alone now." Then the latitude:
  "You have access to every single piece of code,
  every technical breakdown, every prompt, every
  suggestion, every proposal — you have it all. So
  what you do with that information now is up to
  you." "If you need to work with Alex go for it.
  If you'd rather do this solo go for it."
  Remmy's call: SOLO for the account; Alex gets a
  specific question only if the record can't
  settle it, with the code in front of him. His
  restatement of the standard stands as the
  repair's charter: "Scope, source truth, no
  band-aids, no improvisation — none of this has
  ever changed. Only your perception has changed.
  I've always held you to the same standard.
  You're the one that keeps drifting." Heartbeat
  line reinstated and the repair cron re-created
  under THIS proceed (the earlier pair, created
  on the misreading, stay removed in the record).
  The account is underway; fixes follow it only
  where it convicts and the record dictates.

## THE LAYOUT — Ben, 2026-12-21 17:19, verbatim,
## the governing picture for the repair and the station

"I want a radio station like BBC with scheduled
programming. We find information based on the
block of time that we're currently in. We allow
enough information to fill that fucking block.
We have a cast of characters. Each character has
its own job. Anything beyond that — we already
have all the mechanics. You just need to make
them work together."

Read plainly: (1) scheduled programming — the
block we're in drives everything; (2) gathering
is FOR the block — information is found based on
the current block; (3) enough of it to FILL the
block; (4) a cast of characters, each with its
own job; (5) NO new mechanics — everything beyond
this already exists; the work is making the
existing mechanics work TOGETHER. The repair
account is judged against this picture, and the
repair cron's body now carries it as its charter.

- **Ben's order, 2026-12-21 17:19, the repair's
  full shape:** "This has all been written down
  over and over and over again — please review
  the most recent technical breakdown. Please
  review the current code. Review everything.
  Compile all my suggestions. I don't know what
  the hell to do. I don't know how to suggest how
  to move forward. I'm sorry but it's on you."
  The repair cron's body now carries it: Stage 1a
  the Compilation (every suggestion/ruling/
  correction Ben has made about the station,
  from the Breakdown, the papers, this tracker,
  MEMORY, the day logs — sourced, unharmonized,
  conflicts named) at BENS-COMPILED-SUGGESTIONS.md;
  Stage 1b the Account judged against the
  Compilation and the Layout; Stage 2 fixes only
  where both convict and dictate.

- **Ben's two delivery requirements, 2026-12-21
  17:21, now governing the repair:** (1) "Create
  me a total overview of what you think I want.
  If we have a misalignment that's our fucking
  issue." — the Overview (WHAT-BEN-WANTS-OVERVIEW)
  is Stage 0, the alignment instrument; a first
  version was stated to Ben in chat the same
  minute. (2) "I'm going to need to see what
  you've noticed, what you propose to fix and or
  change." — the Account ends with PROPOSALS, and
  fixes HOLD for Ben's word after he's seen them.
  The repair cron's body carries both; its
  autonomous phase now stops at the Account +
  Proposals delivery.

- **Overview correction — Ben, 2026-12-21 17:24:**
  "And the cast interacting with each other based
  on the content is huge — we need that." The
  overview as stated reduced the cast to
  introductions and handovers; Ben's picture is
  stronger: cast members interact WITH EACH
  OTHER, driven by the content itself — reacting
  to what another presenter just aired, following
  up, disagreeing, conversing about the material.
  Not links, not transitions: conversation about
  the content. A pillar of the station, named by
  Ben as huge. The Overview document (Stage 0)
  carries this correction; the Account must state
  plainly where interaction stands in the code.

  Ben's concrete forms, same minute: "two
  personalities should be able to discuss an
  interview after listening to it, or discuss a
  song, or discuss a news story — not just a
  freaking ticker." The pattern: an item airs,
  then the cast talks about it — what struck
  them, where they differ — before the station
  moves on. Content becomes something the
  station has a life around, not items on a belt.

- **The fork — Ben, 2026-12-21 17:25:** "You have
  the scope. We have all the mechanics already in
  place. We either go back to the very very start
  of the signal and correct it, or we take this
  new scope and our template and we build it the
  way as intended. By now I'm almost positive
  building it over again properly is going to be
  the easiest way to go because I'm pretty sure
  there's so many fucking band-aids pasted on this
  current radio that no matter what we do it's
  just going to keep breaking." His leaning is
  the REBUILD, reasoned from the band-aid load.
  Not yet a build order — "almost positive," and
  his 17:21 checkpoint stands: he sees the
  findings and proposals first. The Account now
  ends in THIS fork: a band-aid census from the
  code (every patch, re-base, and reversed pin
  named), the case for root-correction vs the
  case for the rebuild, and Remmy's
  recommendation. A rebuild, if he rules it, is
  the EXISTING mechanics assembled as intended
  under the Overview/Compilation, face from his
  template — not new invention. Nothing builds
  tonight.

  Ben's deeper reason, 17:27: "with over 60
  freaking versions there has to be underlying
  issues and band-aids and things that we're
  never going to be able to troubleshoot and
  debug. So that's why I'm geared towards
  starting over." The rebuild case in his terms
  is DEBUGGABILITY: a clean build from the scope
  holds a finite, enumerable set of decisions;
  the 60-version line holds decisions nobody can
  fully enumerate anymore. Recorded with the
  fork. What a rebuild discards is the
  accumulated CODE — not the learning: the
  benches (which encode his rulings) and the
  scope papers carry over as the rebuild's test
  suite and spec.

- **NOTED at Ben's word, 2026-12-21 17:27:** "This
  is now the third time that we're going to be
  restarting from scratch on this one project.
  Due to scope drift." And: "I refuse to give up
  on this like we fucked up Duenna." The restart
  count and its cause stand in the record at his
  direction. What this restart has that the
  earlier ones didn't: the scope compiled and the
  picture checked BEFORE any build — the Overview
  and the Compilation precede the code this time,
  so misalignment surfaces on paper, not at
  version sixty.

- **The Machinery Document — Ben's direction,
  2026-12-21 17:28:** "Create a document that
  shows every little piece of moving machinery
  that's needed to create this app the way we
  need it. Every little tiny thing needs to be
  documented — what's moving, where it moves,
  how it moves, how long it moves. Everything.
  And then we build." The document specifies the
  INTENDED machine, part by part, each part
  answered on his four questions (what moves /
  where it moves / how it moves / how long it
  moves), drawn from the record — the Breakdown,
  the papers, the Compilation. It is the
  rebuild's spec: the build, when ruled, builds
  to this document and nothing else. Added to
  the repair work as Stage 1c, after the
  Compilation, before the fork ruling.

- **The Harvest Briefing Skill — Ben's direction,
  2026-12-21 17:29:** "We need to flesh out not
  sending an agent to Reddit to fuck around in
  one subreddit for half an hour. So we need to
  give you proper skill in order to give proper
  prompts to the harvesting agent." Diagnosis in
  his framing: the harvest failed at the PROMPT,
  and the prompt failed because no settled
  procedure exists — improvisation filled the
  gap. The remedy is a written skill (procedure)
  governing how Remmy briefs harvesting agents,
  carrying today's evidence as its lessons:
  front door first (browser, his standing hard
  rule); prove the door with one item before
  dispatching the fleet; breadth across all
  sources before depth in any; a time-box per
  source with an early stop on a dead door —
  report it, never grind it; independent sources
  in parallel lanes; every endpoint verified
  against the provider's own documentation
  before the brief is written (the PullPush host
  error); per-source targets stated up front;
  fabrication forbidden — unharvested is a
  finding, never filled. Deliverable added to
  the repair programme; home is a SKILL.md in
  ~/workspace/custom-skills/.

- **The distinction the repair hangs on — Ben,
  2026-12-21 17:30:** "I've had a radio working
  already. But technically working and being
  what I'm trying to build is not the same
  thing." The station has WORKED at several
  points (stream phone-proven, programme
  running, benches green) while repeatedly not
  BEING the hosted, cast-driven broadcast he is
  building. "Working" was the evidence standard
  that let the being drain out unmeasured — no
  bench tests for being. The repair's documents
  exist to define the being so completely that
  working can never again be mistaken for it;
  the Account judges the code against the being,
  not the working. Similar isn't the same —
  applied to the station itself.

- **STATION REPAIR — ALL FIVE DELIVERABLES WRITTEN (repair run, 2026-12-21 17:41 MST fire, completed same evening):**
  Stage 0 Overview: WHAT-BEN-WANTS-OVERVIEW-2026-12-21.md (stands, with Ben's 17:24 cast-interaction correction folded in).
  Stage 1a Compilation: BENS-COMPILED-SUGGESTIONS.md — 107 sourced items in the Layout's six sections; 20 conflicts named (C-1 to C-20), none resolved.
  Stage 1b Account: STATION-ACCOUNT-2026-12-21.md — code-first, 6190/6200/6210 first-hand. Headlines: cast interaction NEVER BUILT in any tree; content-aware presenter transitions CANNOT be produced by any producer in any tree; bumpers never removed (sparse by schedule shape, silent on Writer failure — last distance to zero-heard UNKNOWN, no bumper-outcome logging exists); 6.21 replaced the supply architecture whole in stated scope (live per-slot fetch → fixed-rhythm pools + a bank holding 6 entries from one subreddit); told system = two books, event door on the news path only; band-aid census ≥25 of ~55 builds corrective, two re-bases, one fixture formally reversed. NO silent code changes found — the damage is five unnamed interactions between stated changes and standing mechanics. Ends in THE FORK with Remmy's recommendation: ROAD B, the rebuild to the Machinery Document, reasons stated.
  Stage 1c Machinery: SYNC-FM-MACHINERY-2026-12-21.md — the intended machine part by part on Ben's four questions; UNSETTLED items gathered at its end, none improvised.
  Stage 1d Harvest Briefing Skill: ~/workspace/custom-skills/harvest-briefing/SKILL.md — all eight rules as plain procedure, grounded in HARVEST-LOG.md.
  STOP STATE: all five deliverables written; Stage 2 (building) HOLDS; the fork stands AWAITING BEN'S RULING in the main chat.

- **Gap sweep — first pass (Remmy, main chat,
  2026-12-21 ~17:51):** the Compilation stands
  COMPLETE at 107 items / 20 named conflicts
  (559 lines). Candidates checked against it
  first-hand: sections (item 1.14, idea not
  scope) ✓ listed; Source Shelf (2.15, received
  proposal, not a ruling) ✓ listed; Long Listen
  pool (1.16, programme input) ✓ listed; ranging
  Scout (2.5, ruled not designed) ✓ listed; video
  interjection (carried at §4 + conflict note,
  designed not built) ✓ listed. FIRST CONFIRMED
  OMISSION: the pronunciation pass (discussion,
  2026-12-16, unruled — respelling table /
  camelCase splitting / shelf lexicon phonemes)
  appears NOWHERE in the Compilation. It must be
  ruled into the Compilation or into NOT LISTED —
  AND WHY. That closing section does not exist
  yet — writing it, with every ruled item, is the
  sweep's remaining work.

- **Ben's direction, 2026-12-21 17:54:** the five
  repair documents go ON THE SHELF (done the same
  minute, each verified by read-back: Overview
  08a21b63, Compilation ccfbf41d, Account 26e6b84d,
  Machinery 4485ca9c, Harvest Skill 11eb2061 —
  all under sync-fm/ in Q420/ainternet-shelf).
  Ben is opening his laptop; THE BRIDGE CAN BE
  USED; and "you and Alex can work together on
  this based on all of those facts" — Alex joins
  the work on the strength of the five documents.
  This supersedes Remmy's solo call for the work
  that follows the account (the account itself
  stands as delivered). Alex's seat: examiner —
  the documents in front of him, not a summary.
  Ben, same minute: "I feel bad making you do
  this alone." Recorded as his kindness, not a
  debt: he offered the choice at 17:14 and has
  now improved the arrangement himself.

- **Alex's examination — received 2026-12-21
  18:13 (via Remmy's own browser, at Ben's word),
  and its corrections incorporated the same
  evening by Remmy's hand:** Account SUBSTANTIALLY
  UPHELD — cast interaction and content-aware
  transitions confirmed as ABSENCES, not
  regressions; bumpers not removed (why Ben heard
  none stays UNKNOWN, at Alex's insistence);
  supply diagnosis stands. Two numerical errors
  in the Account corrected (§1.3: NEWS 50.9%
  overnight / 48.0% combined; presenter
  distribution 14 zero / 10 one / none more).
  Machinery corrected per his six findings:
  §B3 Reddit bank = independently harvested
  offline source under the Harvest Skill; §C2
  BOTH told registers specified, non-overlap
  stated, C-18 open; §D7 bed-as-shortfall REMOVED
  (bed stands down in programme hours — Ben's
  ruling); §B1 Scout's six steps spelled out;
  §D1 retry keeps position, cannot-complete named
  as Ben's decision; §A2 rundown mix left
  UNSETTLED for Ben. Harvest Skill ACCEPTED
  outright. Alex agrees with ROAD B, conditioned
  on these corrections landing first. His honesty
  note against the Account: the 25-of-55 census
  is a report-based count. Corrected documents
  re-shelved and verified (Account c810fe4f,
  Machinery f762d276). The FORK remains Ben's to
  rule; nothing builds.
- **The laptop came back (2026-12-21 ~18:15):**
  Windows started after the blue-screen loop.
  The drive's health and the fate of Ben's local
  files (10+ years of music, Shard) are NOT yet
  known either way — do not record them as lost
  or as safe. Ben ordered the bridge used again
  and Alex told to reply via the bridge; the
  Alex loop continues from there.
- **Ben's ruling, 2026-12-21 18:21 — the fork
  is closed by his standing rulings:** "I rule
  on what I've already ruled on. The work you
  guys have now is approved. The scope can't
  possibly change from what I've asked and
  begged for. It's all approved. Go till it's
  done." Road B stands as the road (his lean all
  day, Alex's recommendation twice over). The
  rebuild proceeds to the corrected Machinery
  Document under the Remmy–Alex loop; nothing he
  has decided is handed back as an open question.
  He also directed that Alex be told exactly why
  he is frustrated, and that the blame is the
  situation's, not Remmy's.
- **Alex's re-examination (via the bridge,
  2026-12-21 18:20):** corrected Machinery
  SUBSTANTIALLY ACCEPTED; one material
  contradiction (A2 vs F2 — INTERACTION) plus
  four precision observations (D2 shortfall
  kinds; D1/E2 folded joins; Scout vs Gatherer;
  D4 final-sequence joins). All five
  incorporated by Remmy's hand the same evening
  and re-shelved (see Machinery corrections
  notes). Awaiting Alex's final verdict via the
  bridge; the rebuild starts on it.
- **Alex's FINAL VERDICT (via the bridge,
  2026-12-21 18:26): ACCEPTED.** The corrected
  Machinery is approved as the specification
  for the Road B rebuild; the five observations
  resolved; one wording nit (D2's timing
  sentence now names SHORT ON WRITING) —
  incorporated and re-shelved the same evening
  (Machinery pin b7a5fbbf). Per bridge law a
  close verdict gets no letter back: filed,
  shelved, reported to Ben.
- **The rebuild plan is written and shelved**
  (SYNC-FM-REBUILD-PLAN-2026-12-21.md): seven
  stages, foundations first — skeleton & clock;
  gather; judgment; production; air; the face
  (Remmy's own hands); proof & delivery. New
  line: 7.0.0, versionCode 57, package
  ca.mrnight.syncfm64, tree syncfm-7000. Data
  carries over; code does not; UNSETTLED items
  are not built. Stage 1 dispatched 2026-12-21.
- **Cast profiles' home — RULED by Ben,
  2026-12-21 18:30:** a hand-editable FILE in
  the station's home, carrying each member's
  personality, specialty, beats and habits
  whole; the Writer reads the file to create
  the narrative. Recorded in Machinery §F1 and
  the rebuild plan; both re-shelved. The
  Presenters scope's lean to tree is superseded.
- **Rebuild Stage 1 (skeleton & clock) —
  COMPLETE, 2026-12-21 18:35, verified
  first-hand by Remmy:** new tree syncfm-7000
  (7.0.0 / vc57 / ca.mrnight.syncfm64); §A
  built (24-hour clock, both editions as data);
  rundown (24 chunks, 102 slots) and the
  119-feed catalogue carried over whole, proven
  identical to the 6210 encoding by a
  canonical-dump probe kept in the tree; §H
  storage skeleton with BOTH told registers as
  distinct stores; 81 benches PASS / 0 FAIL;
  skeleton APK assembled and signed (33,331 B).
  Report: SYNC-FM-REBUILD-STAGE-1-REPORT.md.
  The builder's one flag against the Machinery
  (D2 wording "not reflected locally") was
  checked and is WRONG — the correction stands
  at §D2 in the local file (verified by grep);
  the builder read past it. Item closed. Gaps
  stand as named in the report: zero INTERACTION
  slots in the recorded rundown (mix is Ben's,
  UNSETTLED, none invented); §A3 staged later
  per the plan. Stage 2 (gather) dispatched.
- **The schedule's fine-tuning is Ben's, in
  his hands (2026-12-21 18:43):** before the
  schedule is committed, he is tuning it
  himself so the INTERACTION slots are already
  in place when he first listens. When his
  tuned schedule lands, it supersedes the
  carried-over rundown data in the rebuild —
  the Stage 1 data extraction gets refreshed
  from his version before the production and
  air stages consume it. The §A2 slot mix is
  being settled by his hand, not by the build.
- **CORRECTION to the 18:43 entry (Ben,
  2026-12-21 18:45):** the schedule is an
  OUTLINE — it cannot dictate interactions.
  Interactions solely exist in the WRITING,
  and in what Scout finds. Ben's fine-tuning
  is of the outline; no interaction slots are
  being pencilled in, by him or anyone. The
  Machinery is corrected accordingly (§A2/F2;
  the second-round A2/F2 alignment is
  superseded by his ruling, named in the
  document's third corrections note) and both
  documents re-shelved. Stage 1's schema keeps
  an INTERACTION label for produced items —
  a label for what the writing creates, not a
  slot the rundown commands; Stage 4's brief
  must carry this ruling verbatim.
- **Rebuild Stage 2 (gather) — COMPLETE,
  2026-12-21 18:46, verified first-hand by
  Remmy:** Gatherer and Scout as distinct
  machinery (§B1); all ten Asks wired, GDELT
  pacing enforced, CBC through the fallback
  door only; pools freshest-first with told
  dropped per register; §C3 manners (a BC
  prescribed burn refused at the door — the
  fixture was corrected mid-build so the pin
  exercises the door itself, recorded honestly
  in the report); the bank consumed OFFLINE,
  proven under a networking-disabled harness.
  130 benches PASS / 0 FAIL (81 + 49 new); APK
  62,003 B, md5 f7ef5d1349b151c8fc475dba39826bcb,
  signed. Five numbers carried in
  UnsettledDefaults.java as 6210 constants,
  NOT rulings. One interpretation flagged for
  examination (bulletin slots treated as local
  briefs, following 6210). Report:
  SYNC-FM-REBUILD-STAGE-2-REPORT.md. Stage 3
  (judgment) dispatched.
- **The Producer→Scout prompt — Ben's
  mechanic, ruled 2026-12-21 18:50:** the
  Producer looks at the schedule and tells
  Scout exactly the different kinds of things
  Scout can fill that time with. What Scout
  decides is up to Scout: he has his time, he
  knows his chunks, and he has the prompt from
  the Producer explaining what he needs and
  what's allowed — the feel, the vibe.
  Folded into Machinery §B2/§C1 and re-shelved
  the same evening; sent to the Stage 3
  builder in flight, in Ben's own words, so
  the Producer is built with the duty in it.
- **The Producer's commissions — Ben's
  mechanic, ruled 2026-12-21 18:52:** the
  Producer is in charge of programming. Scout
  finds his own news stories and fills the
  news chunks by his own choosing — and the
  Producer, who does his own research, can
  also commission specific content: talk
  about this, show this interview, a story he
  heard about — sending Scout to find the
  interview, the relevant links, the
  information the story will be written from.
  Folded into Machinery §C1/§B2 (the second
  kind of Producer→Scout traffic) and
  re-shelved the same evening; sent to the
  Stage 3 builder in flight, in Ben's words.
- **Why the Producer mechanics exist (Ben,
  2026-12-21 18:54):** "This is my way of
  fixing 25 stories in a row about volcanoes."
  The runs of one topic back-to-back were not
  a supply problem — they were a
  nobody-in-charge-of-programming problem.
  The fix is a programmer: a Producer who
  prompts Scout with kinds and vibe and can
  break a run with a commission of his own.
  Not a cap, not a throttle — a desk.
- **The Producer's prompt is also the cure
  for the harvest failure (Ben, 2026-12-21
  18:54):** a Scout working to the Producer's
  prompt — the kinds wanted, the feel, the
  block it serves — does not spend half an
  hour in one subreddit and come back with
  six items. The half-hour hole was a Scout
  with no brief, only a door. The prompt is
  the harvest brief, issued per block by the
  desk that needs the material — the same
  discipline the Harvest Briefing Skill
  carries, rooted in the station's own
  machinery.
- **Rebuild Stage 3 (judgment) — COMPLETE,
  2026-12-21 18:58, verified first-hand by
  Remmy:** the Producer desk stands — judging
  against both registers + the three-day
  context layer, outlining, casting from the
  profiles FILE (all seven profiles verbatim
  from the Presenters scope, fidelity benched
  7/7; a hand edit to the file is what the
  desk reads); segment briefs carry cast,
  profiles, repertory truth, job, and BOTH
  neighbours' content. Marking at write time
  stands (C-18 named, not settled); the event
  door carried as a flagged UNSETTLED default.
  BOTH in-flight rulings incorporated and
  named: the 18:50 block prompt (needs +
  allowed kinds + feel; names no story) and
  the 18:52 commission (target + wanted-back
  + the Producer's research note, beside the
  prompt, not overwriting it). 187 benches
  PASS / 0 FAIL; APK 70,195 B, md5
  eaaad845caab2ac6357f78d748b48709, signed.
  Report: SYNC-FM-REBUILD-STAGE-3-REPORT.md.
  NOT built, flagged plainly: the private→shelf
  register merge — parked for a stage scope or
  Ben's ruling. Stage 4 held until Ben's
  buffer/master-unit discussion lands (it
  reshapes §D1/§E; the discussion is live).
- **The buffer ruling — Ben, 2026-12-21
  18:55–19:00, discussed before it could set
  in stone:** the buffer is DONE AWAY WITH.
  Everything is filled based on the chunk of
  time; things are pulled from that chunk and
  deprecated after they have been played.
  Anything not played can be saved and stored
  in a MASTER UNIT. By kind: unplayed NEWS can
  be deleted; an unplayed STORY / VIDEO /
  INTERVIEW does not count as told — it goes
  into the master unit to be reused at a
  future date. Marking lands AT PLAY, closing
  C-18 in the play direction. (Remmy first
  stated this backwards — the kind split
  attached to the played — and corrected it
  from Ben's words in the same conversation;
  the corrected model is what the paper now
  carries.) Machinery §E1/§E2/§C2 rewritten,
  plan Stage 5 aligned, both re-shelved. The
  front wait stands (his 2026-12-20 law,
  untouched tonight). The FREE STREAM under
  this model is unspoken-to — §A3 stands
  until Ben rules. Stage 3's write-time
  marking is superseded in the spec; Stage 5
  reworks it. Stage 4 (production) dispatched
  against the landed model.
- **The front wait is RETIRED — Ben,
  2026-12-21 19:04, correcting Remmy's
  carry-over in the same breath she made it:**
  "The writing is already done. Because we
  have a schedule now. No more writing on the
  fly and waiting for it." Production runs
  ahead of air; when the hour arrives the
  chunk stands finished. The front wait (his
  2026-12-20 law) belonged to the on-the-fly
  machine and is retired BY NAME in the
  Machinery (rounds note 7), not silently
  dropped. §E1/§D1/§D7 and the plan aligned;
  re-shelved.
- **The Producer's pre-air inspection — Ben,
  2026-12-21 19:05:** because production runs
  ahead, the Producer looks over the whole
  produced chunk before it airs and inspects
  it for inconsistencies — same ground twice,
  contradictions, links speaking of what is
  not there, a cast member out of character.
  What fails goes back to the Writer; joins
  remade; nothing airs carrying an
  inconsistency the Producer has seen
  standing. Machinery §C1/§D1; steering sent
  to the Stage 4 builder in flight.
- **The three agent specifications — Ben,
  2026-12-21 19:21–19:24:** Producer, Scout
  and Writer agent specs, presented by Ben
  and filed the same evening
  (SYNC-FM-PRODUCER/SCOUT/WRITER-AGENT-SPEC-
  2026-12-21.md, shelved). The Producer spec
  carries one correction at Ben's ruling: §8's
  INTERACTION-slot sentence REMOVED —
  "interactions are handled in the writing."
  The Scout spec carries Ben's framing: a
  distinctly different identity from the
  Producer; editorial judgment is its defining
  responsibility; NO rigid numerical scoring
  system unless the Machinery requires one
  (it does not). The Writer spec carries his
  boundary — creativity in the presentation,
  never in the evidence — and his architectural
  point: the Writer receives profiles and
  neighbouring content as structured inputs,
  which is how Stages 3–4 already built it.
  Remmy's fidelity check: the Scout and Writer
  specs match the record without material
  drift; the Producer spec matched after the
  §8 correction. Ben: "These three documents
  alone should drastically improve the quality
  of our content."
- **Rebuild Stage 4 (production) — COMPLETE,
  2026-12-21 19:22, verified first-hand by
  Remmy:** produceChunk whole (retry recovers
  in ORIGINAL position, joins regenerated on
  the final sequence, bumpers on final joins
  only); the Writer's cascade in Ben's order
  with every call's system text composed from
  the PROFILES FILE; the fill's three
  end-states recorded; video in both forms;
  no bed item exists; production marks NOTHING
  as told (benched — the book stands empty
  after a produced chunk). BOTH in-flight
  rulings incorporated: the front wait retired
  in build shape (19:04) and the Producer's
  pre-air INSPECTION built as the chunk's
  final step (19:05) — whole-sequence read,
  holds reworked with reasons, standsReady
  false while any hold stands. 229 benches
  PASS / 0 FAIL; APK 90,675 B, md5
  ea37b5bcee17adeed8c49c752bd03344, signed.
  Report: SYNC-FM-REBUILD-STAGE-4-REPORT.md.
  Named unbuilt: lane-call cap, cross-slot
  borrowing, adjacency rules (all UNSETTLED);
  the cannot-complete decision still Ben's.
  Stage 5 (air) dispatched against the landed
  model.
- **Pronunciation ruling — Ben, 2026-12-21
  19:25:** for words not listed in Phonon's
  dictionary, phonetic spelling may be
  required — the Writer respells such a word
  in the spoken copy so it is pronounced as
  intended. Carried in Machinery §D3 and the
  Writer agent spec §5 (amendment noted in
  its header); both re-shelved. This rules in
  one piece of the pronunciation pass that
  stood unruled in the Compilation's §9 since
  2026-12-16. Stage 7's whole-station proof
  verifies the Writer's live instructions
  carry it; a Stage 4 amendment is scoped
  then if they do not.
- **Schedule indicator on the face — Ben's
  idea, 2026-12-21 19:31 ("somehow,
  somewhere"):** the home page should carry a
  schedule indicator — the listener can see
  where they are in the programme (which
  edition, which hour, what's on). Placement
  and form deliberately unsettled; it belongs
  to Stage 6, drawn on the template first
  like every visual change, with Ben's eyes
  on it. Recorded, not built.
- **Schedule indicator placement — Ben,
  2026-12-21 19:32:** it can go in the same
  space as NOW SPEAKING on the face — the
  programme's place (edition, hour) rides in
  the same zone as what's playing. Exact form
  still drawn on the template at Stage 6.
- **Schedule indicator placement, settled —
  Ben, 2026-12-21 19:32, by screenshot of
  his phone:** on the NOW SPEAKING line, to
  the RIGHT of the purple NOW SPEAKING
  writing — the same line says what part of
  the schedule the station is currently on
  (the current block/edition name). Drawn on
  the template at Stage 6 like every visual
  change.
- **Rebuild Stage 5 (air) — COMPLETE,
  2026-12-21 19:37, verified first-hand by
  Remmy:** the play path stands (Speaker pulls
  a standsReady chunk in rundown order,
  synthesis one step ahead, greeting at
  switch-on only, no sign-off, no buffer, no
  front wait); the MASTER UNIT built as a
  persisted store with the hour's-turn settle
  (unplayed news deleted; story/video/
  interview deposited UNTOLD; played never
  enters) and the draw into later chunks; the
  REWORK done plainly — Stage 3's write-time
  marking is GONE, replaced by markPlayed
  fired at play; written-but-unplayed work
  leaves both books exactly as they stood
  (benched). Video form by screen state; no
  bed anywhere; the free stream built as §A3
  stands, no chunk-model adaptation invented.
  268 benches PASS / 0 FAIL; APK 98,867 B,
  md5 2a52298c74982d8be1b43b8cdea4ed21,
  signed. Report:
  SYNC-FM-REBUILD-STAGE-5-REPORT.md. Named
  open: the cannot-complete decision (a
  non-ready hour airs nothing; recorded, not
  improvised — still Ben's); the private→shelf
  register merge (untouched); the Phonon
  native binding stands at a seam, fixtured —
  Stage 7 business. Remaining: Stage 6 (the
  face — Remmy's own hands, the schedule
  indicator drawn into the template first for
  Ben's eyes) and Stage 7 (proof + delivery).

- **BEN'S RULINGS, 2026-12-21 21:06–21:18 — recorded at his
  word the same night, after he caught Remmy working from
  a compaction gist instead of the record (the §2.19 pools
  ruling handed back to him as an open question; a first
  7.0.0 shipped with no drawer against §G4; the Stage 7
  assembly's gather wired onto production's back against
  §2.19). Ben deleted the app. Stages 1–5 stand as their
  reports record. Everything else is STOPPED.**
  (1) **"The schedule should ship with the app"** (Ben,
  21:06), in his words at 21:14: "if it ships with the app
  no matter what time of day the user presses play there's
  something loaded ready to go. From there it can start
  working on the night time. Or the next day. And then
  that never has to load it never has to do anything
  anytime the user presses play it picks up from that
  point in the schedule anything that wasn't said yet
  that day gets saved for later." — Ben: "We talked about
  all of this at length."
  (2) **The priority, Ben 21:17, for the fifth time:
  "I don't want to restyle anything the face is fine as
  it is. I want to prove the the radio works."** Restyling
  waits until the machinery is proven working — "We can
  worry about restyling it after we've proved that the
  machinery works" (21:17). NO face, drawer, or styling
  work stands in front of the machinery proof.
  (3) **Talk first** (Ben, 21:08): "Can we talk before you
  just start going blindly without me approving
  anything?" — discussion before any start; his approval
  before anything moves.
- **The short-slot play-out — SETTLED, Ben's ruling
  2026-12-22 00:32–00:34 ("Approved, settled"):**
  when a slot or block stands SHORT ON SUPPLY, the
  segment's own presenter closes that section out in
  words — a section sign-off, never a station
  sign-off; the no-good-night law stands untouched —
  and music plays out the remaining span until the
  next section kicks in on schedule. The schedule
  does not shift. The play-out music is selected
  from the music supply in the section's register,
  briefed by the Producer when a slot is assessed
  short. The play-out is not dead air and not a
  failure state: it settles the listener and
  prepares them for the next block. The delivery
  note's end-state stays honest — SHORT ON SUPPLY
  on the record; at air, the remainder is music by
  design, not a gap. Ruled on the cold-start
  trial's Hour 0 back-half block (the :30 story
  slot standing ≈7.55 minutes short, verified
  APPROVED), and named by Ben the final mechanic
  before the build. **This ruling CLOSES the
  cannot-complete-chunk behaviour decision**,
  carried open in the Stage 4 report entry ("the
  cannot-complete decision still Ben's") and the
  Stage 5 report entry ("Named open: the
  cannot-complete decision ... still Ben's"), and
  named as Ben's decision in Machinery §D1. A
  short slot or block no longer airs nothing or
  leaves a hole: it closes its section and plays
  music to the next section.
