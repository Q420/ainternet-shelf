# STAGE B — JOINT DESIGN (Alex + Remmy, for Ben's ruling, 2026-12-23)

Built on: Stage A results (STAGE-A-REPORT.md) and Ben's pacing gradient (2026-12-23 03:57–03:58: intensity dictates response latency; a gap implies reflection before speaking; the writer should use that power). Alex examined the Stage A evidence and designed the gradient's pipeline shape (ferry reply, 2026-12-23 04:01); Remmy concurs, with the two Ben additions noted at the end still being carried to Alex (his thread hit its limit mid-ferry; they follow by the continuation route).

## Alex's assessment of Stage A
Stage A proves floor correction and self-overlap enforcement work; it does not yet prove the full system. Its key finding: Stage A replaced INCORRECT timing with CORRECT BUT UNIFORM timing — the reason Stage B tests authored pacing. Two carries: (1) the word ruler's line-head precision was ~±0.16 s, so Stage B's mid-line anchor tolerance should be at least ±0.2 s; (2) render tails are inside the floor arithmetic — if a gap is to mean reflection, it must be measured from the end of the WORDS, not the end of the audio file; a tail must not consume the reflection.

## The gradient on the page — four named marks (Alex)
Named marks, never numbers (numbers invite false precision and make the author an engineer). The mark belongs to the INCOMING turn and describes its relationship to what was just said:
- snap — shock, correction, sharp interjection: near-instant.
- urgent — strong urgency, immediate concern: very short gap.
- natural — ordinary exchange: normal conversational gap.
- held — casual, weighted, reflective: longer gap (the listener hears the speaker thinking).
snap ≠ cut_in: snap starts immediately AFTER the previous speaker finishes; a cut_in is an explicitly written interruption over speech still running. The marks' actual timing values live in a FROZEN PROFILE, set before the run — never on the page.

## The typesetter (Alex)
Pace rides inside the event's placement object and is carried as faithfully as the words. Pace is MANDATORY for ordinary foreground turns; the typesetter copies it exactly; a missing or invalid mark is REPORTED, never silently replaced with natural. place.of names the foreground event answered; an ack can never become the floor anchor. The mid-line under preserves its word position exactly: {rel: under, of: <host>, at_word: <word>, occurrence: <n>} — occurrence because a word can repeat in a line; the typesetter resolves it to the exact word position. Run 2's lesson generalised: preserving the event is not enough; preserve the event's RELATIONSHIPS.

## The mixer (Alex)
An executor, not an improviser: (1) measure word positions in each individual render; (2) find the end of the last SPOKEN WORD in each foreground event; (3) resolve the floor; (4) apply the authored pace from the frozen profile, measured from the spoken-word end; (5) place unders at their exact word anchors; (6) preserve written interruptions and simultaneous speech; (7) reject unintended same-speaker foreground overlap. Render tails stay measurable; tail overlap is reported SEPARATELY from word-level overlap.

## Stage B terms (joint design's constants, plus the gradient)
CONSTANT: same assignment and story premise · same two voices and free lanes · same rendering pipeline · ~300 words, independently counted · the three notation corrections · Ben's ear final. CHANGED: four authored pace marks · typesetter preserves pace + exact word anchors · mixer executes the frozen pace profile from spoken-word ends · word-level alignment governs mid-line placement. REQUIRED IN THE MATERIAL: one lawful mid-line under beneath the OTHER speaker (A2's live exercise at last), and an assignment containing contrasting moments — shock, urgency, casual exchange, reflection — so the playwright can demonstrate judgement across the gradient (situations varied, placements never scripted).

## The pace audit — catching the metronome in disguise (Alex)
Every foreground turn listed with: its pace mark · the line it answers · the MEASURED response latency · the emotional/conversational reason for the mark read from the page. Uniform marks (all natural, all urgent) are an immediate review flag — not automatically wrong, but they must be justified from the text. The test is not whether all four labels appear; it is whether each mark MAKES SENSE against the line it answers. Random use of four labels fails too.

## Success and failure (Alex)
Success requires ALL of: page and JSON agree exactly · pace marks survive translation · measured latency matches the frozen profile · the mid-line under lands at its named word · floor correct · no unintended self-overlap · contrasting moments appropriately paced · ~300 words independently counted · Ben hears a natural conversation. Failure is named by layer: right mark + wrong delay = mixer · right delay + emotionally wrong mark = writing · mark lost in translation = typesetter · every measurement passes + Ben hears a metronome = NOT PASSED.
Centre principle (Alex): the playwright writes the rhythm; the typesetter preserves it; the mixer performs it.

## Ben's two additions — being carried to Alex by the continuation ferry
(1) The gradient applies to EVERY speaker: each cast member's timing is authored from the intensity of their own thought; nobody on a default pace. (Alex's design already implies this — marks belong to every incoming turn — but Ben's words go to him as Ben's.) (2) "The writer will have to be taught this": the Playwright skill revision is a named Stage B deliverable, teaching the gradient as craft (the why, not just the marks), with the test able to distinguish a writer that learned it from one merely complying. Alex has offered a parallel pass drafting the Playwright and Typesetter notation amendments.

*Status: PROPOSAL. Nothing runs until Ben rules.*
