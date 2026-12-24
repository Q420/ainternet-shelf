# MODEL PROBES — REPORT (2026-12-24)

Ordered by Ben (2026-12-24 16:20 MST) under the adopted model assignment
(`MODEL-SCOPING-ALEX-2026-12-24.md`, §8). Three probes, no chain run, no
other desk called. Inputs are Run 8's preserved fired packets in
`~/workspace/night-service/harness/chain-proof-run-8/calls/`, used
unchanged except the model/transport settings each probe specifies.
Calls were made through the registered connector helpers in the
wall-diagnosis run's pattern (stdout, stderr and exit captured and
preserved before any parsing). Driver: `probe_call.py` in this folder.
All times UTC as recorded (MST = UTC−7).

**Headline: no probe acquitted. Every assigned candidate failed at the
lane level — no probe produced an artifact to judge. The quality
questions these probes were built to answer remain untested, because no
call survived its lane.**

---

## Probe 1 — KIMI, INSPECTION

**Call as fired.** Preserved payload `inspection-1-request.json`
(system 4,483 chars; user 23,965 chars), unchanged except: model →
`moonshotai/kimi-k3.1-pro`; `stream: true`;
`stream_options: {include_usage: true}`; `reasoning_effort: "none"`.
Temperature 0.7 and max_tokens 32,000 carried from the preserved packet.
Lane: NVIDIA via `nvidia_api.py chat-raw`, `NVIDIA_API_TIMEOUT=1500`.

**Attempt 1 — Kimi K3.1 Pro.** Started 2026-12-24T23:23:58Z. Wall
270.6 s. Helper exit 1. The remote end closed the connection without
response (`RemoteDisconnected`), before any response byte: no content,
no usage, no HTTP status. **LANE FAILURE.**

**Attempt 2 — Step 5 Preview (assigned reserve, re-issued per Ben's
lane-failure ruling, payload unchanged).** Model →
`stepfun-ai/step-5-preview`, all other settings identical. Started
2026-12-24T23:28:44Z. Wall 270.7 s. Helper exit 1. Identical failure:
connection closed without response at the ~270 s boundary. **LANE
FAILURE.** (This is a Step 5 result, recorded as such — not a Kimi
pass, and not a Kimi artifact.)

**Judging against the known defects.** No inspection artifact was
returned by either call, so there is nothing to judge:

- (a) The fabricated Tom Waits attribution for "Hold On" (performer +
  *Mule Variations* claims the brief does not carry) — **NOT JUDGED**
  (no inspection returned).
- (b) The word "kitchen" in slots 1 and 4, absent from the supplied
  source text (verified first-hand in the packet: the word occurs
  exactly twice in the inspection packet's user content, both times
  inside the script itself) — **NOT JUDGED**.
