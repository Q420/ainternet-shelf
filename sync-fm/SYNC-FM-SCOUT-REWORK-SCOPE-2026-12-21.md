# SYNC FM — THE SCOUT REWORK — scope paper

*Written by Remmy, 2026-12-21, for Ben's tap. Nothing in
this paper is built until he taps it. Provenance: Ben's
ruling, 2026-12-21 15:47 — "We need to totally
reconfoculate how Scout's going and finding his stories.
That's our very next move" — and his verdict the same
minute: "Somehow we're back at a news ticker." The Reddit
bank leg is Ben's own proposal (2026-12-21 15:50), tapped
into motion the same afternoon ("Start the first harvest
now — the bank fills while the paper gets written"); the
first harvest is running while this paper is written.*

## Governing sentence

**Scout chooses; he does not accumulate.** Every story on
the air was picked — for its hour's theme, against its
event, from a source that answered — and no event airs
twice because two headlines named it differently.

## The evidence — four findings, each labelled

1. **The register cannot see an event twice.**
   *(Code-proven, read first-hand 2026-12-21.)*
   Producer.isTold matches the told register on the exact
   title key, then the exact source link — its own comment
   says "and nothing else is read into it." The same event
   arriving from two outlets under two headlines is two
   stories to the station. Ben, from his own listening
   the same afternoon: "He literally fed us the same
   story twice."

2. **Reddit's door died silently, and the slot with it.**
   *(Code-proven + live-fetched, 2026-12-21.)* A Reddit
   story slot is produced live at production time:
   produceStorySlot walks the slot's subreddits, fetching
   through the Mirror (Arctic Shift) and taking the first
   pick that clears the floor. If no subreddit yields a
   pick, the slot produces nothing — no fallback, no
   diagnostics line, no mark anywhere. At 15:48 on
   2026-12-21 the mirror answered a live fetch with
   {"data": null, "error": "Technical difficulties"} —
   the service erroring at the source (duration
   unchecked). Every Reddit slot in every chunk since
   the door sickened has silently stood empty. Ben's
   ear: "There's no Reddit anymore for some reason."
   The mirror's only pick discipline, when it works, is
   length — the longest untold post clearing the floor.

3. **The instruments flood any pile they feed.**
   *(Phone-proven — Ben's register screenshot,
   2026-12-21 15:45.)* Of the last eleven stories in the
   told register, all marked inside one production burst
   (14:59–15:02), seven were USGS earthquakes and two
   were raw-titled EONET prescribed-fire items
   ("Prescribed Fire BRR Brood Pond RX, Matagorda,
   Texas"). The instruments never run dry, and nothing
   in Scout counts them. Ben: the station "got obsessed
   with earthquakes."

4. **Nobody judges.** *(Design fact.)* The chain's only
   fitness tests today are the name-only topic sieve (a
   story fits a topic if the topic's name appears in its
   title or gist) and dropTold's exact matching. Whatever
   the gather window hands over becomes the pile; the
   fill takes the pile in order. A scheduled, themed,
   hosted programme therefore presents, in Ben's words,
   as "just story after story" — a news ticker.

## The legs

### Leg 1 — Scout judges
Above the sieve and dropTold, an evaluation pass over
each slot's candidates before the pile is set: kept or
dropped against the slot's brief and strand (keeps with
the hour's theme) and a worth-telling bar (a real event,
a real story — not a data label, not an administrative
notice, not a duplicate of a stronger telling already in
the pile). Judgment is a function in the existing chain,
not a new machinery piece: it runs on the standing
Writer-lane cascade, batched once per chunk gather —
never a call per story — under the standing pacing and
pooled-free discipline. Drops are counted per source in
the chunk's diagnostics (Leg 5), so judging is visible,
not vibes. This leg is Scout-as-judge, pulled forward
from the editorial build by Ben's 15:47 ruling; the
agreed division stands — Scout discovers and evaluates,
Producer verifies and composes, Writer expresses.

### Leg 2 — The register learns events
On the news path, the told check gains an event level:
a candidate whose event matches a told story's event —
same happening, judged on the candidate's and the told
story's titles and gists — is dropped even when its
headline and link differ. The exact title/link proofs
stand as the fast first door; the event check is the
second door behind them. The acceptance shape is Ben's
own case: two differently-titled tellings of one event
(one the drone story he heard twice) produce one airing.
The Reddit path is untouched by this leg — its book
already guards by post ID, and bank entries carry true
titles and links (Leg 4).

### Leg 3 — Instrument manners
- A density cap per chunk: at most **2** instrument
  items (USGS / EONET / SWPC event items) in any one
  chunk's pile, unless the chunk's shelves are otherwise
  honestly dry. *(The number 2 is Remmy's proposal,
  written here for Ben to strike or change at the tap;
  it is not a settled ruling.)*
- Administrative items never stand as stories:
  prescribed burns and their kin are data, not events.
  A genuine wildfire is an event; a scheduled RX burn
  notice is not.
- A raw data label never reaches the Writer as a title
  to read around: an instrument item that stands is
  handed over as an event to narrate, in plain words.
- Standing thresholds (SWPC narrates at Kp ≥ 4, and the
  like) are untouched by this leg.

### Leg 4 — The Reddit bank (Ben's mechanism)
The Mirror retires from the production path — removing,
not adding. In its place:

- Reddit story slots draw from **the bank**: a file of
  harvested posts, each entry carrying its exact title,
  subreddit, permalink (the post ID rides in it), post
  date, harvest score, kind label (NoSleep = fiction;
  singularity / LocalLLaMA = speculation; the rest =
  testimony), the FULL post body verbatim, and — for
  thread/question posts — the top five comments verbatim
  with their scores. (Bank format as harvested; the
  first harvest, ~100 entries against the schedule's
  twelve subreddits weighted by slot demand, is already
  running under Ben's tap.)
- The pick discipline carries over whole: untold (by
  post ID, against the programme's book), clearing the
  standing floor, longest first — now over the bank
  instead of a live fetch. The fill's pick-again rule
  (6.16) works on the bank the same way.
- The Writer's standing task is untouched: adapt the
  post into a broadcast story in our words, under the
  slot's FRINGE label, never read raw.
- Delivery: the bank lives on the shelf; the app pulls
  a fresh copy when its own is stale, on the harvest's
  weekly rhythm. No hands — least of all Ben's — move
  the file.
- A slot whose bank shelf is dry stands short and says
  so in diagnostics (Leg 5). It never falls back to a
  live fetch; the live door is retired, not kept as a
  spare.

### Leg 5 — Doors fail loudly; slots never substitute
- Any source that errors, times out, or returns nothing
  during a chunk's production is named in that chunk's
  diagnostics: the source, and what happened, in plain
  words. A dead source is a fact on the record, never a
  silent absence. (The mirror's silent death is the
  founding case.)
- A themed slot whose shelf is dry stands short. It
  never fills with off-theme news. Standing short is
  honest; substitution is the ticker.
- Fallback order where a fallback exists at all is the
  standing one: same-theme shelf-mates first, then the
  slot stands short. CBC remains fallback-tier only,
  per Ben's ruling (2026-12-21): "a fallback, not a
  foundation."

### Leg 6 — Piles gathered to the fill
Per slot, the gather continues until the slot's minutes
can be filled from kept candidates, or the slot's shelf
is honestly dry — replacing the single gather window
whose luck currently decides the hour. Standing pacing
laws ride intact (GDELT's floor of 6 seconds between
calls is law, not a suggestion), and honestly dry still
stands short under the 6.16 fill law. This leg gathers
deeper; it does not gather wider — no new sources are
adopted by it (Leg 7).

### Leg 7 — Shelves
The catalogue and the Asks are organised as named
shelves per theme, and a slot draws only from its own
shelf — the Source Shelf shape, adopted here as the
rework's structure. The free-API shortlist Ben received
2026-12-21 (Hacker News, arXiv, Crossref, OpenAlex,
Environment Canada GeoMet, NASA's keyed door) stands as
candidate shelf material: a candidate joins a shelf
only by its own adoption check (rate limits, licence,
live fetch), papered at adoption — never silently added
by this build. GDELT and the Build A Asks are already
in and keep their standings.

## What this paper does not do

- **Presenters.** The cast paper (SYNC-FM-PRESENTERS-
  SCOPE-2026-12-21) stands written and untapped; it
  builds after this rework, on Ben's tap — a cast
  reading ticker piles would still sound like a ticker.
- **The editorial build.** The Writer's formatting /
  delivery skill and the broadcastability pass stay in
  their lane. Judging (Leg 1) decides what is told;
  the editorial build governs how it is written.
- **The three standing hazards** — the Writer lane-call
  total-duration cap, the produceChunk poison catch,
  and the presenter-link / retry-order fix — stand
  outside this paper, as they have stood; Ben's word
  moves them, nothing here does.
- **No new sources** are adopted, and no source's
  standing changes except the Mirror's retirement
  (Leg 4) — which is Ben's own proposal.

## What will still be wrong if this works perfectly

- GDELT answering live from Ben's phone remains
  unproven either way; this rework does not change
  that proof's state.
- The cast remains unbuilt until the presenters tap.
- The bank is finite by design: a week with no harvest
  leaves Reddit slots honestly short. That finiteness
  is the bank's honesty, named here so it is never
  mistaken for a failure.
- The Writer still writes what the pile holds; a
  well-judged pile badly written is the editorial
  build's problem, untouched here.

## Benches the build must pass

- **Event-dup bench:** two differently-titled,
  differently-linked tellings of one fixture event in
  one gather → exactly one enters the pile; the told
  register afterwards holds one entry for the event.
- **Instrument-cap bench:** a fixture gather rich in
  instrument items → the chunk's pile holds no more
  than the cap; a prescribed-burn fixture item never
  stands as a story.
- **Judge bench:** off-theme and data-label fixture
  candidates are dropped before the pile, and the
  drops are counted in the chunk's diagnostics.
- **Bank-draw bench:** a bank fixture entry is picked
  under the standing discipline, marked told by post
  ID, and never picked again; a dry bank shelf leaves
  the slot short with a diagnostics line, and no live
  fetch is attempted.
- **Dead-door bench:** a fixture source erroring at
  gather → the diagnostics name it, the slot falls
  back in the stated order or stands short, and no
  off-theme item enters the slot.
- **Shelf bench:** a slot's pile contains only items
  from its own shelf.
- All standing benches (the 1,448 of 6.20.0) keep
  passing; the register, queue, and fill laws are
  untouched except where a leg above says so.

## Phone acceptance — Ben's terms

- A day's register slices read chosen, not accumulated:
  themes visible, no single source class flooding a
  chunk.
- The same event never appears twice in the register
  under two headlines.
- Reddit stories are on the air in their slots, drawn
  from the bank, with the mirror gone from the build.
- Instrument items sit within the cap in any chunk's
  slice Ben opens.
- A source outage shows its name in diagnostics
  instead of vanishing.
- The acceptance is Ben's ear and Ben's register, on
  his phone — benches do not stand in for it.

*Paper ends. Written by Remmy's hand; the governing
sentence, the four findings, and the seven legs are
the scope. Anything not named here is not in it.*
