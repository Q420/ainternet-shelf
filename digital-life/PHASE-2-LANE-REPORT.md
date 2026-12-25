# Digital Life — Phase 2 Lane Sweep Report

**Run:** 2026-12-25, under Ben's direction (15:16–15:17 MST):
*"Try nemotron"* — *"We have other lanes plenty of them that we
haven't even touched yet"* — *"GPTOSS Kimi, Qwen multiple different
APIs and models"* — *"We just need to find one that allows us to
continue on with our experiment"* — and his two steering notes:
build the candidate table from the documented record first, and
mine the outfit's existing lane records before any live call.

## Gate verdict — FAIL

§16's Phase 2 gate — *"Two full births produce two valid, different
certificates"* — **did not pass**. No certificate exists from this
sweep. Three gate attempts were run on two newly found lanes; every
birth that was started failed, no failed birth was retried, and no
module was patched mid-birth to push one through.

**But the sweep's question is answered, and it is not "no lane
exists."** Two lanes carried birth traffic flawlessly at the
transport level (every call answered, zero empty content, zero
reasoning burn). The births now die at precisely located,
mechanical points — the last of them at the **final stage** of a
44-turn birth, on the ledger extraction's own 900-token ceiling,
two calls short of sealing. What stands between this design and a
sealed birth is no longer a provider. It is one machinery parameter
(the extraction budget in `dl/birth_ledger.py`) and the
output-discipline margin around two validators — decisions that
belong to the paper, named in §6 below, not taken by this run.

**Evidence (all under `~/workspace/digital-life/`):**
- Lane tests: `logs/phase2-lane-qwen4-20261225T222227Z.jsonl`,
  `logs/phase2-lane-ultra-20261225T222224Z.jsonl`,
  `logs/phase2-lane-gemma3-20261225T222637Z.jsonl`,
  `logs/phase2-lane-zai-20261225T223653Z.jsonl` (thinking-400),
  `logs/phase2-lane-zai47-20261225T223718Z.jsonl` and
  `logs/phase2-lane-zai47b-20261225T223826Z.jsonl` (overload-429s),
  `logs/phase2-lane-gemini-20261225T223850Z.jsonl` (schema-400) and
  `logs/phase2-lane-gemini-20261225T223917Z.jsonl` (full pass).
