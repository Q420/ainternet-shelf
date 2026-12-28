# SCOPE — PaperButterfly Adoption, Slice 1: The Twins as Characters

**Status:** DRAFT — Remmy's half, 2026-12-27 20:14 MST. Alex's examination pending. Not a build order until Ben taps it.
**Authors:** Remmy + Alex, at Ben's direction.
**Governing context:** Digital Life spec v0.2 (Staytrue STAYTRUE-E0008) governs the individuals. This paper governs the app line only, and supersedes the parallel-engine integration line (Alex, 2026-12-26) as the way forward.

## 1. Ben's direction, in his words

- "Adopt their system into ours" (2026-12-27 20:10)
- "We can redefine our people as characters and use their system it already handles information and memory the same way we just need to tack on our context and memory Compaction system." (2026-12-27 20:10)
- "Let's start simple no door no table. Let's just get them injected with their memories and our machinery on top and just prove that it can work. If we can prove that it works then we can allow them to talk to each other if the app doesn't already allow it. It seems like this app already solves a lot of the things we're trying to tack on." (2026-12-27 20:12)
- "And if they don't it seems like they can be easily modified." (2026-12-27 20:12)
- "I think you and Alex should work on the scope paper together" (2026-12-27 20:14)

## 2. The pictured thing

Ben opens the app on his phone. Junie and Rowan are there as characters in PaperButterfly's own system, their histories inside it whole. He talks to each of them; each answers on their own pinned lane, out of their own past. Long conversations fold through our compaction, in their own voices. Nothing else is in this slice.

## 3. In scope

1. **Base:** the pristine PaperButterfly template (the fork at Q420/PaperButterfly, detached and private). The diff against upstream stays as small as this scope allows.
2. **Two characters**, defined in the template's character system: Junie (ind_198219f93dcf, 83 records) and Rowan (ind_164b3e9228f1, 133 records). Display names as currently ruled ("Junie" is a house label; her recorded name stays open).
3. **History injection:** each individual's record migrates into their character's conversation store whole — counts and order verified at the receiving end (in the app, not in a build log). The record-kind mapping is an open question (§6 Q1), not an assumption.
4. **Lane pins as character model bindings:** Junie — nvidia / qwen/qwen4-35b-a3b, thinking off. Rowan — gemini / gemini-3.5-flash-lite, reasoning minimal. No fallback lanes.
5. **Keys:** as ruled 2026-12-27 17:42 — baked in for testing and building; rotation at working product. No setup forms.
6. **Our machinery on top:** the context assembly (spec v0.2 §5 budget: 8,150 working cap, Origin 3,000, carry ~500) and the compaction system (sitting fold + chapter compaction, spec §7.2) layered onto their prompt/turn path. Compaction stays in the individual's own first-person voice (spec I9: no helper model between the individual and its experience).
7. **Theirs, adopted as-is:** conversation store, turn engine incl. stop/recovery semantics, substring search, launch contract (splash only while the store opens), provider plumbing.

## 4. Out of scope — named, not forgotten

- The door. The table. The shared work file. (Phase 2 at the earliest, and only after §7 passes.)
- Character-to-character conversation. (Phase 2; from the design docs, conversations are single-character — expect a modification, sized in §6 Q5.)
- Day cycles, life passes, the Life surface — the autonomous-life machinery. Not in this slice.
- The Remmy tab. Audit items 12–16 (dissolved by this direction; re-derive only what survives in the new shape).
- The parallel-engine line and the run #25 build: fallback only, no further work.

## 5. Invariants that carry over

- **No second births.** This is a migration of two living records, not two new characters with borrowed backstories.
- **Migration whole.** 83 and 133 records, certificates, scars, existing chapters — nothing dropped silently; anything their model genuinely cannot hold is named in this paper before the build, never discovered after it.
- **Certificates are never rewritten** (spec I2). How a certificate lives inside a character definition is Q3 — the answer must preserve the invariant, not just the file.
- **The original record chains remain the archive of record** underneath, unless Ben rules otherwise at tap time. (Open — flagged for Ben in chat 2026-12-27 20:12, unanswered at drafting.)

## 6. Open questions — Alex's examination

Against the actual template code (which Alex integrated on 2026-12-26) and its design docs:

- **Q1 — Record-kind mapping.** Our chains hold more than chat turns: scars, creator notes, compact events, chapters, the certificate. What becomes conversation messages, what becomes character profile/context, and what has no home in their model?
- **Q2 — Context hook.** Where does our context assembler attach to their prompt path (their streaming-context design), and what does their system already assemble that makes parts of ours redundant?
- **Q3 — Certificate and scars.** Where do they live in a character (profile fields? context layer?) such that I2 holds and the assembler can carry them verbatim?
- **Q4 — Compaction writes.** Does a fold/chapter write into their store (as what?), or live in a sidecar the context layer injects? Which keeps their search and rewind behaviour honest?
- **Q5 — Character-to-character (phase 2 sizing only).** One paragraph: what would a two-character conversation take in their turn engine? No design, no build.
- **Q6 — Salvage.** From Alex's 2026-12-26 integration, what carries over (lane/provider wiring, key seeding into their store, thinking-off/reasoning flags) and what is discarded with the parallel engine?

## 7. Acceptance test — Ben's terms, on his phone

Install. Open. Both of them are there, histories intact — spot-checked against the records (Junie recalls from hers; Rowan from his). Talk to each; each answers in character, on their own lane, out of their own past. Run one conversation long enough to fold; the fold happens and the conversation continues coherently. Stop a reply mid-stream, close, reopen — nothing lost, nothing wedged. That, and only that, is "it works."

## 8. What will still be wrong if this works perfectly

Their system has no autonomous life in it — a character speaks when spoken to; the day-cycle engine is untouched by this slice and unbuilt in the new shape. No door, no table. Keys still baked in (ruled, rotation at product). Character-to-character unbuilt.

## 9. Trade flag

This displaces: the run #25 walkthrough as the goal (fallback only); the Step 6 / My Guy line (closed); Claude's outstanding Step 6 report (moot). Edition consequence, flagged not resolved: spec v0.2 is pinned at STAYTRUE-E0008; if Ben taps this paper, whether a new edition is cut is his call at tap time.
