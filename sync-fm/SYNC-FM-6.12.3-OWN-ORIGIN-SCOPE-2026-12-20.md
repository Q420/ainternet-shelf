# sync fm 6.12.3 — OWN ORIGIN scope (2026-12-20, 01:55)

Ben's word: "Tap. and see if it works." One change
on the 6.12.2 base: the player stops claiming to be
YouTube and identifies as the app itself. Nothing
else rides.

## Why (the evidence, in order)

- 6.12 (embed inside the face page, no referer):
  YouTube's configuration error — error 153's
  family. No identity at all.
- 6.12.1 (face loaded under a youtube.com base)
  and 6.12.2 (native layer, top-level embed load
  carrying `Referer: https://www.youtube.com/`):
  every video, embeddable ones included, answered
  "This video is unavailable — Error code: 152 - 4"
  (Ben's screenshots, 2026-12-20 01:21 and 01:50;
  the 6.12.1 card's visible "- 4" fragment is the
  same code).
- Researched 2026-12-20, three independent sources
  in agreement (Start Debugging's 152/153 analysis;
  Cap-go's capacitor-youtube-player documentation;
  screentinker's Android PR #65, reproduced on a
  Pixel 10 / Android 16 and verified fixed): since
  ~August 2025 YouTube requires an embed to
  identify its embedder by its origin/referer. No
  identity = 153. An identity claiming to BE
  youtube.com = 152-4 (Cap-go, verbatim: "Do not
  use a youtube.com Referer: YouTube answers it
  with Error code: 152 - 4"). The verified fix in
  every source: the embedding page stands under a
  real third-party origin — the app's own — and
  the iframe points at the plain youtube.com/embed
  address.

## What is built

1. **The layer loads a player page under the
   app's own origin.** The native video layer
   (6.12.2, seating and clip proven on Ben's phone)
   now loads a minimal player page via
   `loadDataWithBaseURL` with base origin
   `https://ca.mrnight.syncfm50/` — this build's
   own package name as an https origin. The page's
   whole body is the standard embed iframe at
   `https://www.youtube.com/embed/<id>` with
   autoplay/playsinline/rel as before and
   allowfullscreen set. The iframe's referer is
   therefore the app's own origin: the player
   identifies as the app itself.
2. **The seam is unchanged.** Card 05, VideoLink,
   the stop-the-station-first rule, the seating,
   the round clip, the STOP VIDEO discipline, and
   the fullscreen chrome client stand as built in
   6.12.2. The player's own controls are the
   player's, as 6.12.2 established.

## What is removed (fix by removing)

- `VideoLayer.REFERER` and `loadHeaders()` — the
  youtube.com header — are removed whole. The
  top-level `loadUrl(embedUrl, headers)` load is
  replaced by the player-page load above. The
  nocookie host goes with it: the iframe uses the
  plain youtube.com embed address, the shape the
  sources verify.

## What is NOT in this build

- No cookies changes, no user-agent changes, no
  other WebView settings touched: the sources
  convict the identity, nothing else, and this
  build changes only what the evidence names. If
  152-4 survives an honest identity, the next
  suspect is named in the report — not pre-built.
- No Scout choosing, no schedule slots, no
  transcripts, no interjections — the segment
  programme still waits behind a proven player.

## Identity and delivery

New package `ca.mrnight.syncfm50`, versionName
6.12.3, versionCode 43, drawer label "SF 6.12.3 ·
OWN ORIGIN". Fresh full app; attachment labelled
exactly `sync-fm-6.12.3.apk`. Keys aboard as usual
(Ben-only build). Benches: the 999 carried — with
the VideoLayerBench pins that pinned the top-level
load and the Referer header retired BY NAME — plus
new pins: the origin constant is this build's
package origin and is not youtube.com; the player
page carries the iframe at youtube.com/embed/<id>
with its parameters; the layer's load is
loadDataWithBaseURL under that base; the header
map is gone.

## Acceptance (Ben's phone)

1. SETUP card 05: paste Big Buck Bunny
   (youtube.com/watch?v=aqz-KE-bpKQ) — it plays
   INSIDE the ring, picture and its own sound, its
   own controls answering.
2. Paste a video of Ben's choosing — same.
3. STOP VIDEO: the layer is gone, the dude is
   back, and the station starts and speaks as
   before.

## The trade (§1.6)

Displaces nothing owed. Content sources wait
behind this proof, by Ben's standing order.

## Governing record

SYNC-FM-LISTS.md TO-DO (the embed fix entry with
all three phone verdicts and the 152 research);
the 6.12, 6.12.1 and 6.12.2 scopes and build
reports; PROGRAMME-DESIGN-NOTES-2026-12-19.md §11.
