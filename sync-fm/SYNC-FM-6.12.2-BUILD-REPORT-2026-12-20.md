# sync fm 6.12.2 — THE VIDEO LAYER — build report (2026-12-20)

Built to SYNC-FM-6.12.2-VIDEO-LAYER-SCOPE-2026-12-20
(shelved at Q420/ainternet-shelf `sync-fm/`, commit
41fe494d), Ben's tapped scope of 2026-12-20 01:36,
on the 6.12.1 base: the tree was copied to
syncfm-6122, never edited in place. One fix rode:
the video leaves the page and gets its own native
layer. Nothing else rode. The room step is dropped
per the paper — the phone proof is Ben's, and it
has not happened yet at the time of this report.

## The APK

- `apk/builds/sync-fm-6.12.2.apk` — 71,294,897
  bytes, md5 `ed1a1c20d237bc8d4d1a8f0f582b7ebe`,
  package `ca.mrnight.syncfm49`, versionCode 42,
  versionName 6.12.2, launcher label "sync fm
  6.12.2" (aapt2 badging verified on the finished
  APK).
- Signer SHA-256
  `497a1704232fe11a85c0963a85bbb2082e806d6f83ec0aa0d26fd1bf10cf97dd`
  — the established signer, verified against the
  finished APK.
- Keys aboard as `assets/embedded-keys.txt` at 142
  bytes (extracted from the finished APK and
  measured — size only, never opened).
- Note: the byte total equals 6.12.1's exactly.
  The md5 differs, the badging reads 6.12.2 /
  syncfm49, the extracted face asset is the new
  one (below), and the dex carries the new code
  (VideoLayer, discRect, the nocookie embed host —
  string-verified in the finished APK). The
  equality is coincidence in the payload-dominated
  sum, not a stale file.

## Benches — 999 PASS / 0 FAIL

The 6.12.1 suite (979) carried into
`bench-6.12.2-2026-12-20/`, identity pins updated
under named headers (FaceliftBench §6 — "SF 6.12.2
· VIDEO LAYER", the 6.12.2 pair,
airport_lounge_49; header notes, no reworks, on
FreshStartBench and BridgeBench §1), then:

