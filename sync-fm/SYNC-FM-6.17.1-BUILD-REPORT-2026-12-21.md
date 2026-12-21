# SYNC FM 6.17.1 · SPORTS REMOVED — BUILD REPORT

Built 2026-12-21 by the builder, on Remmy's dispatch.
Authority: Ben's tap of 2026-12-21 11:26 ("Remove the
sports section — small correction build"), given after
the 6.17.0 build found §7 Sports standing in the
catalogue and Remmy surfaced it. Ben's standing ruling:
no sports at any hour; sports are not among his
interests. This build removes the sports section and
nothing else.

## The fault

Scout's catalogue carried "// §7 · Sports (the
2026-12-18 extension)" — seven feeds (Yahoo Sports,
The Guardian Sport, CBC Sports, ESPN, BBC Sport, CBS
Sports, Sky Sports) carried in by the 3.6 extension
and standing ever since. DISCOVER sweeps the untouched
catalogue, so the section was a live door: it is where
the cricket story came through. 6.17's scope was
add-only and forbade touching it there; its report
named it, and Ben's tap is the removal.

## The fix

In the 6171 tree (copied whole from 6170, which was
never edited):

- `Scout.java` — the §7 block is removed whole: the
  section header comment and all seven rows. The
  catalogue goes 126 → 119 feeds. A dated 6.17.1
  paragraph joins the class note recording the
  removal, and the CATALOGUE field note now reads
  119 feeds.
- `SCOUT-SOURCES.md` (outside the tree) — the same
  seven rows and the §7 block leave the survey, so
  survey and catalogue still agree exactly: verified
  by direct set comparison during the build (survey
  ranked span 119 URLs = catalogue 119 URLs, neither
  side holding one the other lacks). A dated line
  stands where §7 stood, recording the removal and
  the ruling, so the numbering gap explains itself.
- Identity, as the line requires: `SetupDrawer.java`
  one line (the drawer label "SF 6.17.1 · SPORTS
  REMOVED · BUILD 6.17.1 · VERSION 6.17.1"),
  `VideoLayer.java` one line (ORIGIN
  https://ca.mrnight.syncfm59/), `PlaybackService.java`
  one line (the cache name airport_lounge_59.mp3).

**No renumbering.** Every other section keeps its
number and its rows — §8 stands as §8 over the gap.
Verified before deciding, as the brief required: the
catalogue's section numbers live only in its comment
headings (SourcesBench parses them out of the shipped
source; no app machinery counts or indexes sections),
so a missing §7 breaks nothing, and RegistryBench's
positional pin on general's §4 block stands unmoved
(the removed rows stood after it).

**No other sports feed hides anywhere.** The whole
6171 tree was swept for sports names and URLs (sport,
espn, the seven URLs): no sports-named feed exists
outside the removed §7. The only "sport" strings left
in the tree are prose — Scout.java's own historical
notes (the 3.6 note records what the 2026-12-18
extension surveyed, sports among it; that history
stands) and this build's removal notes.

## Benches

**1281 PASS, 0 FAIL** (6.17.0 baseline 1280; suite at
`bench-6.17.1-2026-12-21/`, the run log inside).
Deltas, each named in its file's header:

- CatalogueBench + RegistryBench: count pins read
  119 (the catalogue and the survey's ranked
  sections) — the removal itself; the URL-for-URL
  hold stands at 119 = 119.
- FaceliftBench §6 (reworked): the 6.17.1 identity —
  the drawer's SPORTS REMOVED line and pair,
  airport_lounge_59.
- VideoLayerBench §2 (reworked): the ORIGIN pin is
  the syncfm59 origin.
- SourcesBench (reworked): the count reads 119; the
  defined sections read eleven; and the sports pins
  stand in their strong form at last — **the seven
  §7 URLs are absent, no sports section stands, and
  no catalogue row carries a sports marker in name
  or URL** (the 44-feed pins stand as 6.17 left
  them). Net +1 pin over 6.17 (two weak-form pins
  became three strong-form ones). This is the pin
  that would have caught §7's presence.

## Deliverable

- APK: `apk/builds/sync-fm-6.17.1.apk` —
  **71,311,281 bytes**, md5
  **`d09286af0a9ffe2d0117729d9c1fe4e9`**.
- Badging read back from the built APK: package
  `ca.mrnight.syncfm59`, versionCode 52, versionName
  6.17.1, label "sync fm 6.17.1". Signature verified
  (signer SHA-256 `497a1704…7dd`, the standing
  keystore).
- `assets/embedded-keys.txt` present at 142 bytes
  (presence/size only — never opened, copied, or
  printed).

## Changed files (6170 → 6171, the whole list)

- `Scout.java` — the §7 removal, the 6.17.1 class
  note, the CATALOGUE note's count
- `SetupDrawer.java` — one line: the build label
- `VideoLayer.java` — one line: the ORIGIN
- `PlaybackService.java` — one line: the cache name
- `SCOUT-SOURCES.md` (outside the tree) — the §7
  block out, the dated removal line in its place

Ben's phone remains the acceptance: the drawer's
build line reading 6.17.1 · SPORTS REMOVED, and a
DISCOVER sweep that can no longer land on a sports
story, because there are none left to land on.
