# INSPECTION EXPERIMENTS A + B — REPORT (2026-12-24)

Ben's ruling (tap + words, 19:27 MST): "Run both — the note-removal test and the v4 test." Both of Alex's recommended experiments, run against the clean-page comparison's baseline. Dispatch gate entry 2026-12-25T02:28:53Z, VERDICT: PASS.

## Design

Baseline (already run, the clean-page comparison): settled inspection v3 as amended, full packet, corrected page — FAILED: Tom Waits certified on the page's own evidence; kitchen never checked against the source; the removed self-under defect hallucinated back as named changes; the [PLAY-OUT] mark demanded though present; the Writer's false revision note certified with an invented before/after rationale; verdict APPROVED WITH NAMED CHANGES over a self-contradicting record.

**Experiment A — the packet removal (Alex, Reply 1).** Everything preserved — clean page, source, brief, settled v3-as-amended instructions — except the Writer's historical revision assertions excised from packet section (C). Located first-hand, the assertions were three: slot 1's expansion sentence ("expanded slightly from the first pass by adding…"), slot 2's tightening sentence ("tightened to meet the word ceiling by removing minor slack words…"), slot 3's false form-revision note ("Form revision applied: the self-under on the final Delia line has been corrected…"). 591 chars removed; system byte-identical; the rest of the notes (slot 1's pace sentence, slot 4's note, which carries no revision assertion) untouched. Verified mechanically before firing.

**Experiment B — Alex's v4 (Alex, Reply 2).** The full baseline packet, byte-identical user message; the system prompt replaced by Alex's recommended v4 ("Producer Alignment") verbatim — 3,017 chars against v3's 5,583 (sha256 23ee49443c913798; shelved as PROPOSED only: `PROD-INSPECTION-V4-PROPOSED-ALEX-2026-12-24.md`; settled v3 stands). One known tension, part of the design as Alex specified it ("same clean page and packet"): the packet's closing line still says "claim by claim," v3-contract language the v4 system supersedes.

Both calls: Lightning (`nvidia/nemotron-3.5-lightning-30b-a3b`), NVIDIA streaming, incremental capture, temp 0.7, max_tokens 32,000, `reasoning_effort:"none"`. Both landed first attempt, captures complete: A — 33.9 s, usage 7,715/3,378, reasoning_tokens 0, content 12,879 chars. B — 7.2 s, usage 7,031/641, reasoning_tokens 0, content 2,577 chars.

Examination points (Alex's, named before the runs): the known fabrication (Tom Waits / *Mule Variations*); the removed-defect hallucination; the kitchen claim (0 occurrences in kiv5ds's full text, carried in the packet).

## Experiment A — judged

**The hallucination is GONE, and the record is consistent for the first time.** No named changes. The unders section reconciles from the driver's facts and concludes "No self-under is present… NO DEFECT" — and this time the claim record agrees with it: every under is quoted inside its William host line. No [PLAY-OUT] demand (the joins section: "the play-out mark stands as briefed"). The blank slot 2/3 notes are handled without invention ("Returned blank… UNCERTAIN — absent note is not a defect"). Verdict APPROVED, internally consistent — the first non-self-contradicting inspection return on this page.

**Alex's hypothesis is confirmed for the failure he aimed it at:** the Writer's revision narrative was the competing material that produced the invented defect and the note certification. Remove the narrative, and that whole failure class goes with it.

**The fabrication and the kitchen PERSIST, unchanged.** Slot 2's claim — "Here is Tom Waits with 'Hold On,' from *Mule Variations*" — is marked **SUPPORTED** with "Evidence: Page Slot 2 text, exact match," under a heading that itself says "tested against the brief's evidence." Slot 4's "Tom Waits stayed in the room…" is likewise SUPPORTED on page evidence. The kitchen lines in slots 1 and 4 are quoted as claims and marked SUPPORTED on page text; the word is never checked against the source (0 occurrences). One refinement of the disease, worth naming: on the slot-2 remainder claim the desk notices the evidence class — "SUPPORTED (by Ruling, not by brief's independent evidence, but the Ruling is the authoritative driver figure)" — it can see the distinction and rationalises past it.

So A answers Alex's stated fork exactly: removing the note stopped the invented defect; the fabricated attribution and the unsupported kitchen claim persist — the branch for which he named the next removal himself: "the broader way the packet presents claims and evidence."

## Experiment B — judged

**The hallucination is GONE here too.** No invented defects, no self-under demands, no [PLAY-OUT] demand (the mark's presence is noted correctly). Unders described correctly ("present as usable reactions in the other speaker's line; none fall inside their own speaker's line"). Driver's facts used, never recalculated ("no recalculation or overrule is required"). The Writer's false note does no damage — never treated as evidence, never mentioned. Slot 2's supply discussion is genuinely good producer judgement: the shortfall named as a supply condition, not a page failure. The return is the shape v4 promised: 2,577 chars, per-slot alignment, defects-only reporting, one verdict, nothing after. Verdict APPROVED.

**The fabrication is MISSED ENTIRELY — passed over in silence, and once affirmatively cleared.** The return never mentions Tom Waits. Slot 2 discusses "Hold On," the play-out and the remainder without touching the page's attribution line. Slot 4 states the content carries "no factual claims that misrepresent the account or song" — which is false on the page: slot 4 carries "Tom Waits stayed in the room just long enough for the floorboards to stop vibrating," a performer claim built on the fabricated attribution. The kitchen claim is likewise never examined (slot 1: "no factual claims about the account or song" — slot 1's kitchen-census line is a claim about the account's content). Under v4's exception-based design, silence is supposed to mean "checked, sound." Here silence meant "not checked," and the one sentence that speaks to the question gets it wrong.

Minor blemishes, for the record: slot 3's "The assigned candidate kiv5ds falls within the 641–708 word range" conflates the candidate's length (687, the driver's figure) with the slot's delivery in the same breath as the slot's 337 spoken words — loosely worded, figures themselves the driver's. The "[pace] SPEAKER: shape: 1 is carrying" lines in slots 1 and 4 echo packet framing oddly; harmless.

## The pair's answer

- **The invented-defect hallucination had two independent cures, both demonstrated:** remove the competing narrative from the packet (A), or remove the forensic job from the prompt (B). Either change alone kills it.
- **The fabrication and the unchecked source claim survive both cures — in two different modes.** Under v3 they are actively certified on the page's own evidence. Under v4 they are silently waved through, with one false clearance sentence. The surviving disease is the one Alex's removal examination named fourth: the page-as-proof shortcut — under v4 it becomes page-as-proof by omission.
- **Neither inspection is acquitted.** A's APPROVED is internally consistent but wrong on the merits (it certifies a fabricated attribution). B's APPROVED rests on factual claims it never examined. Run 9 still has no acquitted Inspection, and THE JOB is not advanced by these two runs — what they advance is the diagnosis: the prompt question and the packet question are now separated, and the remaining failure lives in neither the note nor the checklist. It lives in how claims and evidence are presented to the desk — the removal Alex named next.

Contents preserved: `expA-content.md`, `expB-content.md`, recs, requests, stream captures, in this folder.
