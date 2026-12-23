# DUPLEX PROOF OF CONCEPT — SPLIT RUN — RUN REPORT 2 (2026-12-23)

**Construction:** the playwright/typesetter split, per Ben's ruling of 2026-12-23 03:21–03:24 and his "Proceed" (03:27). One take at each pass. The playwright received the Writer Playwright Skill whole + Delia's cast profile + run 1's assignment brief, identical. The typesetter received the Typesetter Skill whole + the playwright's page, untouched. This report is mechanics, fidelity, and facts; the conversation's quality is Ben's ear's to judge, not this report's.

## Lanes — which answered each pass

**Playwright pass — answered by Lane 2** (OpenRouter, nvidia/nemotron-3-ultra-550b-a55b:free; finish=stop).
- Lane 1 (Groq, openai/gpt-oss-120b) was called twice and returned **no usable content either time**: with provider defaults, 3,070 of 3,072 completion tokens were hidden reasoning and the visible content was empty (finish=length); with the phone's own parameters from Writer.java (max_tokens 3200, temperature 0.7), 3,198 of 3,200 tokens were reasoning and the content was again empty (finish=length).
- Lane 2 answered on its first call with those same phone parameters.

**Typesetter pass — answered by Lane 1** (Groq, openai/gpt-oss-120b; finish=stop), **after a budget correction**:
- At max_tokens 3200 all three lanes failed: lane 1 produced the beginning of a correct JSON translation and was cut off mid-event (510 chars, finish=length); lane 2 returned no content (all 3,200 completion tokens reasoning); lane 3 (NVIDIA direct) returned no content (all 3,200 reasoning).
- The 3200 cap was this run's construction, taken from Writer.java's segment writer. Run 1's own single-pass completion was 4,111 tokens — above that cap — so the budget was raised to 8,192 to match the baseline run's demonstrated conditions, and the lane order was re-run once. Lane 1 then completed (4,351 completion tokens: 2,782 reasoning + the full translation). The first complete translation returned is the script of record; no output was edited.

## The page and the script

- Page: **"The Name on the Night Train"** — PERFORMANCE-PAGE.txt, exactly as the playwright returned it (delivery note in PLAYWRIGHT-RAW.txt).
- Script: **WRITER-SCRIPT-2.json — 21 events** (15 line, 1 cut_in, 1 with, 2 under_ack, 1 pause, 1 reaction), extracted unedited from the typesetter's response (TYPESETTER-RAW.txt).

## Validation (mechanical, by the run coordinator — split/validation.txt)

- JSON parses ✓ · every event's fields exactly {id, speaker, kind, text, place} ✓ · kinds all within the skill's set ✓ · ids unique and in page order ✓ · every place references an earlier event ✓ · the pause carries its length, speaker NONE, empty text ✓.
- **Word inventory: MATCH.** The multiset of spoken words in the JSON equals the multiset on the page — **132 words each side, zero difference.** The typesetter's fidelity law held exactly.
- One structural flag: **e5's text contains the literal words "(beat)"** — see flaw (g).

## The comparison against run 1, flaw class by flaw class

**(a) Reaction written as a stage direction — FIXED.** Run 1's reaction was the direction "laughs softly", which the voice then spoke aloud. Run 2's reaction (e19) is "Ha." — the sound itself, as the notation requires.

**(b) Collision anchoring — FIXED.** Run 1 anchored both `with` events to the line they were reacting to, so the collision would have started with that line's first word. Run 2's `with` event (e17) anchors to the TOGETHER block's first line (e16), per the Typesetter Skill's mapping rule: the two "Convenient."s start together, after the preceding line — verified in the placement table (both 47.64–49.16 s).

**(c) Continuity slip — CLEAN.** Run 1 contradicted itself (the man says "I'm John"; Delia's cut-in then claims she didn't know his name). No contradiction found in run 2's page: the ticket reads "S. JENKINS", the man said "Sarah" — the discrepancy is the story's point, and Delia's lines use it consistently.

**(d) Notional interruption — FIXED.** Run 1 declared a cut over a complete sentence. Run 2's cut host (e10) is the genuine fragment "Delia, the travel desk", cut mid-phrase by Delia's follow-up question (e11) — verified overlapping in the mix (e11 starts 36.42 s, 0.20 s before e10 ends at 36.62 s).

