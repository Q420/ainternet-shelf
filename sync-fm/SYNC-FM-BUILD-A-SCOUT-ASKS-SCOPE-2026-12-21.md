# SYNC FM · BUILD A — SCOUT ASKS (detailed scope)

Written by Remmy, 2026-12-21, on Ben's tap. First build
of the sources-beyond-RSS programme
(SYNC-FM-SOURCES-BEYOND-RSS-PROGRAMME-2026-12-21.md).
Every endpoint below was verified live in the methods
sweep (CONTENT-METHODS-2026-12-21.md) unless labelled.

## Governing sentence

**Every method lands as the same thing at Producer's
door: an item with a title, a link, and a gist — no
matter what shape it arrived in.**

## The one new machine: the Ask

Scout today drains feeds. This build gives Scout a
second way of gathering: **the Ask** — a registered
question, made of four parts:

- an **endpoint** (one of the verified services below),
- a **query** (the words or parameters it is asked
  with),
- a **cadence** (how often it may be asked), and
- a **strand** (the pile its answers land in).

An Ask's answers are shaped into items at the door —
title, link, gist — and from that moment they are
indistinguishable from feed items: the told register
keys them by link, Producer judges them the same,
the fill counts them the same, the Writer writes
from them the same. A failed Ask returns nothing and
is named in the gather diagnostics; it never retries
inside the same gather, and it never blocks the
feeds' gathering.

The app reads XML today and has never parsed JSON;
every service below speaks JSON. A small JSON reader,
sufficient for these answers and no larger, is part
of this build and is named here so it is not a
surprise inside it.

## The Asks, one by one

**1. GDELT — the query wire.** Endpoint: GDELT DOC
2.0, ArtList mode, JSON. The query is built from the
strand being gathered — the niche's own words, with
`language:english` and source-country discipline,
because unfiltered GDELT is noise. Its answers are
article records (title, URL, date, domain) and land
in the strand that was asked under: a paranormal
question feeds the paranormal pile, a true-crime
question the true-crime pile. **Pacing is law:**
GDELT throttles at roughly one request per five
seconds (a second call inside a minute answered
429); Scout asks at most one GDELT question per
gather, rotating strands between gathers, and never
polls it like a feed.

**2. Wikipedia's daily three — the calendar wire.**
On This Day (events for today's date), the Featured
feed (today's featured article and most-read), and
Did You Know. Asked once a day and cached for the
day; their answers arrive nearly speakable (article
extracts) and land as history and oddity items. The
Writer still writes from them as from any source —
they are source material, not scripts.

**3. USGS earthquakes — the ground wire.** The
summary GeoJSON (magnitude 4.5+, past day) and a
radius query around BC. Answers become items in
Ben's terms — "a magnitude 4.9 struck near…" — and
land in the world/science pile; an event inside the
BC radius also lands in the local pile.

**4. NOAA space weather (SWPC) — the sky wire.**
The planetary K-index and the alert products. When
an alert says aurora may be visible over Canada, that
is a local night-sky item, and it lands in the local
pile as well as the space pile. Otherwise the K-index
narrates as a space item when it moves.

**5. NASA EONET — the event wire.** Open events:
wildfires, volcanoes, severe storms, as they open.
Answers land in the world pile; a BC wildfire event
also lands local.

**6. DriveBC — the road wire.** The events endpoint
answers province-wide; the phone filters client-side
to what matters here — Highway 1, Highway 97A,
Sicamous, Revelstoke — and the survivors land in the
local pile in the province's own words ("Highway 1
near Sicamous: compact snow").

**7. BC Wildfire — the fire wire.** The province's
ArcGIS layer, GeoJSON: fire number, status, size,
location, refreshed by the publisher every fifteen
minutes. In season this is a headline local item;
out of season it answers empty and costs nothing.

**8. Avalanche Canada — the snow wire.** The point
forecast for the ranges around Sicamous/Revelstoke:
danger ratings, highlights, confidence. The trap is
named so the builder never falls into it: the
parameter is `long=`, not `lng=` — the wrong one
answers 400, the right one the full bulletin. Daily
in winter; lands local.

**9. Open-Meteo — the weather wire.** Sicamous
itself (50.833, −118.986, resolved exactly): current
conditions, forecast, and air quality for smoke
season. The shared-IP quota on this VM was spent
during the sweep; the phone draws on its own quota,
which is why this Ask lives on the phone like every
other. Cached hourly; lands local.

**10. CBC — the fallback, and only the fallback.**
Per Ben's ruling of 2026-12-21: "it's not a
foundation it's just an option." CBC's undocumented
aggregate answers keyless with current Canadian
stories, and it is fragile by nature. In this build
it has no cadence of its own and is never asked on
a gather where the standing news sources answered.
It is consulted only when a news pile would
otherwise stand dry — and its items are marked as
fallback in the diagnostics, so the station always
knows when the fallback spoke. If CBC fails too,
the pile stands dry, exactly as today.

## Cadence, gathered whole

Asks ride Scout's standing gather rhythm — one chunk
ahead in programme hours, block-topping in the free
stream. Freshness windows: Wikipedia once a day;
weather hourly; the instruments and the local wires
per gather (they are light); GDELT one question per
gather, rotating. Nothing in this build polls
anything on a timer of its own.

## Benches

- One shaping pin per Ask: a recorded answer from
  the sweep, shaped into an item, its title, link,
  and gist checked field by field.
- A pacing pin: two GDELT questions never leave
  inside the throttle window.
- A fallback pin: with primary news standing, the
  CBC Ask is never consulted; with the pile dry, it
  is, and its items carry the fallback mark.
- Landing pins: a BC-radius quake stands in both
  piles it belongs to; a DriveBC event outside the
  corridor filters out.

## Not in this build

Build B's community wire and Build C's finished
voices; every credential-gated kind; server-side
gathering; listener intake. Environment Canada's
machine routes stay out — unproven from the VM, the
phone retest still owed — with Open-Meteo carrying
the weather meanwhile. Launch Library, the ISS
position, and the holidays calendar are benched
with the second rank, available to a later build.

## Acceptance, in Ben's terms

On Ben's phone, on the delivered build:
- A paranormal or true-crime hour draws stories no
  feed carried — GDELT was asked, and answered.
- The local hour can say what DriveBC says about
  the corridor, in the province's words.
- On a night the aurora is up, the station can say
  so from the sky wire, not from luck.
- History has a daily well: something happened on
  this day, every day, without a feed carrying it.
- When the news runs dry, CBC fills the pile — and
  the diagnostics show it was the fallback that
  spoke, never a foundation pretending.
