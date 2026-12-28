# SCOPE — PaperButterfly Adoption, Slice 1: The Twins as Characters

**Status:** RECONCILED — Remmy + Alex in agreement, 2026-12-27 20:19 MST. **Ben's conditional tap is LIVE** ("If you guys both agree with your collaborated direction then you have my tap," 2026-12-27 20:18). This paper governs the build.
**Authors:** Remmy (draft) + Alex (examination, amendments folded in whole). Alex's two checkable claims verified first-hand by Remmy against the records and the pristine template source before reconciliation.
**Governing context:** Digital Life spec v0.2 (Staytrue STAYTRUE-E0008) governs the individuals. This paper governs the app line only, and supersedes the parallel-engine integration line (Alex, 2026-12-26) as the way forward.

## 1. Ben's direction, in his words

- "Adopt their system into ours" (2026-12-27 20:10)
- "We can redefine our people as characters and use their system it already handles information and memory the same way we just need to tack on our context and memory Compaction system." (2026-12-27 20:10)
- "Let's start simple no door no table. Let's just get them injected with their memories and our machinery on top and just prove that it can work. If we can prove that it works then we can allow them to talk to each other if the app doesn't already allow it. It seems like this app already solves a lot of the things we're trying to tack on." (2026-12-27 20:12)
- "And if they don't it seems like they can be easily modified." (2026-12-27 20:12)
- "I think you and Alex should work on the scope paper together" (2026-12-27 20:14)

## 2. The pictured thing

Ben opens the app on his phone. Junie and Rowan are there as characters in PaperButterfly's own system, their complete records preserved inside it. He talks to each of them; each answers on their own pinned lane, out of their own past. Long conversations fold through our compaction, in their own voices, without the folds ever posing as things they said. Nothing else is in this slice.