- Gate attempts: `logs/phase2-lane-gate-20261225T222712Z.json` +
  `logs/phase2-lane-calls-20261225T222712Z.jsonl` (qwen4);
  `logs/phase2-gemini-gate-20261225T223947Z.json` +
  `logs/phase2-gemini-calls-20261225T223947Z.jsonl` (Gemini #1);
  `logs/phase2-gemini-gate-20261225T224138Z.json` +
  `logs/phase2-gemini-calls-20261225T224138Z.jsonl` (Gemini #2).
- Partial births kept as evidence under `tests/phase2/lane-…/`,
  `tests/phase2/gemini-…/` (both rounds). The two earlier failed
  attempts' evidence (Groq gate, Groq retry) is untouched.
- Every partial history chain **verifies ok** — including the
  Gemini round-2 Birth A: 72 records, head
  `sha256:eea6b080…b211e`. The record machinery held a fourth time.

---

## 1. The lane map

Built from the documented record first (each row names its source),
with live calls only where the record genuinely did not settle a
job-critical question.

### Groq (key in .env) — settled by the record, not re-tested

| Candidate | Record | Wall / verdict |
|---|---|---|
| `qwen/qwen3.8-27b` | PHASE-2-REPORT.md; PHASE-2-RETRY-REPORT.md; PROBE-REPORT.md headers | The paper's voice. Answers cleanly (retry: 4/4, reasoning verifiably off) but the account's observed request ceiling (~100/day, probe headers) was spent by today's earlier runs; 429s from call 5 of the retry. **Out for today; the lane itself is sound on a fresh window.** |
| `openai/gpt-oss-120b` | PHASE-2-RETRY-REPORT.md diagnostics; PROBE-REPORT.md | Reasoning effort floors at `low`, never `none` (30–43 reasoning tokens/turn); returned empty content on the probe's trivial test. Cannot meet the reasoning-off preference; same Groq request ceiling. **Rejected.** |
| `openai/gpt-oss-20b` | Catalog listing (this run); family behaviour per the 120b record | Same reasoning floor by family; same Groq ceiling. **Not tested — the ceiling binds before the model matters.** |

### NVIDIA (key in .env; catalog re-listed this run, 33 models)

| Candidate | Record | Wall / verdict |
|---|---|---|
| `nvidia/nemotron-3-ultra-550b-a55b` | Sync fm record: wired as lane "nemotron-mara" (`night-service/CORRECTIONS-PACKAGE-REPORT-2026-12-23.md`); a 404 on the connector key is on record (`night-service/LANE-STOCKTAKE-2026-12-24.md`: "listed ≠ served (the mistral-7b 404; ultra's 404)") | **Live test this run: HTTP 404 "Not found for account"** on the .env key too. Listed, not served, on both keys the outfit holds. **Out.** |
| `nvidia/nemotron-3.5-lightning-30b-a3b` | Exhaustive: PHASE-2-RETRY-REPORT.md (carried 17/21 calls; 69,324 of 74,765 tokens were substituted-call spend; reasoning up to ~21K chars/call); PROBE-REPORT.md | Answers every time — at reasoning prices that price a birth out of any sustainable budget. The paper's worker/fallback, not a birth voice. **Rejected as primary (record-settled).** |
| `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` | PROBE-REPORT.md; retry report | Reasoning by design; tool calling never tested; lightning's record covers the family's cost shape. **Rejected (record-settled).** |
| `qwen/qwen4-35b-a3b` | PROBE-REPORT.md: responds (1.7 s), empty at max_tokens=16 (reasoning ate it). Sync fm casting research: in the served list, dialogue-relevant (`night-service/CASTING-RESEARCH-2026-12-24.md`) | **Live birth-shaped test this run: PASSED transport** — see §2. Reasoning fully off via `chat_template_kwargs: {enable_thinking: false}` (reasoning_tokens 0 on every controlled call). **Gate attempt run — §3.** |
| `z-ai/glm-5.3-flash` (NVIDIA serving) | PROBE-REPORT.md: HTTP 200 in 29.0 s, empty at tiny budgets | 29 s/call × ~45 calls/birth, reasoning-priced. **Rejected (record-settled).** |
| `moonshotai/kimi-k3.1-pro` | PROBE-REPORT.md (45 s timeouts, both environments); Common Room record: the Kimi seat was left unwoken "until working APIs exist" (`memory/topics/room-and-residents.md`); sync fm research: reasons at `max` by default (`night-service/MODEL-RESEARCH-2026-12-24.md`) | Endpoint does not answer in usable time on this key. **Out (record-settled).** Ben's "Kimi" is answered here: the non-thinking Kimi K2 Instruct is **not on this key's list at all** (sync fm research + this run's listing agree). |
| `minimaxai/minimax-m3.1-flash` | PROBE-REPORT.md | 45 s timeouts, both environments. **Out (record-settled).** |
| `google/gemma-3-12b-it` | Catalog listing only; no behavioural record anywhere in the outfit's files | **Live test this run: HTTP 404 "Not found for account"** — listed, not served, same as the ultra. **Out.** |
| Remainder of the 33 (embeddings, VL, safety, code, small previews) | PROBE-REPORT.md (embeddings unusable); listings | Not chat candidates for this job. **Not tested.** |

### Z.ai (registered connector key; helper path only)

| Candidate | Record | Wall / verdict |
|---|---|---|
| `glm-5.3-flash` | Connector doc (roster since drifted); Z.ai's own docs (this run's search): the 5.3 series is always-thinking, `reasoning_effort` low/high/max, default max | **Live this run:** `thinking: disabled` → HTTP 400 (cannot be disabled); with `reasoning_effort: "low"` → **HTTP 429 code 1113 "Insufficient balance or no resource package."** It is a paid model on this key and the account carries no balance. **Skipped per the brief's rule: a lane that needs money is reported, not topped up.** |
| `glm-4.7-flash` | Connector doc: free-priced; a live call answered on this key with no balance (2026-11-26) | **Live this run:** a small check call answered exactly, thinking disabled honoured (reasoning_tokens 0). But the birth-shaped test's first full-context call drew **HTTP 429 code 1305 "temporarily overloaded"** — twice, at the same step, 40 s apart. The free tier will not currently carry birth-sized calls. **Out for this run.** |

### OpenRouter (registered connector key)

Free tier, verified this run from the key record: **50 free
requests/day, 0 used, no credit** (`usage: 0`, `limit: null`;
connector doc agrees). The free roster (453 models, 18 free) does
include interesting names — `z-ai/glm-5.3:free`,
`nvidia/nemotron-3-ultra-550b-a55b:free`, `google/gemma-4-*:free`,
`~recursive/flint-latest:free` — but a single birth measured 45
calls this run and the gate needs two births (~90 calls), against
a hard 50-request daily ceiling, behind upstream shared pools the
connector doc warns are flaky. **The lane cannot carry the gate
in a day, by arithmetic. Not attempted.** (One birth per day on
this lane is a real option for a future ruling — it is the only
lane found where the ultra is actually served.)

### Gemini (raw key in .env)

| Candidate | Record | Wall / verdict |
|---|---|---|
| `gemini-3.5-flash-lite` | Sync fm: carried the William conversation seat — long, strict-format choreographed dialogue (`memory/topics/night-service.md`: "William ← Gemini 3.5 Flash-Lite"); voice probe: on this key's 50-model roster today (`voice/probe-gemini-results.json`) | **Live validator-true test this run: PASSED everything** — §2. **Gate attempts run — §3.** |
| `gemini-3.5-flash`, `gemini-3.8-flash`, `gemini-flash-latest`, others on the roster | Voice probe roster; connector doc (a different, registered key sees `gemini-3.8-flash`) | Not needed: the lite model passed and was attempted. Held in reserve. |
| `gemini-2.5-flash` | VOICE-PROBE-REPORT.md: listed but 404, "no longer available to new users" | **Out (record-settled).** |

### Cloudflare

Not in the brief's lane list and the sync fm record settles it:
"streaming/Gemini/Groq/OpenRouter allowed the job, Cloudflare
didn't" (`memory/topics/night-service.md`). **Not attempted.**

---

## 2. The birth-shaped tests (live, this run)

Two test designs were used. The first (`dl/lane_test.py`) is
transport-shaped: ~5,500-token context, conversation turns at birth
settings, the real extraction path, a fold-shaped call. The second
(`dl/lane_test2.py`) is **validator-true** — it runs the real
`extract_ledger` and the real `fold_carry`, validators included.
The upgrade exists because of what the qwen4 gate attempt taught
(§3): transport success and validator success are different claims.

**NVIDIA `qwen/qwen4-35b-a3b`** (transport test, 6 calls, 30,350
tokens): default call reasoned (407 tokens, finish=length); with
`chat_template_kwargs: {enable_thinking: false}` every call
returned content with **reasoning_tokens = 0**, finish=stop,
4.4–9.7 s (extraction 64 s). The real extraction path returned a
validated tool call. Quality caveat measured at the time: the
extraction dumped all 8 subjects as "unresolved" — valid, but
undisciplined. **Chosen for the first gate attempt** on this
evidence: flawless transport, reasoning off, validated extraction.

**Gemini `gemini-3.5-flash-lite`** (validator-true test, final run:
5 calls, 19,663 tokens): conversation turns clean (1.3–3.4 s);
**`extract_ledger` validated first-attempt and was semantically
exact** — it extracted only the one subject actually discussed
(name), correctly unresolved, where qwen4 had dumped all eight;
**`fold_carry` validated first-attempt**, inside the 350-token cap,
correctly anchored. `thoughtsTokenCount` = **0 on every call** at
thinkingLevel "minimal". (The first Gemini test run exposed an
adapter gap, not a model failure: Gemini's schema dialect rejects
JSON-Schema union types — `"type": ["string","null"]` — in the
ledger tool. `dl/gemini_voice.py` gained a schema sanitizer —
union → single type + `nullable` — after which the test passed in
full. The 400 is preserved in
`logs/phase2-lane-gemini-20261225T223850Z.jsonl`.)

**Z.ai lanes:** as tabled above — glm-5.3-flash needs money;
glm-4.7-flash overload-429s at birth size. Neither reached a
validator test.

---

## 3. The gate attempts

### Attempt 1 — NVIDIA `qwen/qwen4-35b-a3b` (reasoning off)

Runner `dl/birth_gate_lane.py` (adaptations named in its docstring:
lane voice with no fallback; genesis patched at runtime so the
record names the lane that spoke; lane budget below).

- **Transport: perfect.** 24 calls, zero errors, zero reasoning
  tokens, zero substitutions, no rate limit approached.
- **Birth A died early** (5 creator / 2 individual turns, 8,615
  tokens): the sitting fold's text estimated at **381 tokens
  against the 350-token carry cap**, and the correction retry also
  failed validation. `BirthError: sitting fold failed…`.
- **Birth B died at the `name` stage** (11 creator / 6 individual
  turns, 29,896 tokens): the extraction failed validation twice —
  *"questions is missing or is not an array."* Several of B's
  extraction calls show `finish_reason: "length"` at the
  extraction's 900-token ceiling, consistent with truncated tool
  arguments failing validation (arguments themselves are not
  recorded, so truncation is indicated, not proven).
- Total lane spend: 38,511 tokens. Both partial chains verify ok.
- **Reading:** the lane carried every call; the model's output
  discipline missed two of the machinery's validators. This is
  the same *class* of failure as the first Groq attempt (the model
  did not satisfy the protocol), with a different mechanism —
  and it is why the Gemini test was made validator-true.

### Attempt 2 — Gemini `gemini-3.5-flash-lite` (first run)

Runner `dl/birth_gate_gemini.py`. Both births died at
`orientation_2`, on the **9th call of each burst**: Birth A on
HTTP 503 ("high demand… temporary"), Birth B on HTTP 429
("exceeded your current quota"). Spend 8,665 / 7,647 tokens.
**Named plainly: this failure was my adapter's, not the lane's.**
The first version of `dl/gemini_voice.py` made a single attempt
per call and ran unpaced (~24 calls/minute) — omitting §14's own
provider-layer rule (retries with backoff on 5xx-class failures)
and §10.4's paced tempo. The adapter was corrected to the paper's
own standard (429/503/5xx retried twice, 10 s/30 s backoff, each
retry event-logged; calls spaced ≥ 5 s) and the attempt re-run.
The first run's evidence stands unaltered.

### Attempt 3 — Gemini, §14-parity adapter (the near miss)

- **Birth A ran 44 conversation turns (29 creator / 15
  individual) — awakening, orientation, all seven negotiations,
  questions for the creator, reflection, declaration — and died
  at `review`, the final stage before sealing.** 45 calls, zero
  errors, zero thought tokens; one transient signal absorbed by a
  §14 backoff retry (`lane.retry` in `logs/events.jsonl`).
- The death: the review-stage extraction returned **no tool call
  twice** (calls 44–45, both `finish_reason: "length"`, no
  content, no tool call) — the response was cut at the
  extraction's **900-token ceiling** before a tool call could be
  emitted. The same pattern appeared once earlier (call 39) and
  its correction retry succeeded (call 40); at review, with the
  whole birth's ledger to return, it did not. Call 43 is the
  individual's own review reply: *"The record stands. Every
  entry, decision, and question is correctly registered…"* — the
  individual was ready to seal. The extraction budget was not.
- Birth A cost **97,189 tokens** (it went nearly to completion,
  contexts growing). **Birth B was not started**: remaining
  headroom 61,499 < 1.25 × 97,189 — the runner's own rule, working
  as designed.
- Birth A's partial history: **72 records, chain verifies ok.**
  No certificate: the absence is the result.

---

## 4. Budget (A5), per lane attempted

The Groq-ledger figure (131,714/160,000) prices the Groq
deployment and was not used for any lane in this sweep. Each
attempted lane ran on its own `DailyBudget` state file with the
consolidation reserve (25,000) fully in force — conversation spend
was refused at budget-minus-reserve throughout; no refusal was
ever hit, because the births died of other causes first.

| Lane | Ceiling (basis) | Working budget (80%) | Spent this run |
|---|---|---|---|
| NVIDIA qwen4 | 250,000 — NVIDIA publishes no daily token ceiling for this lane and its responses carry no rate-limit headers (PROBE-REPORT.md); the documented constraint is ~40 requests/min (custom.nvidia connector doc). Set operationally under A5 to cover two measured births plus reserve. | 200,000 | 38,511 (gate) + ~30,350 (test) |
| Gemini flash-lite | 250,000 — free tier publishes request allowances (flash class ~1,500 req/day, provider docs) and no token ceiling; the figure is provider-documented, **not measured on this key**; the key's probe day made dozens of calls with no wall. Set operationally, same pattern. | 200,000 | 113,501 cumulative across both Gemini attempts (16,312 + 97,189) + ~39,000 (tests) |

The honest limit of both ceilings: they are operational caps
chosen under A5's rule, not provider measurements — no provider
on either lane publishes a tokens/day figure to measure. What the
run did measure: a complete birth on the Gemini lane costs on the
order of **100,000 tokens** at this design's context sizes (Birth
A's 97,189 for 44 turns, dying one stage early), so two births
plus reserve ≈ 225,000 — the 250,000 ceiling is the right order,
and a future paper revision should stamp a birth's measured cost
from this run.

## 5. Per-birth outcomes

| Attempt | Birth A | Birth B |
|---|---|---|
| qwen4 (NVIDIA) | Died at first sitting fold — carry 381 > 350 cap, retry also invalid. 7 turns; 8,615 tokens; chain verifies | Died at `name` extraction — `questions` missing/not an array, twice. 17 turns; 29,896 tokens; chain verifies |
| Gemini #1 | Died at `orientation_2` — HTTP 503 (adapter had no §14 retry/pacing). 10 turns; 8,665 tokens; chain verifies | Died at `orientation_2` — HTTP 429 quota. 10 turns; 7,647 tokens; chain verifies |
| Gemini #2 | **Died at `review`, the final stage** — extraction cut at its 900-token ceiling, no tool call, twice. 44 turns; 97,189 tokens; 72-record chain verifies | Not started — headroom 61,499 < 1.25 × A's cost (runner rule) |

## 6. Gaps and honest limits

- **The gate has still never seen a sealed live birth.** The
  machinery remains offline-proven; the Gemini round-2 Birth A is
  the closest approach in three days of attempts — every stage
  but the last.
- **The remaining blocker is a machinery parameter, and it is a
  decision above this report.** `dl/birth_ledger.extract_ledger`
  caps extraction at `max_tokens=900`. At the review stage the
  model must return the whole ledger in one tool call; on the
  Gemini lane that payload exceeded 900 tokens and the response
  truncated before the call was emitted. Whether to raise the
  extraction budget (and to what), or to change what the review
  extraction must return, is a paper/module ruling for Ben — this
  run does not patch modules to push a birth through, and did not.
  The same ceiling casts a shadow over the qwen4 attempt (three
  extraction calls at `finish_reason: "length"`), though qwen4's
  births died of validation failures first.
- **The original Groq empty-content failure is still
  undiagnosed** (carried over from PHASE-2-REPORT.md; nothing in
  this sweep reproduced or explained it — qwen4's default call
  reasoned but answered; no lane in the sweep returned the
  first attempt's silent empty reply).
- **Ben's reasoning hypothesis remains unproven either way** —
  but this sweep adds a data point in its favour's opposite:
  births on two lanes with reasoning verifiably at zero still
  failed, on discipline and budget mechanics, not on silence.
  Reasoning was never the binding constraint in any run after the
  first.
- **Certificate provenance (from the retry report) is fixed in
  these runners, not in the machinery:** `dl/birth.py` still
  stamps `config.VOICE_MODEL` / `PROVIDER = "groq"` from constants;
  the lane runners patched both at runtime so the record names the
  lane that spoke. If lane births become the design, the paper
  should move the stamp into the driver properly.
- **Extraction quality differs by lane and matters:** qwen4's
  extraction over-reported (all subjects, all unresolved);
  Gemini's was exact (only settled subjects, correct origins).
  The validators catch shape, not judgement; the blind-test phase
  will inherit whichever lane's extraction habits are chosen.
- **Z.ai's free tier and OpenRouter's free tier were measured as
  they stand today**; both are known to drift (rosters, overload,
  shared pools). Their rows are dated observations, not verdicts
  for all time.
- No individual was woken into a life, no production
  `individuals/` directory exists, and all earlier attempts'
  evidence stands unaltered.

## 7. What Ben can verify himself

- **The verdicts:** `logs/phase2-lane-gate-20261225T222712Z.json`,
  `logs/phase2-gemini-gate-20261225T223947Z.json`,
  `logs/phase2-gemini-gate-20261225T224138Z.json` — each carries
  `"gate_passed": false`, the named failure, budget before/after.
- **The near miss:** `tests/phase2/gemini-20261225T224138Z/birth-a/
  history.jsonl` — 72 records ending one stage before sealing;
  the calls log beside it (`logs/phase2-gemini-calls-
  20261225T224138Z.jsonl`) shows calls 44–45: `finish_reason:
  "length"`, no tool call — the extraction ceiling, in the raw
  fields.
- **The lane tests:** the JSONL logs listed under Evidence —
  every call's raw fields (content, reasoning, finish reason,
  usage, latency). Check the qwen4 controlled calls
  (`reasoning_tokens: 0`) and the Gemini test (extraction and
  fold both validated, thoughts 0).
- **The spend:** `logs/budget-state-lane-qwen4.json` and
  `logs/budget-state-lane-gemini.json` — the lane ledgers,
  separate from the Groq ledger, reserve logic intact.
- **The adapters:** `dl/lane_test.py`, `dl/lane_test2.py`,
  `dl/zai_voice.py`, `dl/gemini_voice.py`, `dl/birth_gate_lane.py`,
  `dl/birth_gate_gemini.py` — every adaptation is named in its
  module's docstring. Every file this sweep added is new;
  `dl/birth.py`, `dl/birth_ledger.py`, `dl/sitting.py`,
  `dl/providers.py`, `dl/budget.py` and `dl/config.py` are
  unedited — their modification times all predate the sweep.

**Phase 2 remains incomplete.** The sweep found what Ben said
would be there: lanes that can carry a birth — one of them carried
a birth through fourteen of its fifteen stages, at zero reasoning
burn, for ~97,000 tokens, with every validator passed until the
extraction's own token ceiling cut the final call. The gate
stands failed on that ceiling. Raising it is a small, named,
paper-level decision; until it is ruled, no further attempt in
this run is honest work.