- **VideoBench (REWORKED, 48 → 30).** The link
  cases (16) and the card (6) stand untouched; the
  seam's pins are re-aimed at the layer's load.
  Retired by name — the pins that pinned the
  in-page mechanism: the five §1 seat pins ("the
  video layer stands in the shipped asset", "the
  layer is a fixed circle, cropped round", "the
  embed frame stands inside the layer", "the tap
  sheet stands over the frame", "the layer stands
  beside the centre button, inside the dial"); §2's
  masked-diff pin ("the shipped face is the 6.11
  asset outside the script block and the video
  regions" — superseded by VideoLayerBench §7);
  §4's nine in-page pins ("FaceBridge declares the
  video tap's return", "the asset's tap calls
  bridge.stopVideo", "the asset defines the
  videoState push", "the host sends the videoState
  push", "the embed is the nocookie player,
  autoplay inlined", "the stop unloads the embed
  whole (about:blank)", "the dude stands down
  while the video shows", "DOM storage stands
  enabled for the embed", "media plays without a
  WebView gesture" — the last four re-aimed at the
  host/layer in VideoLayerBench); §5's "the push
  carries the video state into the page". The
  three path checks for the asset, the 6.11 asset
  and the bridge retired with them (those reads
  are VideoLayerBench's now). One pin added: the
  no-measure refusal.
- **FixesBench (REWORKED §5, 61 → 58).** Retired
  by name: "referer: the face loads through
  loadDataWithBaseURL", "referer: the base is
  https://www.youtube.com/", "referer: the video
  push stands (the wiring outside the load is
  6.12's)", "referer: the bridge's stopVideo
  stands". Added: the removal pin (no
  loadDataWithBaseURL call stands in the host).
  The registration and settings pins stand; Fix
  1's pins are untouched — the veto is 6.12.1's,
  carried whole.
- **VideoLayerBench (NEW, 41).** §1 the embed
  address (embedUrl, whole-string, two IDs); §2
  the Referer (the constant, the one-entry fresh
  header map, the host's load call carrying
  address + headers); §3 the disc report (the
  asset's bridge.discRect call, the standing 216
  centred in the dial container's rect, the
  settle/resize/orientation calls; the bridge's
  discRect landing on the host); §4 the seating
  and clip (seat's math on three known measures,
  the face's scale with the density behind it,
  the margins, the oval outline + clip, the
  layer's three settings); §5 the lifecycle
  (created GONE, added before the drawer, shown
  on play; on stop — load stopped, blanked,
  hidden; GONE standing twice); §6 the removals
  (no videoLayer / videoFrame / markers /
  videoState in the asset, no videoState push or
  loadDataWithBaseURL call in the host, no
  stopVideo on the bridge, the face loading
  plain); §7 the masked diff (below).

999 = 979 − 18 (VideoBench) − 3 (FixesBench)
+ 41 (VideoLayerBench). The full output stands
in the bench tree as `bench-output-6.12.2.txt`.

## The masked diff

The shipped face asset is the 6.12.1 asset byte
for byte outside the script block (masked whole,
as ever) — with the 6.12 video regions stripped
from the 6.12.1 side, where they stood, and
nothing to strip on this side, where they are
gone. Inside the script, the diff is exactly (a)
the removed video wiring (the video refs,
showVideo/hideVideo, the tap's bridge call, the
videoState push handler) and (b) the added
disc-measure report — nothing else. Re-run
against the face asset extracted from the
finished APK (byte-identical to the tree asset,
md5 `8e743505c4903741f04fe1529033b3c9`): identical
again. The face generator is
`apk/manual/make_face_6122.py`, in the tree.

## The layer as built

- **The seat.** The face page measures its own
  dial container (`dialSvg.parentElement`'s
  bounding rect) and reports the disc's standing
  seat — the centred 216 CSS-px square the
  in-page layer held through 6.12.1 — over the
  new `FaceBridge.discRect(x, y, w, h)` (CSS px,
  viewport-relative), at settle (init, next
  frame, +350 ms) and on resize/orientation
  change. The host keeps the last measure and
  seats the layer on it: CSS → physical px at
  the face WebView's own scale (the display
  density stands behind a scale that has not
  settled), as the layer's size and margins in
  the root the face fills (`VideoLayer.seat`).
- **The clip.** A ViewOutlineProvider oval over
  the layer's own bounds with
  `setClipToOutline(true)` — the picture stands
  cropped round in the disc, and the ring stands
  around it as it stood around the in-page disc.
  The dial's fixed size is untouched.
- **The load.** PLAY (card 05, VideoLink parsing
  unchanged) stops a running station whole first
  — the standing rule — then seats the layer,
  shows it, and loads it directly:
  `loadUrl(VideoLayer.embedUrl(id),
  VideoLayer.loadHeaders())` — the nocookie
  /embed/ address as a top-level navigation
  carrying the one Referer header
  (`https://www.youtube.com/`). If no disc
  measure has reached the host when PLAY is
  pressed, the card shows a plain refusal and
  nothing loads.
- **The stop.** STOP VIDEO (the card's button —
  the only stop in this route) stops the layer's
  load, loads `about:blank`, and hides the layer
  (GONE — a hidden layer takes no touches; a
  shown layer's touches are the player's own).
  Nothing of the video outlives the stop; the
  layer is a child view, so closing the app tears
  it down with everything else.
- **Z-order.** The layer is added to the root
  before the SETUP drawer is constructed, so the
  drawer's overlay stands over the layer as it
  stands over the face — the card that starts and
  stops the video is never under it.
- **Settings.** The layer's WebView carries
  exactly the embed's three: JavaScript on,
  domStorage on, mediaPlaybackRequiresUserGesture
  false. The face's own settings stand as 6.12
  set them (named in the host's comment; the page
  is out of the video and they cost it nothing).
- **Removed whole.** The in-page video state
  (asset style, markup, and script wiring), the
  host's videoState push (pushVideo, videoId's
  change-tracking twin), FaceBridge.stopVideo,
  and Fix 2's base-origin face load with its
  fallback — loadFace() is the plain asset
  loadUrl again.

## Deviations from the paper — by name

1. **A WebChromeClient stands on the layer** (the
  paper names the player's controls — "pause,
  seek, fullscreen as YouTube offers them" — and
  the brief named the layer's three settings but
  no chrome). The chrome does exactly one thing:
  the player's fullscreen. Its custom view stands
  over the whole root while it lasts; Back leaves
  it (ahead of the drawer's own Back), STOP VIDEO
  leaves it first, and hiding answers the
  callback with nothing left standing. No other
  chrome surface is implemented.
2. **The disc the page reports is the standing
  216 seat, measured from the dial container** —
  the paper says the page measures "its own
  disc"; the template carries no disc element of
  its own to measure (the in-page layer was a
  fixed 216px circle centred in the container),
  so the script measures the container and
  centres the standing 216 in it — the same seat,
  to the pixel, that 6.12 put the embed in.
3. Nothing else: no Scout choosing, no slots, no
  transcripts, no interjections, no sign-in, no
  mixing. Four source files differ from the
  6.12.1 tree (MainActivity, FaceBridge,
  SetupDrawer — the build line only — and
  PlaybackService — the cache name only), one is
  new (VideoLayer), and the face asset differs as
  the masked diff specifies. The engine outside
  the video seam is 6.12.1's byte for byte.

## Files

- Tree: `apk/syncfm-6122/` · Build script:
  `apk/manual/build_syncfm6122.py` · Face
  generator: `apk/manual/make_face_6122.py` ·
  Benches: `bench-6.12.2-2026-12-20/` (output:
  `bench-output-6.12.2.txt`).
- Shelved to Q420/ainternet-shelf under `sync-fm/`:
  this report and build_syncfm6122.py — commit
  hashes in the handoff that carries this report.