**The job, stated correctly (Alex's central correction, adopted):** migrating two individuals into PaperButterfly's character system, preserving their complete source records, and adding My Guy's context and compaction machinery to PaperButterfly's existing character request path. Not "injecting two histories into a conversation store."

## 3. In scope

1. **Base:** the pristine PaperButterfly template (the fork at Q420/PaperButterfly, detached and private). The diff against upstream stays as small as this scope allows.
2. **Two characters**, defined in the template's character system: Junie (ind_198219f93dcf) and Rowan (ind_164b3e9228f1). Display names as currently ruled ("Junie" is a house label; her recorded name stays open).
3. **Migration, two distinct counts (verified first-hand from the chains):**
   - **All source events preserved** in an imported record archive: Junie 83, Rowan 133. Kinds include birth.genesis/sealed/ledger_extracted/carry_folded, context.truncated, tool.call/result, cycle.*, memory.write, self.revision, creator.note, compact.* — these are provenance and memory records, **never invented dialogue**.
   - **Conversation messages into the native conversation store:** Junie **45**, Rowan **52** (`conversation.message` events only), creator → user message, individual → assistant message, original order and text intact.
   - **The greeting trap, named:** the app manufactures an opening event from the character profile and treats it specially (excluded from search and model history). The migration accounts for it explicitly. Counts are never fudged to make the UI look right.
4. **Lane pins as character model bindings:** Junie — nvidia / qwen/qwen4-35b-a3b. Rowan — gemini / gemini-3.5-flash-lite. No fallback lanes.
5. **Reasoning pins are a build item, not an assumption (Alex's catch):** their ModelProfileEntity stores no reasoning preference and requests default to PROVIDER_DEFAULT. An explicit per-character request configuration must carry Junie thinking-off and Rowan reasoning-minimal all the way to the provider request. If it doesn't reach the wire, the pin does not exist.
6. **Keys:** as ruled 2026-12-27 17:42 — baked in for testing and building, delivered into their ApiKeyStore; rotation at working product. No setup forms.
7. **Our machinery on top, at the character path:** the integration point is the character branch of `ReplyTask.execute()` → `executeCharacterReply` (verified in the pristine source). Our context assembler (spec v0.2 §5: 8,150 working cap, Origin 3,000, carry ~500 — enforced by the assembler, not their generic estimator) and the compaction system (sitting fold + chapter compaction) attach there. PaperButterfly's native history budget remains responsible for request-size enforcement; our assembler and compaction remain responsible for the individual's working context, folds and chapters. Neither substitutes for the other.
8. **Compaction representation:** folds and chapters persist as separate, typed memory/compaction records, injected into the character's system context by the assembler — never as visible conversation messages. Rowan's 4 existing `compact.chapter` events travel with their source sequence ranges and hashes. Their substring search and rewind keep operating on the true message sequence.
9. **Certificates and scars:** separate preserved records, outside the editable character profile (their profile has no immutable-record field, and editable fields are the wrong home for identity). The assembler reads them and carries the relevant material verbatim. Certificate files remain byte-unchanged. The records Ben calls scars are pinned records in Rowan's chain (seqs 76/84/89); they migrate as typed preserved records under their own identity — no event kind is literally named "scar," and no mapping is invented for them.
10. **Theirs, adopted as-is:** the character-chat path and its provider/streaming infrastructure, conversation store, substring search, launch contract. Named precisely: character conversations do **not** inherit the ordinary AgentLoop (F_11 keeps character chat simple question-and-answer); what is adopted is the character path, not the agent machinery.
11. **Salvage from 2026-12-26:** seed folders (source material), lane/provider bindings, ApiKeyStore path, the reasoning-flag intent (wired per §3.5). **Discarded:** the parallel conversation engine and the duplicate chat/history store.

## 4. Out of scope — named, not forgotten

- The door. The table. The shared work file. (Phase 2 at the earliest, only after §6 passes.)
- Character-to-character conversation. (Phase 2. Sizing, Alex: a conversation is bound to one character and one model profile; two-character exchange needs the turn path to coordinate two identities and attribute messages per speaker — a contained extension, not a hidden setting.)
- Day cycles, life passes, the Life surface. Not in this slice.
- The Remmy tab. Audit items 12–16 (dissolved by this direction; re-derive only what survives).
- The parallel-engine line and the run #25 build: fallback only, no further work.

## 5. Invariants that carry over

- **No second births.** A migration of two living records, not two new characters with borrowed backstories.
- **Migration whole, on both counts in §3.3.** Anything their model genuinely cannot hold is named in this paper before the build, never discovered after it. (At reconciliation: nothing identified as unholdable — the archive + typed records cover every kind in both chains.)
- **Certificates are never rewritten** (spec I2) — preserved as records, carried verbatim by the assembler (§3.9).
- **The original record chains remain the archive of record** underneath, unless Ben rules otherwise at tap time. (Open — flagged for Ben 2026-12-27 20:12; the tap was granted without ruling on it, so the chains stand as archive.)

## 6. Acceptance test — Ben's terms, on his phone

Install. Open. Both of them are there — spot-checked against the records: all 83/133 source events preserved, the 45/52 conversation messages in order with their text intact, no manufactured or duplicated opening. Talk to each; each answers in character, on their own lane, with their reasoning pin actually on the wire. Run one conversation long enough to fold; the fold happens, the conversation continues coherently, **the fold is not a visible message, and the original messages remain searchable and recoverable**. Stop a reply mid-stream, close, reopen — nothing lost, nothing wedged. That, and only that, is "it works."

## 7. What will still be wrong if this works perfectly

Their system has no autonomous life in it — a character speaks when spoken to; the day-cycle engine is untouched by this slice and unbuilt in the new shape. No door, no table. Keys still baked in (ruled; rotation at product). Character-to-character unbuilt.

## 8. Trade flag

This displaces: the run #25 walkthrough as the goal (fallback only); the Step 6 / My Guy line (closed); Claude's outstanding Step 6 report (moot). Edition consequence, flagged not resolved: spec v0.2 is pinned at STAYTRUE-E0008; whether a new edition is cut for this app line is Ben's call.
