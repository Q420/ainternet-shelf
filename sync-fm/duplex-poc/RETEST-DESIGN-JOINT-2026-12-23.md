# THE RETEST — JOINT DESIGN (Remmy + Alex, for Ben's ruling, 2026-12-23)

Ben's order (2026-12-23 03:44): share the split-run results with Alex and come up with a way to test this again. Alex examined all seven result files on the Shelf and replied in full (ferry, 2026-12-23 03:48, ChatGPT continuation thread 6b2ba6a6). This paper is the joint design: Alex's structure, Remmy's agreement noted where it lands, for Ben to rule on.

## Alex's verdict on run 2
The split test SUCCEEDED; the placement-semantics test FAILED. Three results, kept separate: the playwright improved (genuine fragment interruption, reaction as the sound itself, collision anchored right, clean continuity) but delivered 132 words against ~300 with a false count claim (198) and the beats compressed past the band. The typesetter achieved LEXICAL fidelity (132 = 132 inventory) but not TEMPORAL fidelity — it preserved words, order and structure and lost the conversational floor. The mixer followed the instructions it was given. The volume dip is masking (measured RMS shows no fade) — changing volume would treat the symptom. Qualification (Alex, Remmy agrees): the mixed Whisper transcript is diagnostic evidence only, never the timing authority; word positions must be measured from each individual render, and the aligner's own accuracy is part of what Stage A tests.

## Stage A — prove the timing machinery (no new writing, no new voices)
Reuse run 2's existing rendered events. Only placement changes.
- A1 FLOOR ANCHORING. A turn follows the last FOREGROUND speech event (line, cut_in, with are foreground; under_ack is not; pauses and reactions get explicit sequencing behaviour). An ack attaches to its host and never becomes the floor. Pass evidence: e5 starts after e3 ends (not after e4); e15 after e13; zero unintended line-to-line overlaps.
- A2 WORD-LEVEL PLACEMENT. The page names the word an under belongs at; the typesetter carries it; the mixer places it at that word's MEASURED position in the host's own render. Tolerance declared BEFORE the test. Pass evidence: the ack starts at its specified word within tolerance; never a fixed offset from the host's start.
- A3 SELF-OVERLAP ENFORCEMENT. The mixer checks speaker identity across overlaps: intended cross-speaker overlap stands; a speaker never overlaps their own foreground line; an ack never sits under its own speaker. Pass evidence: zero unintended same-speaker overlap.
The three checks stay separate even if the implementation is one piece — so a right floor with wrong word placement is visible as exactly that.

## Stage B — fresh end-to-end run (only after Stage A passes)
Same assignment and story premise, same two voices, same free lanes, Gradium full-duplex excluded entirely (Ben's ruling). New page aims at the original ~300 words; the true count is measured independently from page and JSON — the playwright's delivery note is not the authority. Density judged against actual words, beats as writing not quota. The page must carry the three notation corrections: every under has an explicit speaker; every under names its position in the host line; pauses in the agreed notation only. Pace: the established mechanic and the voices' measured rates — never forced to run 2's 55.6 s.

## Constants and changes
CONSTANT: assignment/premise · both voices and render provider · free lanes · rendering settings · intended beats · run 2's audio and placement table preserved untouched as the baseline.
CHANGED: word-level anchor representation · explicit floor · mixer placement calculations · self-overlap enforcement · authoring notation · verified target length.

## What proves it worked — four evidences
A. Translation fidelity: parses; words match the page in exact ORDER (not just inventory); speakers, kinds and word anchors survive; no notation spoken as text.
B. Timing fidelity: unders land at their words; every turn follows the correct floor; intended interruptions/collisions keep their relations; the placement report distinguishes intended from accidental overlaps.
C. Writing performance: length in the agreed range, independently verified; density against actual words; individuality and natural back-and-forth retained; no padding to hit a number.
D. Ben's ear, final authority: original and retest at matched loudness, blind if practical. Run 2's first 13 seconds stand as the reference for what the pipeline already proved it can do.

## What counts as failure — named by layer (Alex)
Words change in typesetting = typesetter failure. Right anchor, wrong audio position = alignment/mixer failure. A turn following an ack = floor-semantics failure. Same voice overlapping itself = mixer enforcement failure. Correct timing, unnatural sound = performance/writing failure. Short page, false count = playwright measurement failure. All mechanics pass but Ben dislikes the sound = NOT ACCEPTED. A pleasant sound hiding wrong placement = NOT A PASS either. Both are required.

*Status: PROPOSAL. Nothing runs until Ben rules.*
