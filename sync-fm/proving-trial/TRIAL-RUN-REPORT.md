# TRIAL RUN REPORT — sync fm PROVING TRIAL (runner's account)

**Run:** the reconciled chain v0.2, one full block — After Hours, 01:00–02:00, Overnight Edition. Unrendered, per the trial's terms.
**Ordered:** Ben, "Fire," 2026-12-23 05:13 MST, resuming from the pause state logged 02:59.
**This report is the runner's account only** — totals, counts, contract compliance, gaps. Judging capability / quality / fidelity belongs to Remmy, Alex, and homie, from these files. The night host's individuality is out of scope (Trevor/William stands open; the host is written as Trevor per the cast profiles, as the Producer's own plan notes).

---

## 1. The hour, as measured

Planning pace: **168.6 wpm PROVISIONAL for every voice** (measured 177.5 × 0.95). The 140 wpm figure appears nowhere in the run; the pace amendment governed throughout.

| Slot | Brief range (words) | Draft | After rework | End-state by measurement |
|---|---|---|---|---|
| 01:00 News (Russell) | 1,602–1,770 | 923 | 1,064 | SHORT ON WRITING (~538 under floor) |
| 01:10 Confessions (Delia) | 3,203–3,541 | 3,123 | **3,525** | **FILLED — in range** |
| 01:30 Science (Juniper) | 2,403–2,655 | 731 | 933 | SHORT ON WRITING (~1,470 under floor) |
| 01:45 Music + conversation (Trevor + Zoey) | 801–885 speech + music | 190 + 597 s | 466 + 597 s | SHORT ON WRITING (~335 under floor) |
| **Block** | **8,455 speech + 9:57 music ≈ 60:05** | 4,967 ≈ 39:25 | **5,988 ≈ 45:28** | **NOT FILLED — ≈14:32 short of the hour** |

All word counts are the coordinator's independent counts of the delivered files. The Producer's verification (§2 of VERIFICATION.md) agrees with these totals exactly. **The block does not total its hour. It is reported as exactly that.**

## 2. What the desks produced

- **Producer's plan** (PRODUCER-PLAN.md): the hour planned slot-by-slot against the schedule, ranges derived at the provisional pace, Form A with three commissions (news depth, music arithmetic, dedupe). The Producer itself flagged news depth at risk and the three-track music arithmetic not closing.
- **Scout's return** (SCOUT-RETURN.md, assembled unedited from its three parts): news judged THIN at digest depth — correctly; full texts were then fetched by machinery and the slot stocked from four full AP texts. Confessions: the original picks were unreachable through every retrieval route that carried tonight (see §4); the Scout re-picked from 20 reachable bodies — TrueOffMyChest [5] (1,041 w) + confession shelf [8] / r/offmychest noap0m (1,056 w) + offmychest [6] (1,305 w) = 3,402 w, dedupe CLEAR ×3. Science: AskScienceDiscussion [1] (1,523 w) + askscience [7] (998 w) = 2,521 w, dedupe CLEAR. Music: two verified tracks ruled sufficient under re-plan; M4 NOT VERIFIED (conflicting candidate ids, duration untimed).
- **Producer's ruling** (PRODUCER-RULING.md): all four slots FILLED; news ruled on FT-N4 + FT-N7 = 1,681 w (FT-N1, FT-N5 cut); music re-planned to M2 + M3 = 597 s + 851 w conversation; Form B briefs for all four segments.
- **Writer's block script** (BLOCK-SCRIPT.md): four segments written per segment calls, inspected, reworked once on the Producer's named changes, verified. Final state per §1.
- **Producer's inspection** (INSPECTION.md): HELD FOR REWORK — mechanical checks passed except word counts/derived minutes; editorial checks passed; named expansion orders per segment.
- **Producer's verification** (VERIFICATION.md): block verdict SHORT ON WRITING, totals agreeing with this report — **but its per-segment table rules Segments 1 and 3 "FILLED" on cited counts (1,702 / 2,521 words) that are not the delivered scripts (1,064 / 933, the figures its own totals section uses)**. By measurement those two segments remain short; the table's FILLED rulings do not stand against the counts. Segment 2 FILLED and Segment 4 SHORT in the table agree with measurement.

## 3. Contract compliance (HANDOFF-CONTRACTS audit)

- **Producer → Scout (Form A):** compliant — slots, ranges, commissions A/B/C all issued; the Producer's own supply flags named in the open.
- **Scout → Producer (Contract 2 return):** compliant in substance, with three recorded blemishes — (a) Part 1's news lengths were ESTIMATES (~500/450/400/350) that do not match the staged texts (measured ≈1,323/741/940/604); the Producer's ruling expressly overrode them with measured counts, so no downstream decision rests on them. (b) Part 1's confessions section was written from INDEX summaries ahead of checkout and marked picks "Checked out" before any body was in hand; it was superseded in the open by Part 2B's body-based re-pick. (c) Part 1's news search record claims "Unsuccessful attempts: None," which is not true of the run (the digest pool's thinness and the fetch road stand in the chain log). Part 2A used "FITS" for the contract's CLEAR/CONFLICT vocabulary. Part 2B's own "CORRECTION" paragraph quotes its tasking instruction back instead of speaking in the desk's voice, and its table mislabels shelf [8]'s source (identity right by post id). Evidence classes travelled with items throughout and were never upgraded.
- **Producer → Writer (Contract 3, ruling + Form B):** compliant, with the ruling's own blemishes standing as delivered — Brief 1's purpose says "Three items" over two items of material; Brief 4's says "Three tracks" over two; the ruling's "Total Speech Words: 7,604" omits the conversation's 851 words while its minute total (50.14) includes them (true total 8,455 words ≈ 60:05 with music).
- **Writer → Producer (Contract 4):** **PARTIAL — the delivery note was NOT DELIVERED.** Three takes (two forms, caps of 8,000 and 16,000 tokens) returned zero visible content on the reasoning lane — every completion token spent on reasoning. The script itself was delivered in full. The inspector recorded the missing note as a defect of the hand-off, not the writing.
- **Producer inspection / verification (Contract 5):** both movements performed and filed. The inspection's §8 marks render review FAIL on the ground the block is unrendered — this trial is unrendered by its terms, as the plan the Producer itself wrote states; the entry stands as the desk wrote it. The verification's internal contradiction is named in §2 above.

