# sync fm 6.12 — VIDEO IN THE CIRCLE build report (2026-12-20)

Ben's order, his words (2026-12-20 00:43): "Let's get
any YouTube video playing first in the circle once we
can establish that we can work on incorporating a
direct link from the script into that circle." —
tapped as scoped 00:44 ("Build the 6.12 video proof
as scoped"). Governing paper:
SYNC-FM-6.12-VIDEO-PROOF-SCOPE-2026-12-20.md (shelved
at Q420/ainternet-shelf sync-fm/ commit 007fcdd9).

**Built: `sync-fm-6.12.0.apk` — package
`ca.mrnight.syncfm47`, versionCode 40, versionName
6.12.0, 71,290,801 bytes, md5
`fdf0b6fb28a5fe70d2f9dd913562771e`, signer SHA-256
`497a1704232fe11a85c0963a85bbb2082e806d6f83ec0aa0d26fd1bf10cf97dd`
(the established Slice 0 signer, verified against the
finished APK). Ben's keys aboard as
assets/embedded-keys.txt (142 bytes; presence and size
only, never opened). Benches: 918 PASS / 0 FAIL.**

The proof's one question — can a YouTube video play
inside the circle, on Ben's phone? — is now Ben's to
answer. Everything below is what was built to ask it.

## What shipped

**The circle is a player.** The face asset
(`assets/face.html`, generated from the 6.11 asset's
own generator pattern by `apk/manual/make_face_612.py`,
never hand-edited) gains exactly the paper's video
state, fenced by its markers (`/* 6.12 VIDEO … */` in
the style, `<!-- 6.12 VIDEO … -->` in the markup):

- `#videoLayer` — a fixed 216px circle seated at the
  dial's centre, `border-radius: 50%` +
  `overflow: hidden`, black, hidden until a video
  stands in it. The dial never resizes (Ben's ruling,
  design notes §5): at the template's 300px dial the
  ring's inner edge leaves ~219px, so the 216px disc
  sits inside the ring at both dial sizes.
- `#videoFrame` — the embed iframe, sized 384×216
  (the circle's diameter at the picture's own 16:9)
  and centred, so the round crop is filled by the
  picture, not by letterbox bars.
- `#videoTap` — a transparent sheet over the player
  that takes the video state's own tap (the paper's
  §3: "tapping the video state returns too").

While a video shows, the centre button is hidden —
the dude stands down — and comes back with the stop.

**The link is the seam.** SETUP gains a fifth card,
**05 · YOUTUBE TEST**, below Ben's four cards, which
stand untouched: a note in his copy idiom, a link
field (his field chrome), **PLAY IN CIRCLE** (primary)
and **STOP VIDEO**, and a plain status line. The seam
behind it:

- `VideoLink.parse` (new, pure text): a bare 11-char
  ID; watch URLs (desktop and mobile, extra
  parameters welcome); youtu.be short links; shorts
  URLs; embed URLs (youtube.com and
  youtube-nocookie.com). URL forms must actually be
  YouTube's. Anything else parses to null, and the
  card shows the plain refusal — "That link carries
  no YouTube video ID this card recognises — nothing
  played." — and does nothing else.
- `MainActivity.tryPlayVideo / playVideoInCircle`:
  the paper's no-mixing rule stands first — a station
  that stands running is stopped whole (the service's
  ACTION_STOP plus StationState.reset(), the native
  STOP's own discipline, exactly as the dude tap runs
  it) — then the `videoState` push seats the embed:
  `https://www.youtube-nocookie.com/embed/<id>?autoplay=1&playsinline=1&rel=0`.
- **STOP VIDEO** — the card's button
  (`MainActivity.stopVideo`) or the video state's own
  tap (`FaceBridge.stopVideo`, the bridge's one
  addition) — pushes the empty state; the page sets
  the frame's src to `about:blank` and hides the
  layer. The player unloads whole: nothing of the
  video outlives the stop.

