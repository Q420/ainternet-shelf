# SYNC FM 6.18.0 · SCOUT ASKS — BUILD REPORT

Built 2026-12-21, on Ben's approval the same day
("I love it. Approved. Tapped.") of the Build A
scope, SYNC-FM-BUILD-A-SCOUT-ASKS-SCOPE-2026-12-21.
First build of the sources-beyond-RSS programme.
Base tree: syncfm-6171, copied whole to
syncfm-6180; the 6171 tree was never edited.

## Deliverable

- APK: `apk/builds/sync-fm-6.18.0.apk`
- Size: **71,323,569 bytes**
- MD5: **4998e41f64ce62b0bcf7cce0b1f03214**
- Package `ca.mrnight.syncfm60`, versionCode 53,
  versionName 6.18.0, launcher label "sync fm
  6.18.0" (badging read back from the built APK).
- Signature verified; signer SHA-256
  `497a1704…7dd` (the standing key).
- `assets/embedded-keys.txt` rides inside at 142
  bytes (presence and size only — never opened,
  copied, or printed). FOR-BEN-ONLY, as every
  build on this line.

## What was built

Scout gains a second way of gathering beside
draining feeds: **the Ask** (new `Asks.java`) — a
registered question (endpoint, query, cadence,
strand) whose answers are shaped into ordinary
`Scout.Story` items at the door. Scout's gather
merges them after the strand filter (an Ask's own
query is its discipline) and before the sort, the
told drop and the cap, so the register keys them
by link, Producer judges them, the fill counts
them and the Writer writes from them exactly as
it does from feed items. The governing sentence
stands as papered: every method lands as the same
thing at Producer's door — an item with a title, a
link, and a gist, no matter what shape it arrived
in.

The ten wires, one by one:

1. **GDELT** — DOC 2.0 ArtList. The query is built
   from the strand being gathered (the strand's own
   words, quoted, with `language:english`; the
   general strand asks its basket: Canada/world/
   science/technology). Pacing is law in code:
   `GDELT_MIN_GAP_MS` (6 s, a second past the
   documented ~5 s throttle), at most one question
   per gather, the departure stamped before the
   call, strands rotating with the gathers
   themselves. A throttled answer (plain text)
   shapes to nothing and the gather walks on.
2. **Wikipedia's daily three** — On This Day
   events, the Featured feed (featured article +
   most-read), and Did You Know (which rides the
   Featured feed's own `dyk` array — verified in
   the fetched sample). Asked once a day, cached
   for the day; the day is marked only when the
   wire answered. Items land in the general pile
   as history and oddity.
3. **USGS** — the 4.5+ day summary plus a radius
   query centred on Sicamous (900 km, M2.5+, last
   two days). Items speak in Ben's terms ("A
   magnitude 5.2 earthquake struck…"). A BC-box
   event lands in the world pile and the local
   pile both (and the summary wire also feeds the
   science strand's gathers).
4. **NOAA SWPC** — the alert products and the
   planetary K-index (both the current object-row
   shape and the classic array shape are read). An
   alert carrying the aurora over Canada becomes
   an item in the space pile and the local pile
   both; the K-index narrates as a space item when
   it moves (≥ 4).
5. **NASA EONET** — open events to the world
   pile; a BC wildfire event also lands local.
6. **DriveBC** — the province-wide answer filtered
   on the phone to the corridor: Sicamous,
   Revelstoke, Highway 97A, or Highway 1 named as
   itself (Highway 19 and Highway 16 do not match
   — the boundary is pinned). Survivors land in
   the local pile in the province's own words.
7. **BC Wildfire** — the province's ArcGIS points
   layer (the live `BCWS_ActiveFires_PublicView`
   service, re-verified from the bench): active
   fires within 300 km of Sicamous, biggest first.
   Out of season it answers empty and costs
   nothing.
8. **Avalanche Canada** — the point forecast for
   Sicamous's coordinates, asked with **`long=`**,
   never `lng=` (the trap is pinned in the bench).
   One item per bulletin: the first day's danger
   ratings in the service's own displays, with the
   highlights behind them; the item's link is the
   bulletin's own address, so a new bulletin is a
   new item.
9. **Open-Meteo** — Sicamous (50.833, −118.986):
   current conditions, today's high/low and
   precipitation chance, air quality riding when
   the air service answers. Cached for the hour;
   the item's link carries the fetch hour, so each
   hour's weather tells once.
10. **CBC — the fallback, and only the fallback.**
    No cadence of its own. Scout's gather consults
    it only when the general pile would otherwise
    stand dry (nothing untold standing after the
    told drop), once, and its items pass the same
    told drop before joining. Its items carry the
    mark in their source — **"CBC (fallback)"** —
    and the asking is named in the diagnostics.
    If CBC fails too, the pile stands dry, exactly
    as before this build.

Cadence and failure law, as papered: the Asks
ride Scout's gather rhythm (one chunk ahead in
programme hours, block-topping in the free
stream); no new timers, no background polling. A
failed Ask returns nothing, never retries inside
the same gather, never blocks the feeds'
gathering, and is named in the gather diagnostics
— Diag gains an **ask account** (`noteAsk` /
`closeAsks` / `askAccount`, in the grammar
`gdelt+3 drivebc! cbc-fallback+5`), sealed as each
gather returns. Observation only: the account
changes no return, order, threshold or wait.

