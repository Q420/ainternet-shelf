# sync fm 6.12 — VIDEO IN THE CIRCLE proof scope (2026-12-20, 00:43)

Ben's order, his words: "Let's get any YouTube video
playing first in the circle once we can establish
that we can work on incorporating a direct link from
the script into that circle."

A proof, sized like a proof. One question: **can a
YouTube video play inside the circle, on Ben's
phone?** Everything else about YouTube — Scout
choosing videos, the schedule's slots, transcripts,
the presenter's interjections — is later work that
this proof either earns or kills.

## What is built

On the 6.11 template-proof base (package line
continues; engine untouched):

1. **The circle becomes a player.** The face page
   gains a video state: a YouTube embed (IFrame
   player) seated in the dial's inner disc, cropped
   round by the ring — the dial's fixed size is the
   viewport (Ben's ruling, design notes §5). While a
   video plays, the dude stands down; the ring, the
   slider, and the rest of the face stay exactly as
   they are.
2. **The link is the seam.** SETUP gains a small
   YOUTUBE TEST card: a field for a YouTube link or
   video ID, and a PLAY IN CIRCLE button. Pasting a
   link and tapping play is the manual form of the
   script-to-circle link this proof exists to
   establish — the same seam the engine will use
   later, exercised by hand first.
3. **STOP VIDEO** (same card, and tapping the video
   state returns too) ends the embed, and the dude
   is back in his circle. Nothing of the video
   outlives the stop.

## What is NOT in this build

- No Scout choosing, no schedule slots, no
  transcripts, no interjections (design notes §11
  stands as the design; this proof precedes it).
- No Google sign-in (parked by Ben's earlier lean).
- No mixing: the video plays while the station is
  stopped. Engine audio and video audio together is
  segment machinery, and it is not proven or built
  here. If the station is playing when PLAY IN
  CIRCLE is tapped, the tap first stops the station
  (full stop, the power law), then plays the video.
- The radio face and engine are otherwise the
  6.11.0 build, unchanged.

## Identity and delivery

New package `ca.mrnight.syncfm47`, versionName
6.12.0, versionCode 40, drawer label "SF 6.12 ·
VIDEO PROOF". Fresh full app; attachment labelled
exactly `sync-fm-6.12.0.apk`. Keys aboard as usual
(Ben-only build). Benches: the 870 of 6.11 carried,
plus pins for the video state (embed present in the
shipped asset, the link field and PLAY IN CIRCLE /
STOP VIDEO wiring on both sides of the bridge, the
station-stop-before-video rule).

## Acceptance (Ben's phone, Ben's eyes)

1. Open SETUP, paste any YouTube link, tap PLAY IN
   CIRCLE.
2. The video plays INSIDE the ring — picture and
   the video's own sound — cropped by the circle.
3. STOP VIDEO: the video is gone, the dude is back,
   and the station starts and speaks as before.

## The trade (§1.6)

Displaces: the Technical Breakdown new edition
(again). Reddit channels and the interjection
machine wait behind this proof, by Ben's ordering
tonight: video in the circle first, the script's
link second, the rest after.

## Governing record

PROGRAMME-DESIGN-NOTES-2026-12-19.md §§5, 11 (fixed
dial; the presenter-interaction design this proof
precedes); the YouTube-as-source proposal
(SYNC-FM-LISTS.md PROPOSALS, 2026-12-19); the 6.11
template proof report (SYNC-FM-6.11-BUILD-REPORT-
2026-12-20.md) as the base build's record.
