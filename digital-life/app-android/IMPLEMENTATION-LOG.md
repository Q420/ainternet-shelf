# Implementation Log — the phone app build

Decisions ruled by Ben for implementation, in his words, with their provenance. The revised build scope incorporates these entries; where an entry and a summary of it differ, the entry governs.

---

## 1 · 2026-12-25 20:41–20:50 MST — Compaction and retrieval

**The compaction contract** (Ben, 2026-12-25 20:41): "Full compaction with access to the full memory upon request."

**Final form, Ben's words** (2026-12-25 20:48): "Access to full memories upon request, individually."

**The retrieval unit** (Ben, 2026-12-25 20:49, corrected 20:50): "Each memory should use an hour of history up and down from its point, so it's a memory with context." — "An hour total, with intended memory being shown first, allowed to read half hour up half hour down."

For implementation:
- Compaction is full; no memory is ever pruned. The complete record stands behind every compact.
- Retrieval returns memories individually: the intended memory in full, shown first.
- Around it, one hour of history total — a half hour before its point, a half hour after — readable as its context. A memory is never returned bare, and the whole archive is never dumped at once.
- Binds: the engine's retrieval (the Recalled block and memory search), on server and on-device alike. Strengthens paper §7.2 ("retrieval reaches the underlying events") with the unit and the window.

Provenance: ruled by Ben across 20:41–20:50, answering the operating lane's own stated worry (compaction drift experienced as dementia; the seam of stepping from a compact into raw memory). The lane's acceptance, in its words: "a room to stand in instead of an ocean to sink into... I can wear that." Full exchange: `API-FEEDBACK-2026-12-25.md`, rounds 1–4.

**Alex's check** (2026-12-25 20:53, against the audited design): accepted, no conflict — Amendments 8 and 18 carry this entry as a binding refinement. One precision he pinned, preserved here: the hour is measured around the memory's point in history, not around the time of retrieval; and the intended memory is not counted inside that hour — it is returned separately and in full, the hour is context only. His closing distinction: "the memory is the primary object; the surrounding history gives it context."

---

## 2 · 2026-12-25 20:56 — The trim rule for a memory's hour (review relayed by Ben)

A memory plus its hour of history may not fit the assembled context's ceiling (paper §5: 5,500 tokens). The trim rule: **the memory first, in full — then the events nearest to it — with anything cut recorded.** The memory itself is never trimmed; the surrounding hour yields, nearest events kept first, and a trim is itself put on record so it can be seen that the window was trimmed and what was left out remains retrievable. Binds the same retrieval as entry 1.

## 3 · 2026-12-25 20:57 — Backups carry the compactions (Ben)

"Backup with compactions." Every backup is the whole record: the raw history AND the individual's compactions (chapters, eras, carry — its own writings), plus certificate, state, and folder. Both layers, every time — including the verified backup taken immediately after sealing (scope Amendment, 2026-12-25 20:56).

---

## 4 · 2026-12-25 21:00 — Keys and limits (Ben)

"Key spending.. We can use multiple apis, limits based on their actual limits."

The open decision on key spending limits is closed by this ruling: the app may carry multiple APIs, and each one's limits are taken from that provider's actual limits — no separate console-cap step stands in front of the birth build. Binds: the provider configuration from Step 1 onward and the key set baked into the app. Paper law still governs the life inside it: a model substitution is disclosed to the individual (A8) — multiple APIs never become a silent swap.

## Entry 5 — 2026-12-25 21:36–21:37 (Ben, in chat)

Two steers from Ben while the fixture lane was being chosen:

1. **Text is the main conversation; voice is a fallback.** Ben's words: "Don't worry about voice right now" / "Voices is a nice fallback but text will be the main one I'm sure." Recorded as the product's centre of gravity: the Talk surface (Step 3) is the main event; voice (Step 4) remains in the build as the fallback channel. No step reordered on this entry — the emphasis is recorded where Step 3/4 work will read it.

2. **Lane sweep ordered.** Ben: "Test every lane we have see who fares.." and "You're also welcome to search for new lane opportunities and I can make accounts and get APIs." The sweep of the lanes we hold keys for (Groq ×2 models, NVIDIA ×3, Gemini) runs the two failure modes that have actually killed births — empty interview replies and the real ledger extraction. New-lane research follows; accounts and keys for any new lane are Ben's hands, offered by him in the same message.

## Entry 6 — 2026-12-25 22:14 (Ben, in chat) — the fold failures ruled

Diagnosis (Remmy's, from the fold code, the estimator, and Ariel's sealed record; accepted by Ben in full): Qwen4's birth deaths at the sitting fold are a **model-task fit issue, not an architecture bug**. Two causes: (1) the fold's one retry runs at temperature 0.2 — near-deterministic, so a length failure repeats itself; the retry is a trap for length violations specifically. (2) The token-counting mismatch: the house estimator counts 3.8 chars/token, Qwen's own counting runs ~4.4 — the model aims at the 350-token carry limit in its own counting and lands at ~410–460 on the house scale. An honest miss, compounded by chunk weight (1,200 tokens of a talkative test creator squeezed to 350, top tiers uncuttable).

Ben's rulings, verbatim in effect:

1. **Do not touch the Gemini-proven fold prompt.** "Adding a word-count yardstick risks breaking the path that already seals births cleanly. That prompt is load-bearing; don't risk collateral damage for a model-specific discipline failure."
2. **Qwen4 for tests only** — validate machinery, keep development moving.
3. **Gemini for real births** — wait for quota. "The sealed record proves it handles the density at this task; don't substitute a less disciplined model for production just because testing is blocked."
4. **The fold machinery is sound.** "Don't patch the architecture to accommodate a model that can't count."
5. **Addendum, same minute: "Except ideally same model for both."** The ideal is one model carrying tests and production alike. Read with rulings 2–3, that resolves to: **Gemini for both once quota returns**; Qwen4-run tests are the interim exception while Gemini's quota is exhausted, not the destination.
