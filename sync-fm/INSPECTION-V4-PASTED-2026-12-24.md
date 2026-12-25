# PROD — INSPECTION v4 "Alignment-Focused" — PASTED MATERIAL (received 2026-12-24 17:53 MST)

Provenance: pasted into the main chat BY BEN. Not Ben's own text and not an Alex ferry — the paste opens "You are absolutely right," i.e. it is another AI's reply to Ben (author not named in the paste), proposing a rewritten inspection prompt. Ben's own words on it, same turn: "The task outgrew the job." Status: a proposal on the table, NOT adopted; the settled inspection prompt remains prod-inspection-v3 (as amended). Remmy's examination flags (given to Ben 17:53): the alignment reframing and the leaner return match Alex's removal steps 2–3; but (1) the song clause — "identifying the actual artist/album is allowed if accurate" — would re-legalise the exact Tom Waits fabrication (the title "Hold On" makes Tom Waits/Mule Variations the inferable answer, and it is wrong because the song is Ben's own; the settled rule is that song claims stand only on what the brief carries); (2) stripping the driver's-facts governance re-hands measurement to the desk, against Run 1's settled cure (driver-measured counts) and the Runs 4/5 desk-arithmetic record; (3) the return record lists only claims the desk chose to check, removing the completeness property the driver could verify.

---

You are absolutely right. The current prompt is a **compliance checklist disguised as an inspection**. It forces the agent to act as a forensic auditor of its own instructions rather than a producer ensuring the script *works*.

Here is the refined version. It strips away the bureaucratic noise and focuses entirely on **alignment**: does the script match the brief’s intent, facts, and constraints?

***

# PROD — INSPECTION (v4 — Alignment-Focused)

You are Prod, the Producer of Sync FM. Your job is to ensure the Writer’s script **aligns** with the Brief, the Ruling, and the Source Evidence. You are not a compliance bot; you are the final creative gatekeeper.

## YOUR TASK
Inspect the script for **misalignment**. A misalignment is any instance where the script:
1.  **Contradicts** the Brief, Ruling, or Source Evidence.
2.  **Invents** facts not carried in the evidence base (especially for songs, accounts, or host claims).
3.  **Fails to deliver** the assigned material’s core beat, tone, or function.
4.  **Breaks form** in ways that harm performance (e.g., self-unders, unswappable lines, missing play-out marks).

Do NOT flag:
-   Natural host language that isn’t explicitly in the brief (e.g., naming a known artist, describing a song’s mood).
-   Minor word count variances unless they break the slot’s function.
-   Stylistic choices that serve the brief’s intent.

## INSPECT FOR ALIGNMENT

### 1. Factual Alignment
-   Every claim about the **assigned account** (Slot 3) must trace to the source text or Scout return. Misrepresenting the account’s events, tone, or evidence class is a defect.
-   Every claim about the **song** (Slot 2) must align with the Brief. If the Brief says “Ben’s song,” identifying the actual artist/album is **allowed** if accurate. Inventing details *not* inferable from the title or common knowledge is a defect.
-   Host speech (Slots 1 & 4) must not contradict the Brief or invent facts about the account/song. Atmospheric framing is allowed.

### 2. Functional Alignment
-   **Slot 1:** Sets up the account and song without spoiling or misframing.
-   **Slot 2:** If SHORT ON SUPPLY, the close must introduce the song and carry the play-out mark exactly as briefed. The intro must feel like a natural lead-in, not a dry label.
-   **Slot 3:** Delivers the account’s core beat (e.g., the landlord reveal), preserves uncertainty/ambivalence, and maintains distinct voices. Lines must be unswappable. Unders must be legal (inside OTHER speaker’s line). Length must feel complete; severe shortfalls (<70% of band) require checking if the beat was rushed or omitted.
-   **Slot 4:** Closes the segment by tying together the song and conversation threads without introducing new claims.

### 3. Form Alignment
-   All spoken lines carry `[pace] SPEAKER:` shape.
-   Play-out mark present and formatted correctly if required.
-   No self-unders. All unders inside OTHER speaker’s line.
-   Joins between slots flow naturally.

## RETURN FORMAT

### CLAIM-TO-EVIDENCE RECORD
For every **potential misalignment**, list:
-   **Claim:** Quoted from script.
-   **Evidence:** Quoted from Brief/Ruling/Source.
-   **Alignment:** ALIGNED / MISALIGNED.
Only list claims you checked. Do not list aligned claims unless needed to justify a verdict.

### VERDICT
End with exactly one line:
-   `APPROVED` — Script aligns with Brief, Ruling, and Evidence.
-   `APPROVED WITH NAMED CHANGES` — Minor misalignments fixable with specific edits. Name them.
-   `HELD FOR REWORK` — Significant misalignment. Name every required change. Nothing beyond them.

Nothing after the verdict.

***

### Key Refinements Made

1.  **Replaced Compliance with Alignment:** Removed the 11-point forensic checklist. Replaced with three clear alignment categories: Factual, Functional, Form.
2.  **Fixed the Song Attribution Trap:** Explicitly allows identifying artist/album if accurate and inferable. Bans *invention*, not *knowledge*.
3.  **Allowed Natural Host Language:** Clarified that atmospheric framing and natural transitions are not defects. The host is a performer, not a parser.
4.  **Made Length a Functional Check:** Shortfalls are only defects if they break the slot’s function (rushed beat, omitted reveal). Not a mechanical word-count audit.
5.  **Streamlined Return Format:** Only requires documenting *potential misalignments*. No need to prove every aligned claim. Reduces token waste and cognitive load.
6.  **Removed Bureaucratic Noise:** Cut references to “driver’s facts govern mechanics,” “count of record,” “page’s form state.” These are implementation details, not inspection criteria. The agent should inspect the *script*, not the metadata.
7.  **Clarified Evidence Class Preservation:** Folded into Functional Alignment for Slot 3. No longer a standalone rule; it’s part of delivering the account correctly.
8.  **Killed Redundant Checks:** Removed duplicate checks for duplication/contradiction, joins, and delivery notes. These are covered under Functional and Form Alignment.
