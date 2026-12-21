# SYNC FM — THE SCOUT REWORK — scope paper

*Written by Remmy, 2026-12-21, for Ben's tap. Nothing in
this paper is built until he taps it.*

*AMENDED the same day, before any tap, as one clean
rewrite — not a patch on the first text. The amendment:
Ben adopted the pool architecture (2026-12-21 16:26,
"Adopted") and ruled the erasure (16:28): "We have to
make sure that we erase any machinery that relied on
live if we replacing it with a backlog." His warning
stands at the head of the build, in his words: "This is
where a band-aid can ruin the station." Provenance of
the paper itself: Ben's ruling, 2026-12-21 15:47 — "We
need to totally reconfoculate how Scout's going and
finding his stories. That's our very next move" — and
his verdict the same minute: "Somehow we're back at a
news ticker." The Reddit bank is Ben's own proposal
(15:50), its first harvest already running under his
tap while this paper waits for his.*

## Governing sentences

**Scout chooses; he does not accumulate.** Every story
on the air was picked — for its hour's theme, against
its event, from stock that was judged when it entered.

**Production never fetches.** Only the gather fetches,
and it fetches only into pools. Everything the station
airs was already in the house before its hour began.

## The evidence — four findings, each labelled

1. **The register cannot see an event twice.**
   *(Code-proven, read first-hand 2026-12-21.)*
   Producer.isTold matches the told register on the
   exact title key, then the exact source link — its
   own comment says "and nothing else is read into
   it." The same event arriving from two outlets under
   two headlines is two stories to the station. Ben,
   from his own listening the same afternoon: "He
   literally fed us the same story twice."

2. **Reddit's door died silently, and the slot with
   it.** *(Code-proven + live-fetched, 2026-12-21.)*
   A Reddit story slot is produced live at production
   time: produceStorySlot walks the slot's subreddits,
   fetching through the Mirror (Arctic Shift), and if
   no subreddit yields a pick the slot produces
   nothing — no fallback, no diagnostics line, no mark
   anywhere. At 15:48 on 2026-12-21 the mirror answered
   a live fetch with {"data": null, "error":
   "Technical difficulties"} — the service erroring at
   the source (duration unchecked). Ben's ear: "There's
   no Reddit anymore for some reason." The mirror's
   only pick discipline, when it works, is length.