**The small JSON reader** (new `Json.java`) is in
the build as the paper names it: objects, arrays,
strings with the standard escapes, numbers,
booleans, null — sufficient for these answers and
no larger, with a depth ceiling. It is pure Java
(no Android, no framework JSON), so the bench
drives the shipped reader itself.

## Verification from the build bench

Every endpoint was re-fetched live from this
machine on 2026-12-21 before a line was shaped:
USGS, EONET, SWPC (alerts and K-index), DriveBC
(301 → `/api/events/`; HttpURLConnection follows),
Wikipedia (On This Day and Featured, the `dyk`
array read in the sample), Avalanche Canada
(`long=` → 200 with the full bulletin), Open-Meteo
(forecast and air quality), CBC aggregate
(`?type=story` → 200), and the BC Wildfire ArcGIS
directory and points layer. GDELT answered 429 —
the throttle text itself — on every bench attempt
from this shared egress, which is the pacing law
proving itself; its fixture is crafted to the
documented ArtList shape and named as crafted in
the bench.

## Benches

**1353 PASS / 0 FAIL** (suite at
`bench-6.18.0-2026-12-21/`, run log inside).
Baseline 6.17.1: 1,281. Deltas, each named in its
file's header:

- **AsksBench (NEW, 72 pins):** the JSON reader;
  one shaping pin per Ask over recorded answers,
  fields checked (title, link, gist, source,
  strand); the GDELT pacing pin (the floor stands
  at or past five seconds; a question inside the
  window is refused); the landing pins (a
  BC-radius quake stands in both piles; an
  out-of-corridor DriveBC event filters out);
  the fallback-order pin (CBC's door stands in
  the gather after the told drop, guarded by the
  dry general pile) and the diagnostics account.
- **FaceliftBench §6 (REWORKED):** the 6.18.0
  identity — drawer line "SF 6.18.0 · SCOUT ASKS
  · BUILD 6.18.0 · VERSION 6.18.0", cache name
  `airport_lounge_60`.
- **VideoLayerBench §2 (REWORKED):** the ORIGIN
  pin is the syncfm60 origin.

## Changed files (6171 → 6180, the whole list)

- `Asks.java` — NEW: the ten wires, their shaping,
  pacing, and caches.
- `Json.java` — NEW: the small JSON reader.
- `Scout.java` — the Ask merge and the CBC
  fallback door in `gatherFeeds`; the 6.18 class
  note. The feed gather's tables, filter, cap and
  silence budget are untouched.
- `Diag.java` — the ask account (observation
  only).
- `SetupDrawer.java` — one line: the build label.
- `VideoLayer.java` — one line: the ORIGIN.
- `PlaybackService.java` — one line: the cache
  name (`airport_lounge_60.mp3`).

## Named disagreements and builder's readings

- **The paper says the app "has never parsed
  JSON." The code disagrees:** the programme's
  Mirror (6.13) already reads its archive through
  the framework's `org.json`. The build followed
  the paper's operative ruling — a small JSON
  reader, part of this build, named in it — and
  wrote `Json.java` for the Asks rather than
  leaning on the framework's parser: the reader
  the paper names is the reader that shipped, and
  being pure Java it is the same code on the bench
  and on the phone. The Mirror is untouched.
- **Wikipedia's landing:** the paper says its
  items "land as history and oddity items"; no
  history strand stands in the registry (the
  Daylight Hours paper seeds one later, in its
  own build), and the programme's Archive hour
  already gathers its history through the general
  strand. Wikipedia's items land in **general**
  here; re-aiming them at a history strand
  belongs to the build that seeds it.
- **The fire wire's reach:** the paper lands BC
  Wildfire in the local pile without naming a
  radius; the build reads "local" as **300 km
  from Sicamous** (the Shuswap, the North
  Okanagan, Kamloops, Revelstoke), named here so
  the reading is on the record.
- **SWPC's K-index threshold:** "narrates when it
  moves" is read as **Kp ≥ 4** — the level of
  SWPC's own K04 warning in the fetched sample.
- **GDELT's window:** the paper's "roughly one
  request per five seconds" is floored at **6 s**
  in code, so a question never leaves inside the
  documented window.

## Not in this build (as papered)

Build B's community wire and Build C's finished
voices; credential-gated kinds; Environment
Canada's machine routes; Launch Library, the ISS
position and the holidays calendar; the Daylight
Hours encoding; theme strictness; the
presenter-link fix; the lane cap; the produceChunk
catch. No Ask was left incomplete: all ten wires
stand as papered.

## Acceptance (Ben's phone, as always)

The drawer's build line reading 6.18.0 · SCOUT
ASKS; a paranormal or true-crime hour drawing
stories no feed carried; the local hour saying
what DriveBC says about the corridor; the station
able to say the aurora is up on a night it is;
history's daily well flowing without a feed
carrying it; and — on a dry news gather — CBC
filling the pile with the diagnostics showing it
was the fallback that spoke.
