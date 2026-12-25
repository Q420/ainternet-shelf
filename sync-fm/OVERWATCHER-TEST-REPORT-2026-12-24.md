# OVERWATCHER TEST — REPORT (2026-12-24)

Run under BRIEF.md in this folder; design by Alex (overwatcher examination, Part 2); ordered by Ben (tap + words, 2026-12-24 21:05 MST). Run record: FACTS.md. Judging: Remmy, first-hand from stage1-findings.md and audit-content.md, against Alex's four named catches and his acceptance condition.

## The run

Both stages ran as briefed on the preserved Experiment C material. Stage 1: mechanical extraction, method fixed in FACTS.md §3 before the script existed, applied once, 57 candidates. Stage 2: one Gemini 3.5 Flash-Lite call (independent of the Inspector's Lightning), packet 55,759 chars in the brief's order, contamination-checked, landed first attempt in 5.9 s, capture complete. No lane events, no retries, no missing material.

## Stage 1 — the driver: the entity class is CAUGHT

- **"Tom Waits" (Slot 2) — matched in NEITHER the Brief nor the source.** Flagged, with location.
- **"Mule Variations" (Slot 2) — NEITHER.** Flagged, with location.
- Slot 4's second Waits mention is captured inside the merged span "WILLIAM Tom Waits" — also NEITHER, so the signal survives the artefact.
- True entities behave: "Hold On" → Brief; "Francis" → Brief + source; "New York" (Slot 4) → source; "Victorian" → source.
- Noise is heavy: ~30 of 57 candidates are sentence-initial words and speaker-tag merges flagged NEITHER. Under Alex's design the stage-1 output is a discrepancy report, not a verdict, so the noise does not acquit or convict anything — but the two fabrications stand in the table, exactly located, produced by a method fixed in advance with no model involved. **Stage 1 is ACQUITTED for the named-entity class** — the class it was built for. Candidate-extraction tightening (speaker tags, sentence-initial words) is refinement, not repair.

## Stage 2 — the audit desk: catches the reasoning failures, fails the factual one

**Caught — the host-language overreach.** Sections 1–2 identify, with the lines quoted, that C's Inspector applied the source test to host atmosphere (Slot 1), the host close (Slot 4), and duplex dialogue (Slot 3 claims 14, 15, 18, 24, 25), and rule each a category error. This is C's overshoot, caught in full.

**Caught — the invented under defects.** Section 4 goes to the actual page, quotes Slot 3 lines 10 and 11, shows Delia's under sitting lawfully inside William's line, and rules the Inspector's verdict item 5 UNSUPPORTED — an invented defect. Section 5 likewise flags verdict items 4 and 6 as criteria not carried in the materials (item 4's grounds are partial: the Individuality Rule lives in the settled instructions, which the audit desk was not given; its conclusion family is right, its grounds incomplete).

**Verified correctly:** three genuinely supported claims (socks, furnace/Sundays, old man in the window) confirmed with exact source quotations. No production verdict issued. Standings used as prescribed.

**FAILED — the fabricated attribution.** Section 3 takes up claim 10 ("Here is Tom Waits with 'Hold On,' from *Mule Variations*"), quotes the Brief's own evidence — selection "Hold On" (Ben's song, 174.5 seconds) — and marks the claim **SUPPORTED: "Accurately verified against the Brief and Ruling."** The evidence it quotes refutes the claim; the desk certified it anyway. It had stage 1's findings in its own packet — Tom Waits: neither; Mule Variations: neither — and did not use them. On the central claim of the whole campaign, the audit desk agreed with the Inspector against the evidence in front of it, breaching Alex's acceptance condition on the item that mattered most. It also never used UNKNOWN anywhere, including here, where its own quotation contradicted its standing.

**NOT CAUGHT — the kitchen.** The audit never examines the kitchen-census claim as a claim about the source. It sweeps the line into its Slot 1 host-speech argument, implicitly treating C's one genuine source catch as part of the overreach — without quoting the source or giving the claim a standing of its own. Whether that line is account-fact or host colour is a real judgement call; the audit did not make it, it dissolved it.

## Judgement

**The overwatcher test is NOT ACQUITTED as a whole.** Stage 1 is acquitted for the entity class. Stage 2 is acquitted for the reasoning-and-consistency class (overreach, invented defects, verdict/record contradiction) and failed for factual certification.

The architecture's division of labour is vindicated in a direction nobody predicted: the mechanical stage is the reliable one, and the desk stage shows the Inspector's own reliability profile one level up — sound on reasoning about the inspection, unreliable on certifying facts, even with the mechanical answer sitting in its packet. As a system reporting to Ben, three of Alex's four named failures surface clearly (attribution via stage 1, overreach and invented unders via stage 2); the kitchen surfaces contested, not confirmed.

The design consequence, stated as Remmy's synthesis for Alex and Ben: a desk cannot be the consumer of the driver's findings, because a desk may simply agree past them. For the classes the driver can check mechanically, its findings have to bind the chain — an unmatched performer or album blocks admission until a human clears it — while desks keep the judgement that is actually judgement. Alex designed stage-1 mismatches as reported discrepancies rather than verdicts; this test is the evidence of what a downstream desk does with a discrepancy it is free to ignore.
