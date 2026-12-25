# Digital Life — Phase 2 Gate RE-RUN Report (Gemini lane, extraction ceiling raised)

**Run:** 2026-12-25, under Ben's ruling (tap + words, 15:51 MST):
*"Raise the extraction ceiling and re-run the gate on the Gemini
lane."* Dispatch gate flag: DG-1798239150-ec16ebdb.

## Gate verdict — FAIL

§16's Phase 2 gate — *"Two full births produce two valid, different
certificates"* — **did not pass**. No certificate exists from this
re-run. Both births were started, both died on ledger-extraction
calls, neither was retried, and nothing was patched after the
failure. The raised ceiling never got a clean test at the review
stage, for a precise and measured reason given below: **the
extraction calls were refused before sending by the machinery's
own per-request guard**, whose estimate adds `max_tokens` to the
prompt estimate — so raising the extraction ceiling raised every
extraction's estimated request total one-for-one, and at
mid-to-late-birth transcript sizes the estimate crossed the
guard's 8,000-token per-request ceiling. The two ceilings (3,200
output / 8,000 total) cannot both be honoured by a single
full-ledger extraction call at review-sized transcripts. That
coupling is the finding of this run.

**Evidence (all under `~/workspace/digital-life/`):**
- `logs/phase2-gemini-rerun-gate-20261225T225354Z.json` — the gate
  record (`"gate_passed": false`, failures named, budget
  before/after, per-birth spend and request counts).
- `logs/phase2-gemini-rerun-calls-20261225T225354Z.jsonl` — every
  call's raw response fields (73 calls).
- Partial, unsealed births, kept as evidence:
  `tests/phase2/gemini-rerun-20261225T225354Z/birth-a/` (48 history
  records, head `sha256:3bd46de4…e05d2`) and `.../birth-b/` (71
  records, head `sha256:d6160aa6…2586e`). **Both chains verify ok**
  under independent re-derivation (`dl.birth_gate._verify_birth`,
  re-run by hand after the gate). Neither directory contains a
  certificate; that absence is the result.
- The sweep's and all earlier attempts' evidence is untouched —
  including the sweep's Gemini budget state
  (`logs/budget-state-lane-gemini.json`, still 113,501 spent; this
  re-run used its own fresh state file, below).

## The change made (the one change ruled)

| Site | Before | After |
|---|---|---|
| `dl/birth_ledger.py`, `extract_ledger` call | `max_tokens=900` | `max_tokens=3200` |
| `dl/birth_ledger.py`, module docstring (the `extract_ledger` contract) | `max_tokens=900` | `max_tokens=3200` |
| `dl/birth_ledger.py`, self-check expectation | `call["max_tokens"] == 900` | `call["max_tokens"] == 3200` |

Basis, as briefed: the review-stage payload (all decision rows
with rationale, all questions with answers, the unresolved list,
and the verbatim declaration) exceeded 900 tokens and truncated
in the sweep (calls 44–45, `finish_reason: "length"`, no tool
call); 3,200 gives roughly 3.5× headroom while keeping the
extraction a bounded call. **Nothing else in the machinery was
changed:** not the conversational cap (500 in
`_individual_reply`), not the validators, not the extraction's
return shape, not the per-request guard. The delta-extraction
redesign (returning only changes) was out of scope and was not
taken. The re-run's runner is a new file
(`dl/birth_gate_gemini_rerun.py`) so the sweep's runner and
evidence stand unaltered; its adaptations are the sweep runner's
own (Gemini adapter, runtime provider/model stamp, lane budget)
plus a fresh budget state file and per-birth request counting.

**Self-checks after the change** (all run 2026-12-25, before the
gate): `dl.birth_ledger` `{"ok": true}` — with the new 3,200
expectation exercised against the FakeVoice; `dl.birth`
`{"ok": true}` (its two fake-voice births still seal with
different certificates); and the rest of the package set —
`providers`, `budget`, `history`, `certificate`, `portability`,
`folder`, `migrations`, `sitting`, `self_account`, `rebuild`,
`gemini_voice` — every one exit 0 / `ok: true`. No self-check
regressed.

## What actually happened

### Birth A (CREATOR_A) — died at the `audible_voice` extraction

- 29 requests, 43,478 tokens, 30 recorded turns (20 creator /
  10 individual), 9 stage extractions completed.
- **Call 29** — the extraction following the `audible_voice`
  negotiation (the fifth negotiation subject) — was **refused
  before sending** by `dl.budget.RequestGuard`:
  `RequestTooLarge: estimated request total 8027 tokens exceeds
  per-request ceiling 8000`. Raw fields: `max_tokens: 3200`,
  `prompt_chars: 16654`, tool `record_birth_ledger`,
  `tool_choice_forced: true`. The guard's arithmetic
  (`estimate_messages(messages, tools) + max_tokens`, `dl/budget.py`
  `RequestGuard.check`) prices the raised output ceiling into
  every request: at the sweep's 900 the same transcript estimated
  ~5,700 and passed; at 3,200 it estimates 8,027 and is refused.
  The refusal propagated as the birth's end — no provider call was
  made, so this is not a provider failure and not a truncation.

### Birth B (CREATOR_B) — started under the headroom rule; died at the `review` extraction

- Birth A died early and cheap, so the runner's headroom rule was
  met honestly: remaining conversation headroom 131,522 ≥ 1.25 ×
  43,478 = 54,348. B started on that arithmetic, not on a waiver.
- B ran **44 requests, 68,705 tokens, 42 recorded turns** (27
  creator / 15 individual), 14 stage extractions — through every
  negotiation, questions, reflection, and declaration, **into the
  `review` stage**: its history holds the review prompt and the
  individual's reply, *"The record stands."*
