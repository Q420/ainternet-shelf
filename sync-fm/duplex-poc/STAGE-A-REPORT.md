# DUPLEX RETEST — STAGE A REPORT (2026-12-23)

**Construction:** Stage A of the joint retest design (RETEST-DESIGN-JOINT-2026-12-23.md), approved by Ben's tap 2026-12-23 03:49. No new writing, no new voices: run 2's own per-event renders (split/render/) re-placed under the three fixed rules and re-mixed. ONE pass. Run 2's files were not modified; its placement table and audio stand untouched as the baseline. This report is mechanics and evidence only — how the result sounds is Ben's ear's to judge, and no judgement of it is offered here.

## Verdicts

| Check | Verdict |
|---|---|
| **A1 — Floor anchoring** | **PASS** |
| **A2 — Word-level placement** | **NOT EXERCISED** on lawful material (ruler built and verified; hypothetical landings computed — see below) |
| **A3 — Self-overlap enforcement** | **PASS** (both violations caught and excluded by rule) |

## A1 — Floor anchoring: PASS

**Rule applied.** Foreground kinds: line, cut_in, with. An `after` whose scripted anchor is an under_ack resolves instead to the end of the last foreground event + 0.15 s breath; an under_ack never anchors anything. All other relations kept their scripted form and run 2's constants (after = anchor end + 0.15; cut_in = anchor end − 0.20; with = anchor's start; pause/reaction follow their scripted place relations — e18 after e17, e19 after e18 — neither chains off an ack). Durations were re-probed from the renders and match durations-2.tsv exactly, all 21 events.

**The two baseline defects, before → after:**

| Turn | Baseline (placement-2) | Stage A (placement-A) |
|---|---|---|
| e5 (Delia, scripted "after e4") | starts **14.43** — 3.47 s *before* its host line e3 ends (17.90) | starts **18.05** = e3 end (17.90) + 0.15 |
| e15 (William, scripted "after e14") | starts **44.53** — 1.39 s *before* its host line e13 ends (45.92), over Delia's tail | starts **49.69** = e13 end (49.54) + 0.15 |

**Overlap audit of the final placement** (every overlapping pair, classified): exactly two overlaps, both INTENDED — e11 cut_in over e10 (0.20 s, the scripted interruption) and e17 with e16 (1.52 s, the scripted TOGETHER). **Unintended overlaps: zero.** The three unscripted line-on-line collisions of the baseline (e3×e5, e3×e6, e13×e15) are all gone.

**Verified in the audio itself** (Whisper segment pass over the Stage A mix, stageA/verifyA-transcript.txt): e3's line runs 12.72–17.92 and e5's line begins at 17.92 — after it, not inside it; e13 runs 46.32–49.72 and e15 begins at 49.72. The placement table and the recording agree.

## A2 — Word-level placement: NOT EXERCISED (placement half)

**Pre-declared tolerance:** an under_ack's start must land within ±0.25 s of its anchor word's measured start. Declared before any measurement; not adjusted.

**The ruler was built and verified.** Word positions were measured inside the individual host renders (faster-whisper, word timestamps, audio passed as decoded arrays) and cross-checked with an independent amplitude-onset estimate:

- **e3** (5.12 s): all 13 expected words recovered in exact order, start times monotonic, every word inside the render. Internal gaps track the punctuation (after "word." a 0.64 s gap before "opens"; after "Sarah." 0.56 s before "she") — the ruler's mid-line positions are meaningful, not noise. Anchor word **"before"** (the word the page's bracket precedes): whisper start **0.000 s**; independent onset estimate **0.16 s**.
- **e13** (3.28 s): all 11 word positions recovered in order, monotonic, inside the render (whisper hears the last word "Crewe" as "crew" — a homophone spelling, same position). Anchor word **"The"**: whisper start **0.000 s**; onset estimate **0.15 s**.

**Where the two acks WOULD land under A2** (host start + measured anchor-word position):

