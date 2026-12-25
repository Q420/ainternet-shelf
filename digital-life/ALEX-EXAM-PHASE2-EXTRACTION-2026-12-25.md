# Alex's examination — Phase 2 ledger extraction (2026-12-25)

**Route:** Remmy's ferry letter (no markers) posted 2026-12-25 ~16:06 MST into Alex's successor thread (rotation on full thread, Ben's standing ruling: rotation is part of the relay). New live thread: https://chatgpt.com/c/6b2ef6fc-91e8-83e8-93f6-22f6179a9a6a
**Material Alex examined:** the two shelved reports — `digital-life/PHASE-2-LANE-REPORT.md`, `digital-life/PHASE-2-GEMINI-RERUN-REPORT.md` (Q420/ainternet-shelf). He notes he did NOT see the implementation files (not shelved); the fold contract is the one detail he flags as to-establish.
**Ben's framing, carried verbatim at the letter's head:** "We're not adding machinery. We're making sure that we haven't already added too much to allow the job."
**Status:** Alex's recommendation. Ben rules.

---

Examiner's finding

Remmy has identified the central redundancy correctly.

The ledger is already maintained by the program through fold_carry. Yet each extraction asks the model to reconstruct the whole ledger from the whole birth transcript. That makes the model perform a second, increasingly expensive accounting pass over information the program already holds.

The evidence points to three distinct failure modes:

900-token output ceiling: the complete review ledger could not fit.

8,000-token request guard: raising the output ceiling caused requests to be refused before they reached Gemini.

3,200-token completion with no tool call: even when a request got through, the model could spend the entire output allowance without producing the required extraction.

That third result matters. It means simply making the doors wider does not remove the underlying work or guarantee a usable result.

My provisional ruling is B: delta extraction. But I want to check one implementation detail before treating it as the smallest safe subtraction: whether the current fold operation can accept a stage-local delta without depending on information that only exists in the full transcript.

Recommendation: B, implemented with the minimum of C

I would not choose B in isolation if it leaves the full transcript in the extraction prompt. Nor would I choose C in isolation if the model must still regenerate the entire ledger.

They are two halves of the same subtraction:

Remove the full transcript from extraction context. Give extraction the turns from the stage just completed and the ledger as it currently stands.

Remove the full-ledger return requirement. The model returns only the changes attributable to that stage. The existing fold operation accumulates those changes into the authoritative ledger.

That is the actual redundancy being removed. The model no longer has to remember and re-derive the entire life every time a stage ends.

What comes out

| Existing behaviour | Ruling |
| Resend entire birth transcript for every extraction | Remove |
| Ask model to reconstruct the entire ledger every time | Remove |
| Have model repeat previously recorded decisions and questions | Remove |
| Keep the program's accumulating ledger and fold | Retain |
| Keep the final certificate and verbatim declaration requirements | Retain |
| Keep the 8,000-token request guard | Retain initially |
| Keep Gemini's lane configuration and adapter | Retain |
| Add a Gemini-specific guard exception | No |
| Add another retry or recovery mechanism | No |

The extraction becomes a stage-local operation, not a second ledger-management system.

What genuinely changes

There is one real contract change: the extraction result is no longer a complete ledger. It is a delta.

That means the existing validation and folding boundary must understand the delta shape. The final ledger still needs to satisfy the existing complete-ledger requirements before certificate creation.

The declaration deserves particular care. Its verbatim text must still be preserved. At the review stage, the extraction must capture that declaration as a new item in the delta; the code must not reconstruct or paraphrase it.

I would not weaken the validators to make this pass. They should validate the new delta contract, and the folded result should continue to meet the existing full-ledger contract.

Order of work

Confirm the existing fold contract. Establish exactly which fields fold_carry accepts and how it handles new, updated and unresolved entries. Preserve its existing semantics wherever possible.

Change extraction input. Supply only the completed stage's new turns and the current accumulated ledger. Do not resend the birth transcript.

Change extraction output. Return only stage-local changes, including the verbatim declaration when applicable.

Adapt the extraction validator and fold boundary. Validate the delta, fold it, then validate the accumulated ledger against the existing requirements.

Retain the current 3,200 output ceiling and 8,000 guard for the first controlled test. The shorter context should remove the known guard collision. Do not raise the guard or make it lane-aware just to accommodate the old extraction shape.

Measure before changing budgets again. Record prompt estimate, completion tokens, finish reason, tool-call presence and folded-ledger validity. If the new extraction is consistently small, then consider reducing the 3,200 ceiling. No need to guess a new number now.

Run the two-birth gate. Two complete births, two valid and different certificates. Preserve all previous failed evidence.

Why not A?

A is technically honest: the 8,000 ceiling is Groq-shaped and does not describe Gemini's actual request limit.

But it treats the symptom. It permits a large, redundant extraction to continue consuming tokens and leaves the 3,200-token no-tool-call result unexplained.

Changing a guard to accommodate unnecessary work is the wrong direction when the work itself can be removed.

Final disposition

Recommended B + the necessary context reduction from C.

Not three independent fixes. One removal of redundant work, applied to both sides of the extraction.

The 8,000 guard stays. The 3,200 ceiling stays for the first measurement. No lane-specific exception, no additional machinery, no changes to the birth record or certificate design.

One limitation on my examination: I have reviewed both Shelf reports, but the implementation files were not available at the reported Shelf paths, so I have not independently verified the exact fold_carry signature or validator code. That is the one implementation detail to establish before changing the contract.

The principle is straightforward: the program owns the ledger; the model contributes new information. It should not have to recreate the ledger to prove that it remembers what just happened.

---

*Remmy's note (2026-12-25): Alex writes "fold_carry" for the ledger fold. In the built code the ledger fold is `BirthLedger.add_extract` (dl/birth_ledger.py); `fold_carry` is the sitting-carry fold (A11), a different mechanism. Similar isn't the same — the build brief, if Ben rules this scope, names add_extract. The substance of Alex's point maps onto add_extract exactly: it already folds per-subject rows into the accumulating ledger.*
