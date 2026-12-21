# SYNC FM 6.17.0 · THE NEW SOURCES — BUILD REPORT

Built 2026-12-21 by the builder, on Remmy's dispatch.
Authority: Ben, 2026-12-21 11:08 — "The sources build
is approved." The sources build as proposed and
approved is: add the 44 verified feeds from the gap
investigation (GAP-INVESTIGATION-2026-12-21.md,
Lane 2) to Scout's catalogue. Nothing else — no new
fetch method kinds, no CBC back-end fallback, no
theme strictness, no schedule rewiring, no programme
slot changes. This build is that addition, whole.

## What landed

Scout's CATALOGUE: 82 → 126 feeds. The 44 stand
appended after §10, grouped in their sections, so the
standing rows keep their places — general's §4 block
(rows 24–32) among them, which RegistryBench pins by
position. A name-only topic's sweep now walks all
126; the new sections are reachable the way all
catalogue material is, through that sweep and any
future slot that asks. No slot asks yet — no
programme wiring was touched, per the fence.

### The two new strands

The catalogue's sections are its strand tags, named
in the survey's voice ("AI news", "Science", "Space",
"Canadian & local"). The dark niches had no section;
they are created in that style:

- **§11 · Paranormal & UFO** (8) — The Daily Grail,
  Unknown Country, Liberation Times, The Black Vault
  Document Archive, MUFON, Latest UFO Sightings,
  Inexplicata, The UFO Chronicles.
- **§12 · True crime & dark history** (8) — Law &
  Crime, True Crime News, Oxygen Crime News,
  CrimeReads, All That's Interesting, Historic
  Mysteries, Morbidology, Crime Online.

### Additions to the standing sections (28)

- **§1 · AI news** (6) — IEEE Spectrum, Singularity
  Hub, Wired, The Register, Futurism, ZDNet. The
  section's standing contents (Ars Technica, The
  Verge, TechCrunch) already make it the catalogue's
  technology section in fact; the technology press
  lands there.
- **§2 · Science** (6) — Phys.org, ScienceAlert,
  Scientific American, MIT News, Interesting
  Engineering, Science News.
- **§3 · Space** (2) — EarthSky (astronomy-first),
  SETI Institute (astrobiology).
- **§4 · General / world** (5) — ABC News Australia
  Just In, South China Morning Post, The Independent
  World, Sky News World, RNZ News.
- **§8 · Canadian & local** (9) — Salmon Arm
  Observer, Revelstoke Review, Vernon Morning Star,
  Kelowna Capital News, CFJC Today Kamloops, The
  Tyee, APTN News, CTV News, The Narwhal. §8 is the
  catalogue's standing regional section; its standing
  contents already mix the local (CityNews Vancouver,
  Castanet) with the national (CBC Canada, Global
  News, The Globe and Mail Canada, National Post),
  so the national three (APTN, CTV, The Narwhal —
  BC-strong) ride there by the section's own pattern.

Every feed stands at exactly the URL the
investigation verified, under exactly its report
name (two labels lightly normalised to the
catalogue's plain style: "The Black Vault Document
Archive", "ABC News Australia Just In"). No
UNVERIFIED or stale feed from the report was added:
Mysterious Universe, The Debrief, IFLScience,
Discover, The Anomalist and the rest stand out, as
do the valid-but-stale Open Minds TV and Earthfiles.

### The survey grew with the catalogue

CatalogueBench and RegistryBench hold the catalogue
URL-for-URL against SCOUT-SOURCES.md's ranked
sections — a feed in one and not the other fails.
So the survey carries the same 44 in a new
2026-12-21 extension block (§§11–12 and the standing
sections' addition tables, in the survey's own table
shape, carrying only the measures the investigation
took: newest item at fetch, cadence, what it
carries), and the investigation's five
unverified/stale namesakes join its Unverified table
for the record. The hold stands verified both by
the benches and by a direct set comparison during
the build: survey span 126 URLs = catalogue 126
URLs, neither side holding one the other lacks.

## One discrepancy, named

The brief's bench list carried the pin "no sports
feed exists in the catalogue." The standing
catalogue has carried a §7 sports section (7 feeds)
since 3.6, and the build's own approved scope — add
the 44, nothing else, 82 + 44 = 126 — forbids
removing it. The pin is therefore carried in
SourcesBench in the only form both facts allow:
**no sports feed stands among the 44 added** (name,
URL and section all checked), and **§7 stands
exactly as it stood** — seven rows, unadded to,
unremoved from. Ben's standing no-sports ruling is a
topic-layer law (sports is not among his topics);
this build neither honours it less nor extends it —
it adds no sports source, which is what the
approval bought.

## Benches

**1280 PASS, 0 FAIL** (suite at
bench-6.17.0-2026-12-21/, run log inside). Baseline
6.16.0: 1227. Deltas, each named in its file's
header:

- CatalogueBench — the two count pins read 126
  (the catalogue change itself; the URL-for-URL hold
  against the survey stands).
- RegistryBench — the same two pins read 126.
- FaceliftBench §6 — the 6.17.0 identity (drawer
  label, airport_lounge_58).
- VideoLayerBench §2 — the syncfm58 origin.
- SourcesBench (NEW, 53 pins) — the catalogue at
  exactly 126; each of the 44 present exactly once,
  under its own section, the sections read out of
  the shipped Scout.java itself; §11 and §12 at
  eight each; every row under a defined section;
  no sports among the added; §7 as it stood.

## Changed files

In the tree (6160 → 6170, the whole list):

- `Scout.java` — the 44 catalogue rows, the 6.17
  class note, the CATALOGUE note (126 feeds).
- `SetupDrawer.java` — one line: the build label.
- `VideoLayer.java` — one line: the ORIGIN.
- `PlaybackService.java` — one line: the cache name
  (airport_lounge_58.mp3).

Outside the tree, each with its reason:
SCOUT-SOURCES.md (the survey extension above — the
benches' URL-for-URL hold requires it);
apk/manual/build_syncfm6170.py (the build script);
the bench suite at bench-6.17.0-2026-12-21/. The
6160 tree was never edited.

## Deliverable

- APK: apk/builds/sync-fm-6.17.0.apk —
  **71,311,281 bytes**, md5
  **af4af928d737305d2404c9c43af85807**.
- Badging read back from the built APK: package
  `ca.mrnight.syncfm58`, versionCode 51,
  versionName 6.17.0, label "sync fm 6.17.0".
- Signature verified (signer SHA-256
  `497a1704…7dd`, the line's standing signer).
- `assets/embedded-keys.txt` present at 142 bytes
  (presence/size only — never opened, copied, or
  printed).

Ben's phone remains the acceptance: the drawer's
build line reading 6.17.0 · THE NEW SOURCES, and a
dark-niche topic (or a local one) sweeping stories
the station could not reach yesterday.
