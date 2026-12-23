# ALIGNMENT ANALYSIS — split-run audio vs Ben's ear (2026-12-23)

Ben's report after listening: (1) the writing was alright; (2) the volume dipped while Delia was talking and carried on; (3) by the end they were way out of sync; (4) there was a moment where it was perfectly synced and the back-and-forth was very natural. Ben's diagnosis: the anchor system — an anchor says a recorded piece should go somewhere, but not fine enough to say where within that where. Method: Whisper (base, local) transcript with word timestamps of duplex-poc-split-2026-12-23.mp3 (transcript-mix.json; overlapping speech garbles words, timings usable), per-event RMS levels from the mix waveform, against placement-2.tsv and PERFORMANCE-PAGE.txt.

## The natural moment — CONFIRMED, and located
0.0–~13 s: e1 William's telling (solo) → e2 Delia "And knows her name." (clean after, +0.15 s) → e3 William (clean after). Three clean turns, no overlaps, natural gaps; transcript segments 1–3 match placement within ~0.3 s. This is the only stretch where every relation is a plain `after` between full lines. It ends exactly where the first non-line anchor appears (the e4 under_ack chain).

## The dip — CONFIRMED as masking, not a fader move
No gain dip was applied to Delia: her solo lines measure −23.4 to −25.2 dB RMS, in the same range as William's solos (−20.7 to −26.2). What the waveform shows at 14.43 s: Delia's line e5 begins while William's line e3 still has ~3.5 s to run, both at full level (combined window −17.8 to −20.1 dB — louder, not quieter). She is not turned down; she is buried under a competing full-level voice, and it carries on: William's next line e6 starts at 16.74 while his own e3 runs to 17.90, so the collision zone stretches 14.4–17.9 s. Her line also audibly contains the spoken word "(beat)" (the playwright's round-bracket deviation, faithfully typeset as text).

## The end desync — CONFIRMED, mechanism in the placement table
Every `after` inherits its anchor. The typesetter chained two `after` relations to under_ack events instead of the host lines the turns actually follow:
- e5 placed after e4 (a 1.2 s ack ending 14.28) instead of after e3 (the line, ending 17.90): Delia starts 3.47 s before the conversational floor she answers.
- e15 placed after e14 (ack ending 44.38) instead of after e13 (ending 45.92): William starts 1.39 s before Delia's closing question ("Did he get off at Crewe?") finishes — audible in the transcript at 44.5 s, his "He doesn't say" cutting into her line's tail.
Once two events share a span, the floor is ambiguous and every later turn inherits the shear; the closing turns (e19–e21) sit on a timeline the ear can no longer reconcile with who is answering whom.

## Ben's anchor diagnosis — CONFIRMED, two distinct coarseness failures
1. **An anchor cannot say where inside an event.** The page carried the fine information — the under-bracket sits at an exact point in the host line — and the translation dropped it: `under` became host-start + 0.30 s by the clock. The format has no within-event coordinate.
2. **An anchor does not say which event is the floor.** `after` names a neighbour; a 1.2 s acknowledgement inserted between two lines silently became the anchor for the next turn. The relation needs the floor made explicit (a turn follows the last LINE; acks ride on their hosts and never become the floor).
Fix direction the evidence supports (named, not built): anchors carry a word — "under e3 at 'Evening'", "after e13's last word" — and the mixer measures word positions inside each render (the text is known; per-event word alignment is cheap) so placement is by word, not by event edge.

*Analysis by Remmy, 2026-12-23. Transcript: transcript-mix.json. Levels and placements: placement-2.tsv, durations-2.tsv.*