**(e) Word count vs target, and the truth of the stated count — WORSE, on both.** Target ≈300 words. Run 1 delivered 263 (88%) and claimed "≈300". Run 2 delivered **132 (44%)** and its delivery note claimed **198** — the stated count overstates the page by half. The Playwright Skill §8 requires the true count; 132 is the true count. The playwright's note pleads §7 (padding forbidden) for the shortfall; the shortfall and the false count both stand as measured.

**(f) Density vs the band — WORSE.** 6 marked moments (1 cut_in, 1 with, 2 under_ack, 1 pause, 1 reaction). Run 1: 6 marked in 263 words, just over the band's top. Run 2: the same 6 beats in 132 words — the band at this length is 1.3–2.6, so the piece runs at more than double the band's maximum density. Every required beat is present; they are compressed into half a conversation.

## New flaw classes in run 2

**(g) The playwright's notation deviates in three places.** (i) `(under: Right)` — a speaker-less under-bracket inside William's *own* line; the typesetter assigned it to William (named as its Ambiguity #1), so the mix has William quietly saying "Right" underneath himself (e4, −9 dB under e3). (ii) `(under: Mm)` — the same self-bracket inside Delia's own line (e14). (iii) `(beat)` written in parentheses inside a line instead of `[beat]` on its own line; the typesetter read it as literal text (named in its note), so **the word "beat" is in Delia's spoken line e5 and was rendered by her voice**. Each deviation is the playwright's; the typesetter translated faithfully and flagged all three, as its skill requires.

**(h) The typesetter chained two `after` relations to under_ack events instead of to their host lines** (e5 after e4; e15 after e14). An under_ack ends before its host line ends, so the mix — following the JSON mechanically — starts the following lines early, producing **unscripted full-level overlaps the page never wrote**: e5 and e6 both overlap William's line e3; e15 overlaps Delia's line e13 by ~1.4 s. The JSON is structurally valid; the defect is in the translation's chaining choice. Named, not repaired.

## Render and mix — facts

- Render: Phonon seam (the producer trial's road), 20 speech/reaction events rendered separately, each measured with ffprobe (durations-2.tsv). WILLIAM = the Placid Barrel clone; DELIA = her production voice (nGzMHMPAWGaJFHOo). The pause rendered as 1.20 s of placed silence. No render failures.
- Mix: ffmpeg, one timeline, run 1's constants (after = end + 0.15 s; cut_in = anchor end − 0.20 s; under = anchor start + 0.30 s at −9 dB; with = anchor's start; pause short 0.40 s / long 1.20 s). Placement table: placement-2.tsv.
- **Total duration 55.60 s. Peak −3.25 dB — no clipping.**
- All four scripted overlaps verified present in the placement table (e4 under e3; e11 cut_in over e10; e14 under e13; e17 with e16) — plus the three unscripted line-line overlaps named in (h).

## Standing gaps, named

- **William has no cast profile** (the open Trevor/William item). He was written from the brief's role line only — the playwright's delivery note names the gap itself, as briefed — and his individuality is unjudged by design. Nothing in this report assesses it.
- The playwright's word count (132 vs the ~300 target) means the mix is a 55-second piece, not the ~1¾-minute conversation the target implied.
- Lane behaviour worth recording: at the phone segment-writer's token cap, both reasoning models spent the entire budget on hidden reasoning for these passes. The passes completed only at a budget above that cap (typesetter) or on the second lane (playwright).

## Deliverables (~/workspace/night-service/duplex-poc/)

PROMPT-PLAYWRIGHT.md · PLAYWRIGHT-RAW.txt · PERFORMANCE-PAGE.txt · PROMPT-TYPESETTER.md · TYPESETTER-RAW.txt · WRITER-SCRIPT-2.json · durations-2.tsv · placement-2.tsv · duplex-poc-split-2026-12-23.wav · duplex-poc-split-2026-12-23.mp3 · this report. Working files (lane bodies/responses, validation script and output, render log, per-event WAVs) under split/. Run 1's files untouched.