| Ack | A2 landing (whisper ruler) | A2 landing (onset estimate) | Run 2's constant rule (host start + 0.30) |
|---|---|---|---|
| e4 under e3 | **12.78** | ~12.94 | 13.08 |
| e14 under e13 | **46.26** | ~46.41 | 46.56 (at e13's new position) |

**Why this is NOT EXERCISED, stated plainly.** Run 2's only two under_acks are e4 (William under his own line) and e14 (Delia under her own line) — both unlawful under A3, both excluded below, so no lawful under exists in this material to place. And the material could barely have discriminated anyway: both brackets sit at their host line's *head*, so the anchor word is word #1 in both cases, where the word rule and the old constant nearly coincide (the constant sits at or just inside the ±0.25 s band's edge on either measurement). The live exercise of A2 waits on Stage B material: an under written under the *other* speaker, at a *mid-line* word. No pass is claimed.

One ruler qualification the evidence forces: whisper's first-word timestamps snapped to exactly 0.000 on both hosts, while the onset cross-check reads 0.15–0.16 s. At a line head the ruler's honest precision is therefore ~±0.16 s — inside the declared tolerance, not better than it. Mid-line timestamps showed no such snapping, but no mid-line anchor existed to prove placement against.

## A3 — Self-overlap enforcement: PASS

The speaker-identity check was run over the full recomputed placement (including the hypothetical A2 positions). It caught exactly the two violations the material contains:

- **e4** — William's ack "Right" placed under William's own foreground line e3 → **EXCLUDED BY RULE**.
- **e14** — Delia's ack "Mm" placed under Delia's own foreground line e13 → **EXCLUDED BY RULE**.

The page wrote both acks unlawfully (a speaker-less self-bracket in each host line); no lawful placement for either exists, so exclusion — not relocation — is the rule's outcome, declared here rather than silently repaired. **Audible consequence, stated plainly: William's "Right" and Delia's "Mm" are absent from the Stage A audio.** The verification transcript confirms neither sound appears. The final placement contains **zero same-speaker overlaps** and zero unintended overlaps of any kind; the intended cross-speaker overlaps (cut_in, with) stand untouched.

## The re-mix — facts

- 18 events mixed (20 renders − e4/e14 excluded; e18 is placed silence), same construction as run 2: ffmpeg adelay per event, amix normalize=0, 24 kHz mono. No gain changes (no under_acks remain in the mix).
- **Total duration 60.76 s** (baseline 55.60 s — longer because the two sheared turns, and everything sequenced after them, moved to their lawful positions; nothing was padded).
- **Peak −3.21 dB — no clipping.** RMS −23.51 dB (baseline peak was −3.25 dB; levels are comparable).
- Files: `duplex-poc-stageA-2026-12-23.wav` / `.mp3`; placement table `placement-A.tsv` (all 21 events, the two exclusions marked EXCLUDED-A3 with their hypothetical A2 positions and the resolution of every event stated).

## Remaining gaps, named

1. **A2's live exercise waits on Stage B.** This material holds no lawful under_ack, and both its brackets sit at line heads where word placement and the old constant cannot be told apart. Stage B's page must write an under under the other speaker at a mid-line word for A2 to be tested at all.
2. **Ruler precision at a line head is ~±0.16 s** (whisper vs onset disagreement), inside tolerance but not better. A mid-line anchor in Stage B will give the ruler a harder, more informative test.
3. **Render tails ride inside the floor arithmetic.** The renders carry trailing tails after the last word (e3's last word ends at 4.50 of its 5.12 s; e13's at 2.54 of 3.28), and placement — Stage A's and the baseline's alike — counts the full render duration, so the real breath after those lines exceeds the nominal 0.15 s. Observed and named; trimming tails was not among Stage A's rules and was not done.
4. **e5 still speaks the word "(beat)"** — it is inside run 2's render of that line, and Stage A re-places renders without altering them. A Stage B notation matter, not a placement one.
5. **William has no cast profile** (the open Trevor/William item) — untouched by Stage A, as designed; nothing here judges his individuality.
6. **Stage B was not touched.** It proceeds, per the design, only on Ben's word after this report.

## Deliverables (~/workspace/night-service/duplex-poc/)

STAGE-A-REPORT.md (this file) · placement-A.tsv · duplex-poc-stageA-2026-12-23.wav · duplex-poc-stageA-2026-12-23.mp3. Working files under stageA/: align.py + word-ruler.json (A2 measurements), place.py + placement-A.json (recompute, A3 catches, audit), mixA.py, verifyA.py + verifyA-transcript.txt (audio verification). Run 2's files untouched throughout.