3. **The instruments flood any pile they feed.**
   *(Phone-proven — Ben's register screenshot,
   2026-12-21 15:45.)* Of the last eleven stories in
   the told register, all marked inside one production
   burst (14:59–15:02), seven were USGS earthquakes
   and two were raw-titled EONET prescribed-fire items
   ("Prescribed Fire BRR Brood Pond RX, Matagorda,
   Texas"). The instruments never run dry, and nothing
   in Scout counts them. Ben: the station "got obsessed
   with earthquakes."

4. **Nobody judges, and everything is fetched live.**
   *(Design fact.)* The chain's only fitness tests are
   the name-only topic sieve and dropTold's exact
   matching; whatever the gather window hands over at
   production time becomes the pile, and the fill takes
   it in order. Every content source — feeds, Asks, the
   mirror, video search — is a live dependency of the
   production path, so every source's bad day is the
   station's bad hour, invisibly. A scheduled, themed,
   hosted programme presents, in Ben's words, as "just
   story after story" — a news ticker.

## The legs

### Leg 1 — Pools, not pipes
All content reaches the air from stocked pools, held
in the station's shelf home under the standing file
discipline (the register, the queue, and topics already
live there — in Ben's words, "the program already knows
where to find it because we already have a backlog").
Pools are tiered by how fast their contents rot:

- **The evergreen pool** — the Reddit bank (Leg 6) and
  its future kin: features, mysteries, true crime.
  Stocked weekly. No expiry; the told register governs.
- **The daily pool** — the day's news, world, Canada
  and BC, science, tech: the catalogue and the Build A
  Asks, gathered by the app itself on a rhythm — a
  morning gather and top-ups through the day (three
  gathers a day is the shape Ben adopted). An entry
  dies at the second gather after its own; old =
  expired stands beside told = expired.
- **The bulletin shelf** — conditions whose value is
  *right now*: DriveBC corridor, BC Wildfire near
  Sicamous, weather, major quakes, space weather.
  Gathered on a short cycle; an entry dies at the next
  cycle. Even bulletins enter only through the gather
  and are read by production from the shelf — there is
  no live wire into production, for anything.

Gathers run while the station runs. At switch-on, the
first gather stocks the pools before the first chunk is
produced — the front wait (Ben's standing law) covers
it, and it will be longer by the gather; that cost is
named here, not hidden. Pools persist across offs in
the shelf home; expiries do the freshness work at draw
time. Judging (Leg 3) happens at intake, when a
candidate enters a pool, and composition at draw
remains Producer's standing job.

### Leg 2 — Erase the live machinery
Ben's ruling, and the paper's guard against the
band-aid he named: whatever relied on live fetching in
the production path is **erased**, not bypassed, not
kept as a spare.

- Before building, the builder inventories **every**
  production-path live dependency by name — the call
  site, what it fetched, what replaces it — and the
  inventory rides in the build report. Known at paper
  time (the builder's inventory governs, and must be
  complete): the Mirror fetch inside produceStorySlot;
  Scout's per-chunk live gather of the catalogue and
  the Asks inside production; video search (VideoFind)
  at production time — video candidates are stocked by
  the gather like everything else, and production plays
  the stocked pick (the embed streaming at air time is
  the medium itself, not a sourcing fetch); any
  mid-production re-fetch or re-walk when a pile runs
  dry.
- Each inventoried item is removed from the production
  path. Fetching code that the gather still needs is
  *moved* to the gather; its production callers are
  deleted, not disabled.
- The build report proves the erasure: the inventory,
  each item marked erased or moved, and a code audit
  showing no production code path opens a content
  source. The Writer lanes (writing, not sourcing) and
  on-device Phonon are not content sources and stand
  untouched.
- A build that leaves a live path standing "just in
  case" has failed this leg, whatever else it passes.

### Leg 3 — Scout judges, at intake
At each gather, every candidate is judged before it
enters a pool: kept or dropped against the shelves it
could serve (keeps with their themes) and a
worth-telling bar (a real event, a real story — not a
data label, not an administrative notice, not a weaker
duplicate of a stronger telling already stocked).
Judgment is a function in the existing chain, not a new
machinery piece: it runs on the standing Writer-lane
cascade, batched per gather — never a call per story —
under the standing pacing and pooled-free discipline.
Drops are counted per source in the gather's record
(Leg 7), so judging is visible, not vibes. The agreed
division stands — Scout discovers and evaluates,
Producer verifies and composes, Writer expresses. This
leg is Scout-as-judge, pulled forward from the
editorial build by Ben's 15:47 ruling.

### Leg 4 — The register learns events
On draw, the told check gains an event level behind
its exact doors: a stocked candidate whose event
matches a told story's event — same happening, judged
on titles and gists — is dropped even when its headline
and link differ. The acceptance shape is Ben's own
case: two differently-titled tellings of one event (one
the drone story he heard twice) produce one airing.
The Reddit path keeps its own book, which already
guards by post ID (Leg 6).

### Leg 5 — Instrument manners, at the pool door
- A density cap at intake: at most **2** instrument
  items (USGS / EONET / SWPC event items) enter the
  daily pool per gather. *(The number 2 is Remmy's
  proposal, written here for Ben to strike or change
  at the tap; it is not a settled ruling.)* The
  bulletin shelf is exempt — a major quake's value is
  its freshness, and the shelf's short expiry is its
  discipline.
- Administrative items never enter as stories:
  prescribed burns and their kin are data, not events.
  A genuine wildfire is an event; a scheduled RX burn
  notice is not.
- A raw data label never reaches the Writer as a
  title: an instrument item that stands is stocked as
  an event to narrate, in plain words.
- Standing thresholds (SWPC narrates at Kp ≥ 4, and
  the like) are untouched.

### Leg 6 — The Reddit bank (Ben's mechanism)
The Mirror retires whole — from production (Leg 2) and
from the station. In its place, the evergreen pool's
first citizen:

- Reddit story slots draw from **the bank**: harvested
  posts, each entry carrying its exact title,
  subreddit, permalink (the post ID rides in it), post
  date, harvest score, kind label (NoSleep = fiction;
  singularity / LocalLLaMA = speculation; the rest =
  testimony), the FULL post body verbatim, and — for
  thread/question posts — the top five comments
  verbatim with their scores. (The first harvest, ~100
  entries against the schedule's twelve subreddits
  weighted by slot demand, is already running under
  Ben's tap.)
- The pick discipline carries over whole: untold (by
  post ID, against the programme's book), clearing the
  standing floor, longest first — over the bank instead
  of a live fetch. The fill's pick-again rule (6.16)
  works on the bank the same way. The Writer's standing
  task is untouched: adapt the post into a broadcast
  story in our words, under the slot's FRINGE label,
  never read raw.
- Delivery: the bank lives on the shelf; the app pulls
  a fresh copy when its own is stale, on the harvest's
  weekly rhythm. No hands — least of all Ben's — move
  the file.
- A slot whose bank shelf is dry stands short and says
  so (Leg 7). It never falls back to a live fetch;
  the live door is retired, not kept as a spare.

### Leg 7 — Gathers report; slots never substitute
- Every gather leaves a record in the station's
  diagnostics: what was stocked, per shelf; what was
  dropped, per source, by the judge; and every source
  that errored, timed out, or returned nothing —
  named, in plain words, with what happened. A dead
  source is a fact on the record at gather time, never
  a silent absence discovered by the listener's ear.
- A failed gather leaves the standing pools in place,
  expiries ticking: the station airs a thinner day
  from honest stock rather than reaching for a live
  wire that Leg 2 erased.
- A themed slot whose shelf is dry stands short. It
  never fills with off-theme news drawn from another
  shelf. Standing short is honest; substitution is
  the ticker.
- CBC remains fallback-tier only, per Ben's ruling
  (2026-12-21): "a fallback, not a foundation" — in
  pool terms, CBC feeds the daily pool only when a
  shelf's primary sources have failed at gather, and
  the gather's record says so when it happens.

### Leg 8 — Shelves
The catalogue and the Asks are organised as named
shelves per theme; pools are stocked per shelf, and a
slot draws only from its own shelf — the Source Shelf
shape, adopted as the rework's structure. The free-API
shortlist Ben received 2026-12-21 (Hacker News, arXiv,
Crossref, OpenAlex, Environment Canada GeoMet, NASA's
keyed door) stands as candidate shelf material: a
candidate joins a shelf only by its own adoption check
(rate limits, licence, live fetch), papered at adoption
— never silently added by this build. GDELT and the
Build A Asks are already in and keep their standings,
including GDELT's pacing law (a 6-second floor between
calls), which now binds the gather.

## What this paper does not do

- **Presenters.** The cast paper (SYNC-FM-PRESENTERS-
  SCOPE-2026-12-21) stands written and untapped; it
  builds after this rework, on Ben's tap — a cast
  reading ticker piles would still sound like a
  ticker.
- **The editorial build.** The Writer's formatting /
  delivery skill and the broadcastability pass stay in
  their lane. Judging (Leg 3) decides what is stocked
  and told; the editorial build governs how it is
  written.
- **The three standing hazards** — the Writer lane-call
  total-duration cap, the produceChunk poison catch,
  and the presenter-link / retry-order fix — stand
  outside this paper, as they have stood; Ben's word
  moves them, nothing here does.
- **No new sources** are adopted, and no source's
  standing changes except the Mirror's retirement
  (Leg 6) — which is Ben's own proposal.

## What will still be wrong if this works perfectly

- GDELT answering live from Ben's phone remains
  unproven either way; the gather now depends on it
  at gather time instead of production time, which
  changes where the proof lands, not whether it is
  owed.
- The cast remains unbuilt until the presenters tap.
- The pools are finite by design: a station left off
  for two days wakes to expired pools and a longer
  first front wait while the gathers restock. Named
  here so it is never mistaken for a failure.
- A story that breaks between gathers waits for the
  next one. The station gives up being first; it was
  never going to win that race.
- The Writer still writes what the pools hold; a
  well-judged pool badly written is the editorial
  build's problem, untouched here.

## Benches the build must pass

- **Erasure bench (Leg 2's teeth):** a code audit of
  the shipped tree finds no production code path that
  opens a content source; the build report's inventory
  lists every former live dependency and its fate.
  A full fixture chunk airs end-to-end from stock
  with content networking absent from production.
- **Event-dup bench:** two differently-titled,
  differently-linked tellings of one fixture event in
  one pool → exactly one is drawn and aired; the
  register holds one entry for the event.
- **Intake benches:** off-theme and data-label fixture
  candidates are dropped at intake and counted;
  instrument fixtures beyond the cap do not enter;
  a prescribed-burn fixture never stands as a story.
- **Expiry bench:** a daily-pool entry dies at its
  second gather; a bulletin dies at its next cycle;
  a told item never redraws, from any pool.
- **Bank-draw bench:** a bank fixture entry is picked
  under the standing discipline, marked told by post
  ID, and never picked again; a dry bank shelf leaves
  the slot short with a diagnostics line, and no live
  fetch is attempted.
- **Dead-door bench:** a fixture source erroring at
  gather → the gather's record names it, the standing
  pools air the day, and no slot substitutes off-theme
  stock.
- **Shelf bench:** a slot's drawn items come only
  from its own shelf.
- All standing benches (the 1,448 of 6.20.0) keep
  passing, except those that exercised the erased
  live paths — which are replaced by this paper's
  benches, and the replacements are named in the
  build report. The register, queue, and fill laws
  stand except where a leg above says so.

## Phone acceptance — Ben's terms

- A day's register slices read chosen, not
  accumulated: themes visible, no single source class
  flooding a chunk.
- The same event never appears twice in the register
  under two headlines.
- Reddit stories are on the air in their slots, drawn
  from the bank, with the mirror gone from the build.
- Instrument items sit within the cap in any chunk's
  slice Ben opens.
- A source outage shows its name in the gather's
  record instead of vanishing.
- The station airs a full day from stock — and if Ben
  kills the network mid-day, the station keeps its
  schedule from the pools until they honestly run
  dry.
- The acceptance is Ben's ear and Ben's register, on
  his phone — benches do not stand in for it.

*Paper ends. Amended version, 2026-12-21. The
governing sentences, the four findings, and the eight
legs are the scope. Anything not named here is not
in it.*