**The bridge's final shape for video:**
page→native gains only `stopVideo()` (play is not the
page's to ask for — it starts at the drawer and
arrives as a push); native→page gains
`videoState(on, id)`, change-tracked on the host's
ticker like every other push.

**WebView settings added (named, per the brief):**
exactly two — `setDomStorageEnabled(true)` (the embed
page keeps its player state in DOM storage; without
it the player faults) and
`setMediaPlaybackRequiresUserGesture(false)` (the
play tap lands on the native drawer, not on the page,
so the embed's autoplay would otherwise be refused).
JavaScript was already enabled in 6.11. Nothing else
changed.

**The engine is untouched.** Scout → Producer →
Writer → Phonon carry over byte for byte from
syncfm-611 except the hold-music cache name
(airport_lounge_47.mp3, the line's per-build
pattern). The radio face is the 6.11.0 build's,
plus the video state above.

## Verification

- **Benches: 918 PASS / 0 FAIL** — the 6.11 suite
  (870) carried into `bench-6.12-2026-12-20/` with
  identity pins updated under named headers
  (FaceliftBench §6: SF 6.12 · VIDEO PROOF, the
  6.12.0 pair, the 47 cache name; BridgeBench §1
  reworked to mask the video state's two regions),
  plus **VideoBench (NEW, 48)**: the embed container
  and round crop in the shipped asset; the masked
  diff vs the 6.11 asset (script masked whole; the
  dude CSS, the dude SVG and the sheet footer NOT
  masked — byte-identical by construction); 16 link
  cases run against VideoLink itself (5 URL forms,
  extra parameters, stray spaces — and the refusals:
  plain text, empty, null, another site's page, a
  watch URL with no v, a short ID); the PLAY IN
  CIRCLE / STOP VIDEO wiring on both sides of the
  seam; and the stop-before-video rule pinned at the
  seam (the STOP command and the surface reset stand
  in `playVideoInCircle` before the push).
  VoiceFetchLive compiled, not run (spends network),
  as ever. Full record: `bench-output-6.12.txt` in
  the bench dir.
- **Masked diff, twice:** the tree asset vs the 6.11
  asset — identical outside the script block and the
  two video regions; then the face asset was
  extracted from the finished APK, found
  byte-identical to the tree asset, and the masked
  diff re-run against it — identical again.
- **The finished APK:** badging verified
  (ca.mrnight.syncfm47 / 40 / 6.12.0), signer
  verified (above), keys asset measured at 142 bytes
  inside the APK.

## Deviations from the paper — by name

1. **The video state's tap sheet takes every tap.**
   The paper's §3 wants tapping the video state to
   end it; a cross-origin iframe keeps its own taps,
   so a transparent sheet stands over the player to
   catch the tap for the bridge. The cost, named:
   the player's own chrome (its pause button, its
   seek bar) is not touchable in this proof — the
   video plays, and any tap stops it. For a proof
   whose question is "can it play in the circle",
   that is the honest trade; player-chrome
   interaction belongs to the segment machinery that
   follows.
2. **The video disc is 216px, inside the ring, not
   the ring's full inner width at the larger dial
   size.** One fixed size that fits both of the
   template's dial sizes (300px / 316px) without
   ever touching the ring — the fixed-dial ruling
   applied to the new element. The dude's 144px
   button is hidden while the video shows, so
   nothing of the face overlaps the picture.
3. Nothing else. No Scout choosing, no schedule
   slots, no transcripts, no interjections, no
   sign-in, no mixing — the paper's NOT list stands
   whole.

## Shelved

- This report: Q420/ainternet-shelf `sync-fm/`
  (commit in the handoff).
- The build script: shelved at
  `sync-fm/build_syncfm612.py` (commit in the
  handoff).
- The face generator `apk/manual/make_face_612.py`
  and the bench record ride in the tree, as 6.11's
  did.

Phone proof remains Ben's: paste a link in SETUP,
watch it play inside his ring, stop it, and hear the
station speak again.