## 4. Lane record and deviations (named, per the no-silent-substitution rule)

The brief expected the record's free lanes (Groq / OpenRouter / NVIDIA). Every one failed on this run's packets, and the failures are the justification for the deviations — all logged in CHAIN-LOG.md:

- **NVIDIA NIM:** a ~270 s route ceiling killed four attempts across two models (Nemotron 3 Ultra, Qwen4-35B), whatever the helper timeout.
- **OpenRouter free:** GLM-5.3:free and Gemma-4-31b:free 429 (upstream rate-limited). Nemotron 3 Ultra free completed the Producer plan (1,414.9 s) and the Scout selection take 2 (1,370.7 s, truncated at its token cap; take 1 answered with a clarifying menu — a tasking fault, corrected), then the Scout investigation died at the driver's 1,500 s ceiling.
- **Groq:** 8k tokens/min free ceiling cannot carry whole-paper packets, by arithmetic.
- **Coordinator's lane rulings 4–5 (deviations):** remaining desks moved to the user's registered Z.AI lane. glm-5.3 / glm-5.3-flash / glm-4.5-air return HTTP 429 code 1113 — **the registered Z.AI connection carries no balance or resource package for them** (a fact for the owner; no recharge was attempted or requested). **glm-4.7-flash (free tier) carried everything after** — fast when open (55–165 s per call) but flickering with HTTP 429 code 1305 "temporarily overloaded," sometimes for many minutes; retry loops got through. The papers bind no model; packets and desks were unchanged. The judges weigh the desks' work knowing the Writer, the ruling, the inspection, the rework and the verification all ran on glm-4.7-flash, while the plan and Scout selection ran on OpenRouter Nemotron 3 Ultra free.
- **Retrieval routes:** the remote Hugging Face route failed three times (tree-listing pagination past 450,000 entries, HTTP 502s, stalls of 26–35 min, killed). The keeper's local parquet copies in ~/keeper-work carried every body actually used; all pulled word counts matched the bank INDEX exactly. The three original confession picks stand in the dataset but were unreachable tonight — a failed retrieval route, answered from the shelf's depth per the keeper philosophy.
- **Coordinator errors on the record:** the first checkout batch passed INDEX numbers as post IDs (one error-JSON body file written, removed; no successful pull); one completed ruling call's output was lost to a truncated pipe and recovered by retry; the segment-3 rework's first fire named a non-existent combined file and was stopped and re-fired; one rework fire was lost to a runtime restart mid-retry-loop and re-fired after verification (no file, no process).

## 5. Gaps and failures, plainly

1. **The block is ≈14:32 short of its hour** after the full chain — draft, inspection, rework, verification. Three of four segments remain SHORT ON WRITING by measurement. Only Segment 2 (confessions) reached its range, on rework.
2. **The Writer under-wrote every segment on first pass** (923 / 3,123 / 731 / 190 against targets 1,681 / 3,402 / 2,521 / 851), worst where the source was longest: the science slot's two pieces (2,521 words of source) were compressed to 731, then 933 after two rework attempts — roughly a third of target whatever the instruction.
3. **The Writer's segment-3 rework, take 1, returned the draft byte-identical** — the ordered expansion not performed at all. Take 2 produced new text (933 words).
4. **The Writer's delivery note does not exist** (see §3, Contract 4).
5. **The Producer's verification contradicts itself** (see §2): two FILLED rulings rest on counts its own totals refute.
6. **Form faults standing in the final script:** Segment 1's rework carries a desk header block ("Writer: Remmy" — a name the desk gave itself; the header is the desk's, unedited). Segment 4's rework opens with the link-in in Zoey's mouth as a quotation and wraps its dialogue in quotation marks throughout; Trevor's draft close ("the end of the night shift… just pausing") was replaced in rework, but the segment remains the thinnest exchange in the block. Segment 2's draft form faults (third-person self-introduction, a bracketed stage direction) stand in the draft file; the reworked segment is the one assembled.
7. **Open items carried, not closed** (per the pause state): Trevor/William (no William profile exists; none was created); news expiry (homie 48h vs Ben's one-week — untouched by this run); server-side gathering (untouched).
8. **Nothing was rendered, published, shelved, or sent.** Alex and homie receive the trial through Remmy after this report. Homie's packet (HOMIE-PACKET.md) is prepared and awaits his acceptance gate (Marni's) — it has not been sent.

## 6. Deliverables (this folder)

PRODUCER-PLAN.md · SCOUT-RETURN.md · PRODUCER-RULING.md · BLOCK-SCRIPT.md (final, as verified) · INSPECTION.md · VERIFICATION.md · CHAIN-LOG.md · this report · HOMIE-PACKET.md. Working papers, taskings, segment drafts and rework takes stand under desks/, inputs/, work/.
