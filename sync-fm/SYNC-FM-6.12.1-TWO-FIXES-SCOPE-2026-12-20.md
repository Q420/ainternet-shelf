# sync fm 6.12.1 — TWO FIXES scope (2026-12-20, 00:55)

Ben's order, his words: "Alright scope that with
the previous thing and let's apply it" — the video
embed fix and the toggle veto, one build, on the
6.12.0 base. Nothing else rides.

## Fix 1 — the toggle veto (three states)

Ben's report (00:51): "The toggles aren't making
that topic not come up." Convicted in the 6.12 code:
`PlaybackService.refreshRotation()` computes the
discover pool as every registered strand whose box
stands OFF — so a topic switched off is enrolled in
discovery and surfaces at the blend rate. (LISTS,
TO-DO, logged 00:53 at Ben's order.)

The fix:
- The topics store records each topic's box state
  as one of THREE facts: **picked** (on),
  **untouched** (never switched — discover may draw
  from these), or **vetoed** (switched off by Ben's
  hand — excluded everywhere).
- A vetoed topic is excluded from the rotation, the
  discover pool, and every production target. The
  discover pool is computed as registered strands
  that are neither picked nor vetoed.
- Setting a veto **drops the topic's standing
  blocks** (picks and discover alike) at the moment
  it is set, so nothing already produced leaks
  through a side door.
- Switching a vetoed topic back on clears the veto;
  it stands as a pick again and its block refills
  by ordinary production.
- Migration, stated plainly: under the old two-state
  store, his registered topics all began ON at seed,
  so a registered topic standing OFF when this
  build first runs got there by his hand and is
  read as VETOED. Catalogue strands never registered
  as his topics are untouched by definition. No
  topic changes state silently beyond this reading.

## Fix 2 — the video embed's referer

Ben's phone proof of 6.12 (screenshot, 00:53): the
player seated in the ring and took his pasted ID,
but YouTube served its error card ("…configuration
error", "Watch on YouTube") and the video did not
play. The wording matches player error 153 — the
refusal served when an embed's page carries no
valid referer; the face loads from a local file
origin, which is exactly that case.

The fix:
- The face is loaded with an **https base origin**
  (`loadDataWithBaseURL`, base
  `https://www.youtube.com/`), so the embed's
  requests carry a proper referer. The face asset is
  self-contained (no relative or external loads —
  proven in the template work), so the base change
  touches the load, not the page.
- Nothing else about the video state changes: the
  seam, the card, the stop discipline, and the
  tap-to-stop behaviour stand as 6.12 built them.

## Proof protocol (this build, before Ben's phone)

The embed fix is proven in the **WasmDroid room
first**: the fixed build is installed in the guest,
a video is played in the circle, and the playing
picture is the evidence. The guest cannot judge
speech; a WebView embed is a picture, and pictures
it can judge. Only a room-proven embed is handed to
Ben for the phone proof. The veto fix is proven by
benches (below) and by Ben's own toggling on the
phone.

## Identity and delivery

New package `ca.mrnight.syncfm48`, versionName
6.12.1, versionCode 41, drawer label "SF 6.12.1 ·
TWO FIXES". Fresh full app; attachment labelled
exactly `sync-fm-6.12.1.apk`. Keys aboard as usual
(Ben-only build). Engine otherwise 6.12.0's, byte
for byte outside the two fixes. Benches: the 918
carried, plus pins — for the veto: the three-state
store, pool computation excluding vetoes, the block
drop on veto, veto persistence across restart,
un-veto restoring pick status, the migration
reading; for the referer: the face load call
carrying the https base, and the video state's
wiring unchanged outside it.

## Acceptance

1. Room: a YouTube video visibly playing inside the
   circle in the guest (Remmy runs this and reports
   the picture before the APK is handed over).
2. Phone: Ben pastes a link, the video plays in the
   ring with its own sound; STOP VIDEO returns the
   dude; the station speaks as before.
3. Phone: Ben switches a topic OFF; it does not
   come up — not as a pick, not as discovery — at
   any blend; switching it back on restores it.

## The trade (§1.6)

Displaces: the Technical Breakdown new edition
(again). Content sources wait behind these fixes,
by Ben's ordering tonight: the circle and the
toggles are made true first.

## Governing record

SYNC-FM-LISTS.md TO-DO (both fix entries, logged
2026-12-20 00:53); the 6.12 scope and build report
as the base build's record; PROGRAMME-DESIGN-NOTES-
2026-12-19.md §3 (the blend) and §5 (the fixed
dial).
