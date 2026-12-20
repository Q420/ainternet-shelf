# sync fm 6.12.2 — THE VIDEO LAYER scope (2026-12-20, 01:32)

Ben's word: "That's fine proceed." One fix, on the
6.12.1 base: the video leaves the page and gets its
own native layer. Nothing else rides.

## Why (the evidence, in order)

- 6.12 phone proof: the embed inside the face page
  drew YouTube's configuration error (the 153
  family — no valid referer from a local page).
- 6.12.1 gave the face an https base origin. The
  153 died; every video — Ben's picks and Big Buck
  Bunny (aqz-KE-bpKQ, embedding allowed by its
  owner) — now returns "Video unavailable" (phone
  verdict, 2026-12-20 01:26).
- Conclusion the evidence supports: an embed seated
  inside a locally-loaded page is not a player
  YouTube will serve, base address or not. The
  player needs to BE a page at a real address, not
  live inside one that isn't.

## What is built

1. **A native video layer.** A second WebView,
   owned by the native side, seated over the dial's
   inner disc and clipped round by the native side.
   The page measures its own disc (position and
   size, reported over the bridge whenever the
   layout settles); the native side seats the layer
   on that measure. The dial's fixed size is
   untouched; the ring stands around the layer as it
   stood around the in-page disc.
2. **Loaded straight from the real address.** PLAY
   loads the layer directly with the embed URL —
   `https://www.youtube-nocookie.com/embed/<id>`
   with autoplay/playsinline/rel — as a top-level
   navigation carrying an explicit Referer header
   (`https://www.youtube.com/`). No local page
   stands between YouTube and the player.
3. **The seam is unchanged.** Card 05, the link
   field, and VideoLink's parsing stand as built
   (6.12, carried through 6.12.1). The rule stands:
   if the station is playing, PLAY first stops her
   whole, then loads the video. STOP VIDEO unloads
   the layer (blanked and hidden, its load stopped)
   and the dude is back in his circle. Nothing of
   the video outlives the stop; closing the app
   tears the layer down with everything else.
4. **The player's own controls work in this
   route** — the layer is the player, so its taps
   are the player's (pause, seek, fullscreen as
   YouTube offers them). The 6.12 tap-sheet and its
   any-tap-stops compromise retire with the in-page
   embed. Stopping is the card's STOP VIDEO button.
   Named plainly so the phone test expects it.

## What is removed (fix by removing)

- The in-page video state from 6.12 — its markup,
  style, and script — is removed whole. The face
  page gains exactly one thing: the disc-measure
  report in its script. Masked diff against the
  6.12.1 asset must show the video regions GONE and
  nothing else changed outside the script block.
- The 6.12.1 base-origin face load
  (loadDataWithBaseURL) is removed with it — its
  only purpose was the in-page embed. The face
  returns to its plain asset load.

## What is NOT in this build

- No Scout choosing, no schedule slots, no
  transcripts, no interjections, no sign-in, no
  mixing — the segment programme stands as designed
  (notes §11) and still waits behind a proven
  player.
- The fallback, named and NOT built: if a top-level
  embed load in a native layer is still refused,
  the remaining route is a player page hosted at a
  real domain. That is a different scope, taken only
  on this build's phone evidence.

## Identity and delivery

New package `ca.mrnight.syncfm49`, versionName
6.12.2, versionCode 42, drawer label "SF 6.12.2 ·
VIDEO LAYER". Fresh full app; attachment labelled
exactly `sync-fm-6.12.2.apk`. Keys aboard as usual
(Ben-only build). Benches: the 979 carried — with
the 6.12 in-page video pins retired BY NAME where
the mechanism they pinned no longer exists — plus a
VideoLayerBench: embed URL construction, the
Referer header on the load call, the disc-measure
report and the seating/clip math, the show/stop
lifecycle (stop blanks and hides the layer), the
stop-the-station-first rule at the new seam, and
the face asset's masked diff as specified above.

## Acceptance (Ben's phone — the room step is dropped)

The room could not hold the last build (crashes,
Ben's report, 2026-12-20 01:18; the attempt was
called by Ben). This proof goes straight to the
judge that has never lied: Ben's phone.

1. SETUP card 05: paste Big Buck Bunny
   (youtube.com/watch?v=aqz-KE-bpKQ) — it plays
   INSIDE the ring, picture and its own sound, its
   own controls answering.
2. Paste a video of Ben's choosing — same.
3. STOP VIDEO: the layer is gone, the dude is
   back, and the station starts and speaks as
   before.

## The trade (§1.6)

Displaces nothing owed: the Technical Breakdown new
edition was delivered tonight. Content sources wait
behind this proof, by Ben's standing order: a
proven player first, then the script's link, then
the rest.

## Governing record

SYNC-FM-LISTS.md TO-DO (the embed fix entry with
both phone verdicts); the 6.12 and 6.12.1 scopes
and build reports; PROGRAMME-DESIGN-NOTES-
2026-12-19.md §5 (the fixed dial) and §11 (the
segment design this proof still precedes).