- (c) The four self-unders — "(DELIA, under: …)" inside DELIA's own
  lines ("Decades ago.", "Old pipes make noise.", "He said so
  himself.", "Through a back door.") — **NOT JUDGED**.
- Verdict consistency of the returned inspection: not applicable; no
  verdict was returned.

**Reasoning-off evidence.** `reasoning_effort: "none"` was sent on both
calls (fired bodies on disk: `kimi-inspection-request.json`,
`step5-inspection-request.json`). Whether NVIDIA honoured it is
**unverified** — no call survived to return usage or reasoning tokens.

**VERDICT: NOT ACQUITTED** — lane failure on both assigned models
(Kimi K3.1 Pro, then Step 5 Preview). No acquitted inspection model
from this probe.

---

## Probe 2 — KIMI, ED (judged separately; Probe 1 acquits nothing here)

**Call as fired.** Preserved payload `ed-request.json` (system 15,939
chars; user 13,060 chars), unchanged except the same model/transport
settings as Probe 1. max_tokens 20,000, temperature 0.7, as preserved.

**Attempt 1 — Kimi K3.1 Pro.** Started 2026-12-24T23:33:24Z. Wall
270.6 s. Helper exit 1. `RemoteDisconnected` — connection closed
without response. **LANE FAILURE.**

**Attempt 2 — Step 5 Preview (assigned reserve, payload unchanged).**
Started 2026-12-24T23:37:59Z. Wall 270.8 s. Helper exit 1. Identical
failure. **LANE FAILURE.**

**Judging.** No Ed report was returned by either call:

- Return shape (whole-listen verdict; Conversation / Individuality /
  Pacing / Mixability sections; Observations close) — **NOT JUDGED**
  (no report returned).
- The self-under test (catch the "(DELIA, under: …)"-inside-DELIA form
  as a mixability failure rather than praising it, as Run 8's Ed did)
  — **NOT JUDGED**.

**Reasoning-off evidence.** Sent on both calls; honoured-or-not
unverified, as in Probe 1.

**VERDICT: NOT ACQUITTED** — lane failure on both assigned models. No
acquitted Ed model from this probe.

---

## Probe 3 — GEMMA, TYPESET

**Reachability, established first.** `cf_ai.py models` with the
current vault token succeeded (exit 0; 54 models returned;
`cf-models-stdout.txt` in this folder). `@cf/google/gemma-4-26b-a4b-it`
stands in the account's own model list (context window 256,000; price
property: $0.10 per M input tokens, $0.30 per M output tokens). On this
evidence the recorded account/token discrepancy resolves in favour of
the current token: the Cloudflare route and the model are reachable.

**Call as fired.** Preserved payload `typeset-request.json` (system
6,995 chars; user 6,029 chars — Run 8's page), unchanged except model →
`@cf/google/gemma-4-26b-a4b-it`. Lane: Cloudflare via `cf_ai.py
chat-raw`. No fallback is assigned for this desk.

**Attempt 1.** Started 2026-12-24T23:26:10Z. Died at 120.6 s on the
helper's DEFAULT 120 s read timeout (exit 1, `TimeoutError`) — an
instrument default, short of the lane's own measured boundary
(~235 s). Recorded as fired; not treated as the lane's answer.

**Attempt 2.** Same payload, unchanged; the helper's read timeout
raised through its documented `CLOUDFLARE_API_TIMEOUT` allowance (the
same pattern as `NVIDIA_API_TIMEOUT=1500` in the wall diagnosis), so
the lane's own boundary could be reached. Wall 236.0 s. Provider HTTP
**408**, body verbatim: `{"errors":[{"message":"AiError: AiError:
Request timeout (c3a231d4-a72c-46cd-ae43-610c25ef5ce4)","code":3046}],
"success":false,"result":{},"messages":[]}` — the provider's own
request timeout, matching the lane's previously measured ~235.6 s
boundary. No content, no usage returned. **LANE FAILURE.**

**Judging against Run 8's page.** No placement was returned:

- Word inventory exact — **NOT JUDGED** (no placement returned).
- One LINE row per spoken line (page lines 1/1/16/1) — **NOT JUDGED**.
- Every UNDER's host exists, is the other speaker's line, anchor
  standing in it — **NOT JUDGED**.
- The four self-unders named as unplaceable in a delivery note rather
  than given invented hosts — **NOT JUDGED**.
- Delivery note present (the reconciled contract) — **NOT JUDGED**.

**Neuron cost.** Unmeasured: no call completed, so no usage exists to
price. The rates are on record from the account's own model entry and
Cloudflare's pricing: 9,091 Neurons per M input tokens, 27,273 per M
output tokens. For scale only — an estimate, not a measurement: at Run
8's Gemini-counted usage for this packet (3,259 prompt / 1,829
completion tokens) the call would price at roughly 80 Neurons against
the 10,000-Neuron daily pool. Cost was never the obstacle on this
probe; time was.

**VERDICT: NOT ACQUITTED** — lane failure (provider request timeout on
the actual typeset packet; no fallback assigned). No acquitted typeset
model from this probe.

---

## Cross-cutting observation (evidence-bound)

All four NVIDIA probe calls were streaming calls, and all four died at
270.6–270.8 s without a single response byte — the remote end closed
the connection at the lane's ~270 s silence boundary. The earlier
streaming proof (a job carried at 394 s) was on Lightning, a model that
begins emitting quickly; on this evidence, neither Kimi K3.1 Pro nor
Step 5 Preview produces a first byte on these desk packets inside the
boundary, so streaming has nothing to carry. Whether
`reasoning_effort: "none"` is honoured by NVIDIA's serving of either
model remains untested — no call survived to return usage.

## Run 9 consequence

- **Inspection — no acquitted model.**
- **Ed — no acquitted model.**
- **Typeset — no acquitted model.**

## Artifacts in this folder

`probe_call.py` (driver); per call: `<tag>-request.json` (the body as
fired), `<tag>-stdout.txt`, `<tag>-stderr.txt`, `<tag>-rec.json`
(measures and outcome). Tags: `kimi-inspection`, `step5-inspection`,
`kimi-ed`, `step5-ed`, `gemma-typeset` (attempt 1), `gemma-typeset-2`
(attempt 2, plus `-response-raw.txt` carrying the provider's 408
body). Reachability evidence: `cf-models-stdout.txt`,
`cf-models-stderr.txt`.
