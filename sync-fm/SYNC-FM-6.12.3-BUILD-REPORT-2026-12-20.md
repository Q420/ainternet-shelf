# sync fm 6.12.3 — OWN ORIGIN — build report (2026-12-20)

Built to SYNC-FM-6.12.3-OWN-ORIGIN-SCOPE-2026-12-20,
Ben's tap of 2026-12-20 01:55 ("Tap. and see if it
works."), on the 6.12.2 base: the tree was copied to
syncfm-6123, never edited in place. One change rode:
the player stops claiming to be YouTube and identifies
as the app itself. Nothing else rode. The phone proof
is Ben's, and it has not happened yet at the time of
this report.

## The APK

- `apk/builds/sync-fm-6.12.3.apk` — 71,294,897
  bytes, md5 `27f9c84305b5a80d2ed7d73b5cc7f9ce`,
  package `ca.mrnight.syncfm50`, versionCode 43,
  versionName 6.12.3, launcher label "sync fm
  6.12.3" (aapt2 badging verified on the finished
  APK).
- Signer SHA-256
  `497a1704232fe11a85c0963a85bbb2082e806d6f83ec0aa0d26fd1bf10cf97dd`
  — the established signer, verified against the
  finished APK.
- Keys aboard as `assets/embedded-keys.txt` at 142
  bytes (extracted from the finished APK and
  measured — size only, never opened).
- Note: the byte total equals 6.12.2's exactly.
  The md5 differs, the badging reads 6.12.3 /
  syncfm50, and the dex carries the new load
  (below). The equality is coincidence in the
  payload-dominated sum, not a stale file.

## The load as built

- Exactly four source files differ from the 6.12.2
  tree (tree diff): VideoLayer.java and
  MainActivity.java (the change), SetupDrawer.java
  (the build line only) and PlaybackService.java
  (the hold-music cache name only). The face asset
  is byte-identical to 6.12.2's — md5
  `8e743505c4903741f04fe1529033b3c9`, verified in
  the tree and again extracted from the finished
  APK.
- **VideoLayer** now carries two things: `ORIGIN`
  — `https://ca.mrnight.syncfm50/`, this build's
  own package name as an https origin — and
  `playerPage(id)`, a minimal full-viewport page
  (margin 0, black background) whose whole body is
  the standard embed iframe at
  `https://www.youtube.com/embed/<id>?autoplay=1&playsinline=1&rel=0`
  with `allow="autoplay; encrypted-media;
  picture-in-picture"` and `allowfullscreen`. The
  seating math (`seat`) stands as 6.12.2 built it.
- **The host's load** (`MainActivity.playVideoInCircle`)
  is now
  `videoWeb.loadDataWithBaseURL(VideoLayer.ORIGIN,
  VideoLayer.playerPage(id), "text/html", "UTF-8",
  null)` — the player page stands under the app's
  own origin, so the iframe's referer is the app
  itself. The stop-the-station-first rule, the
  seating, the round clip, STOP VIDEO, and the
  fullscreen chrome client stand as 6.12.2 built
  them.
- **Removed whole:** `VideoLayer.REFERER` (the
  `https://www.youtube.com/` constant),
  `loadHeaders()`, and the nocookie `embedUrl` —
  and with them the top-level
  `loadUrl(embedUrl, headers)` load. Verified in
  the finished APK's dex: `loadDataWithBaseURL`,
  the origin string and the plain
  `youtube.com/embed/` address are carried; the
  `Referer` string is absent. (The one nocookie
  string remaining in the dex is VideoLink's input
  parser recognising pasted nocookie links —
  unchanged since 6.12, not part of the load.)

## Benches — 1002 PASS / 0 FAIL

The 6.12.2 suite (999) carried into
`bench-6.12.3-2026-12-20/`, identity pins updated
under a named header (FaceliftBench §6 — "SF
6.12.3 · OWN ORIGIN", the 6.12.3 pair,
airport_lounge_50). 999 − 7 retired + 10 new =
1002. Negative control: the reworked
VideoLayerBench does not compile against the
6.12.2 VideoLayer (the ORIGIN and playerPage
symbols are absent there) — the new pins bite.

Retired BY NAME:

- VideoLayerBench §1: "the embed address stands
  whole for the proof's video"; "the embed address
  takes any ID" (embedUrl removed whole).
- VideoLayerBench §2: "the referer is YouTube's
  own origin"; "the load headers carry exactly the
  one referer"; "each loadHeaders call hands a
  fresh map"; "the host loads the layer with the
  address and the headers together" (REFERER and
  loadHeaders removed whole).
- VideoLayerBench §6: "the base-origin load is
  out of the host" (the base-origin load is back
  in 6.12.3 — as the layer's own, under the app's
  origin; the face's plain load stands pinned by
  "the face loads plain again").
- FixesBench §5: "referer: the base-origin load
  is out of the host (6.12.2 — the video layer
  carries the referer itself)" — re-aimed, below.

New pins:

- VideoLayerBench §1 (the player page): the iframe
  at the plain embed address for the proof's
  video; takes any ID; the standard allow list and
  allowfullscreen; the page fills its viewport;
  the nocookie host is gone from the player page.
- VideoLayerBench §2 (the origin and the load):
  the origin is this build's package origin; the
  origin does not claim to be YouTube; the host
  loads the layer's page under the origin; the
  header map is gone from the host; the referer
  constant, the header builder and the nocookie
  address builder are gone from VideoLayer itself
  (reflection).
- FixesBench §5 (re-aimed): "referer: the host's
  one base-origin load is the video layer's, under
  the app's own origin (6.12.3)" — the host carries
  exactly one loadDataWithBaseURL call and it
  takes VideoLayer.ORIGIN.
- VideoBench §3 (re-aimed, not retired): "the stop
  precedes the layer's load" now targets
  VideoLayer.playerPage.

## Deviations from the paper

None. The change is confined exactly where the
paper confines it; no cookies, user-agent or other
WebView settings were touched. If 152-4 survives
an honest identity on Ben's phone, the next
suspect, per the paper, is named here rather than
pre-built: the WebView's cookie handling for the
embed's own requests (third-party cookies stand
off in the layer as shipped) — a new scope would
take it on that evidence, not before.

## Shelf

- Shelved to Q420/ainternet-shelf under `sync-fm/`:
  this report and `build_syncfm6123.py` — commit
  hashes in the handoff to Remmy.