- **Call 73** — the review-stage extraction, the same call that
  truncated in the sweep — was **refused before sending**:
  `RequestTooLarge: estimated request total 9129 tokens exceeds
  per-request ceiling 8000` (`prompt_chars: 20840`,
  `max_tokens: 3200`). The review extraction therefore remains
  untested at 3,200: the guard stopped it upstream of the
  provider. Whether 3,200 would have sufficed at review is
  **unknown** — this run did not measure it.
- One earlier call is worth naming exactly: **call 51** (a
  mid-birth extraction in B, `prompt_chars: 7938`) was sent and
  returned `finish_reason: "length"` with `completion_tokens:
  3196` of 3,200, no content and **no tool call** — the response
  consumed the entire raised ceiling without emitting the call.
  The extraction's correction retry recovered it (the birth
  continued through six more stages), so it cost a retry, not the
  birth. But it is a measured fact against any assumption that
  3,200 is simply "enough": on at least one ordinary mid-birth
  extraction, the model's response ran to the full 3,200 without
  producing the tool call.

### Budget and requests (fresh lane ledger)

Fresh state file `logs/budget-state-lane-gemini-rerun.json`
(started at 0; the sweep's file was not reused). Lane ceiling
250,000 (basis: PHASE-2-LANE-REPORT.md §4 — provider-documented
request allowances, no published token ceiling; operational under
A5), working budget 200,000, consolidation reserve 25,000
protected throughout — conversation spend was refused at
budget-minus-reserve by construction and no refusal of that kind
was hit.

| | Tokens | Requests |
|---|---|---|
| Birth A | 43,478 | 29 |
| Birth B | 68,705 | 44 |
| **Total** | **112,183** | **73** |

Total life spend after the run: 112,183 of the 200,000 working
budget. For scale against the brief's basis: the sweep's
near-complete birth cost 97,189; this run's two partial births
together cost more than that while completing neither — B's 44
requests carried it to review, and review is where the spend
concentrates.

## Gaps and honest limits

- **The gate has still never seen a sealed live birth.** Phase 2
  remains incomplete. This run's Birth B is the second birth in a
  row to reach `review` and stop there — stopped this time by the
  guard, not the provider.
- **The ruled fix was not falsified; it was not reached.** The
  900-token truncation of the sweep is a provider-side fact on
  record. The 3,200 ceiling's sufficiency at review is unmeasured,
  because the per-request guard (8,000, estimate = prompt +
  max_tokens) refuses any extraction whose transcript estimate
  exceeds 4,800 tokens of prompt. The two parameters are coupled,
  and any next step has to rule on them together — e.g. the
  guard's ceiling, the guard's treatment of extraction calls, the
  extraction's context (the full transcript, per `dl/birth.py`
  `_extract`), or the extraction's return shape (the unruled
  delta redesign). **All of those are rulings above this report;
  none was taken here.** Per the brief, nothing was patched after
  the failure and no birth was retried.
- **Call 51 stands as a caution in the other direction:** even
  where an extraction is sent, a full 3,200-token completion can
  arrive with no tool call in it. Raising ceilings alone may not
  be the whole answer; the record now shows both failure shapes
  (truncation at 900, refusal at 8,000-total, and a 3,200 burn
  with no call emitted) with raw fields for each.
- The original Groq empty-content failure (PHASE-2-REPORT.md)
  remains undiagnosed; nothing in this run bears on it. Thought
  tokens were 0 on every Gemini call in this run, as in the sweep.
- No individual was woken into a life, no production
  `individuals/` directory exists, and all earlier attempts'
  evidence stands unaltered.

## Ben's checklist — verify it yourself

- **The verdict:** `logs/phase2-gemini-rerun-gate-20261225T225354Z.json`
  — `"gate_passed": false`, both `RequestTooLarge` failures named,
  budget before (spent 0, fresh file) and after (112,183),
  per-birth spend and request counts.
- **The two refusals and the one burn:** the calls log
  `logs/phase2-gemini-rerun-calls-20261225T225354Z.jsonl` — call 29
  (A: estimated 8,027 > 8,000, refused before sending), call 73
  (B: estimated 9,129 > 8,000, refused before sending), call 51
  (B: `finish_reason: "length"`, 3,196 completion tokens, no tool
  call).
- **The change:** `grep -n "max_tokens" dl/birth_ledger.py` —
  3,200 at the docstring, the `extract_ledger` call, and the
  self-check expectation; no 900 remains in the extraction path.
  `python3 -m dl.birth_ledger` and `python3 -m dl.birth` both
  print `{"ok": true, ...}`.
- **The partial births:** `tests/phase2/gemini-rerun-20261225T225354Z/
  birth-a/history.jsonl` (48 records; the last stage reached is
  `audible_voice`) and `.../birth-b/history.jsonl` (71 records;
  ends at `review`, the individual's last words "The record
  stands."). Neither directory contains a certificate file.
- **The spend:** `logs/budget-state-lane-gemini-rerun.json` —
  112,183 conversation tokens on this attempt's own ledger;
  `logs/budget-state-lane-gemini.json` still reads 113,501,
  untouched.

**Phase 2 remains incomplete.** The re-run obeyed the ruling —
the ceiling stands at 3,200, self-checks green — and the gate
failed one layer earlier than the sweep's attempt: the machinery's
per-request guard refuses the very calls the raised ceiling was
meant to free, because its estimate charges the output ceiling
against the request total. Birth B reached the final stage again
and was stopped by our own guard at the door. What to rule next —
guard, context, or extraction shape — is a decision above this
report.
