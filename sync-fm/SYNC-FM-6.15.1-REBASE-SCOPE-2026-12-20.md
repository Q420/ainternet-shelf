# SYNC FM 6.15.1 · THE PLAY ROAD, RE-BASED — SCOPE

Written by Remmy, 2026-12-20, on Ben's rulings of this
hour: his question (12:40) — "I'm wondering if we revert
it back to the version before this and apply the fixes
to that, as well as the fixes that this version
apparently had" — and his tap (12:41): "Re-base on 6.14,
and add the loading indicator too."

## Why this build exists

6.15.0 (the play road as first built) failed on Ben's
phone in ways its 1,148 passing benches never saw: the
pause tap was swallowed during the front wait, and the
setup drawer's conversion — which rebuilt the drawer's
underlying scaffolding to match the design — crushed
card 04's diagnostics into an unreadable one-letter
column. Ben's ruling: do not patch a tree whose
conversion changed things underneath. Go back to the
last phone-proven base and re-apply the work onto it.

## Governing sentences

The play road's own: **Wait at the beginning; never
wait in the middle again.**

And this build's: **Nothing from the 6.15.0 tree is
trusted. Every change is re-derived on the 6.14 base,
and the base's working machinery is never replaced —
only added to, or styled.**

## Base

`apk/syncfm-6140` (6.14.0 · THE REDUCTION, phone-proven
2026-12-20) copied whole to a new tree. The 6150 tree
is set aside as evidence: it may be read, but no file,
block, or scaffolding is carried over from it. The
6140 bench suite (1,083) is the baseline and must pass
whole; any baseline pin that has to change is named in
the report with its reason.

## In

1. **The front wait** (6.15 paper, item 1, re-applied):
   pressing play starts production, not speech; the
   speaker's door opens on a full chunk (programme) or
   a full block (free stream); production holds that
   lead for the whole broadcast.
2. **The bed stands down** (item 2): the bed covers the
   front wait and genuine dry spells only; no music
   between segments of a ready chunk; quick fade.
3. **A real pause, correct from the start** (item 3,
   with the 6.15.0 fault designed out): the dude tap
   while anything sounds — voice, bed, front wait —
   pauses; everything stands; a second tap resumes
   where it left off. No state of the face discards the
   tap. Stopping whole is the separate STOP button,
   never the tap. The face's words match its acts.
4. **Skip tells the truth** (item 4): cuts what is
   sounding; pressed during gather/render it marks the
   pending segment skipped; pressed while paused it
   never silently eats an unheard segment.
5. **The programme is the default, the toggle is on the
   face** (item 5): a fresh install wakes in programme
   mode; the big toggle switches live — the sounding
   segment finishes, then the mode changes. SETUP card
   06's switch retires.
6. **The dial stands down in programme mode** (item 6),
   honestly labelled a free-stream control.
7. **The face** is converted from Ben's approved Stage 0
   drawing (mockups/sync-fm-template-standalone.html):
   the mode toggle, the separate stop, the stood-down
   dial with its note, the loading state — mechanically,
   as before.
8. **The setup drawer: Ben's design as styling, not
   scaffolding.** His settled five-card file
   (mockups/sync-fm-setup-template.html) is applied to
   the 6140 drawer's EXISTING section machinery: same
   builders, same view construction, same layout
   parameters. What changes is what his file shows —
   colours, type, radii, card order and copy, card 06
   removed whole. Card 04's register and diagnostics
   keep their 6140 construction and layout exactly;
   their working rendering on his phone is part of
   this build's acceptance, not an assumption.
9. **The loading indicator** (Ben's addition, 12:41,
   from his 12:22 report: "there's no indicator saying
   if it's looking for stuff"). While the station
   works without speaking — the front wait in either
   mode, and dry spells after — the face says what the
   station is doing, in plain words, from the engine's
   real state: looking for stories, writing, rendering
   a voice, how much stands ready (slots of the chunk,
   stories of the block), waiting on a lane. The words
   are derived from state the engine already publishes
   or can publish truthfully; they move as the work
   moves; nothing is invented for comfort — a state the
   engine cannot name gets the plain general word.
   The indicator lives in the face's standing status
   line, the place the loading state already speaks.

## Not in

- The editorial build (broadcastability pass, Writer
  formatting skill, Scout's niche gate, bumper theme
  manners) — unchanged, waits its turn.
- A day programme. None exists; daytime programme
  hours rerun the overnight chunks. Writing one is a
  design sitting of its own, not this build.
- The produceChunk exception hazard named in the 6.15
  report (a chunk whose production throws could wait
  out its hour). The indicator will make such a stall
  VISIBLE; proofing production against it is separate
  work Ben has not ruled on. Named, not smuggled.
- The Source Shelf machinery; voice-change immediacy;
  the music track choice.

## Acceptance — in Ben's terms, on his phone

- Press play: the face tells you what the station is
  doing while it loads, the words changing as the work
  moves; then the chunk starts whole.
- Tap the dude over the opening music: it pauses. Tap
  again: it resumes, still loading or now playing.
- Tap mid-story: pause; again: resume where it left
  off. STOP stops, from its own button.
- Joins are breaths; no bed between segments.
- Flip the toggle mid-broadcast: the segment finishes,
  the mode changes.
- Open SETUP: five cards in his design, and card 04's
  diagnostics read clean, in full lines.
- A fresh install wakes in the programme.

## Delivery

Full fresh app: package ca.mrnight.syncfm55, version
6.15.1 (vc48), drawer label "SF 6.15.1 · THE PLAY ROAD ·
BUILD 6.15.1 · VERSION 6.15.1", attachment
sync-fm-6.15.1.apk, known gaps in the delivery message.

## The trade, named

The editorial build waits behind this one, as before.
The day programme and the production-proofing wait for
Ben's word. Nothing else live is displaced.
