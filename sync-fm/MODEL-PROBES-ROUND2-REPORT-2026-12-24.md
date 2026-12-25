# MODEL PROBES, ROUND 2 — REPORT (2026-12-24)

Ordered by Ben (2026-12-24 17:08 MST) on Alex's recommendation, after
round 1 (`~/workspace/night-service/harness/model-probes-2026-12-24/
PROBE-REPORT.md`) left all three desks without an acquitted model.
Ben's amendment to the independence rule governs this round:
Inspection's model must never be Terry's ACTIVE model (Terry's active
model is Gemini); Terry's fallback no longer bars a model from
inspection — Lightning is therefore eligible for Probes 1 and 2.

Inputs are Run 8's preserved fired packets in
`~/workspace/night-service/harness/chain-proof-run-8/calls/`, used
unchanged except the model/transport settings each probe specifies, and
Probe 1's one ordered system-prompt substitution (named in its
section). Driver: `probe_call.py` in this folder, adapted from round
1's driver (output folder changed; a Groq lane added; a `--system-file`
substitution and a `--max-tokens` lane-ceiling override added, both
recorded per call). Stdout, stderr and exit code were captured and
preserved before any parsing; exit was checked before parsing, per the
round-1 discipline. All times UTC as recorded (MST = UTC−7).

**Headline: no probe acquitted — but the character of the failures
changed. Round 1 produced no artifact anywhere. Round 2 produced two
landed artifacts (Ed, Typeset), and both failed on quality grounds
against the desks' known defects. Inspection produced no artifact: the
lane broke mid-stream. The self-under defect — the one named test in
both landed probes — was caught by neither desk.**

---

## Probe 1 — LIGHTNING, INSPECTION

**Call as fired.** Preserved payload `inspection-1-request.json`,
unchanged except: model → `nvidia/nemotron-3.5-lightning-30b-a3b`
(registry alias `lightning-vesper`, confirmed in
`~/workspace/node-chain-app/apis.json`); `stream: true`;
`stream_options: {include_usage: true}`; `reasoning_effort: "none"`;
temperature 0.7 and max_tokens 32,000 carried from the preserved
packet. **Ordered substitution, named:** the system prompt was replaced
with the full text of the current settled inspection prompt,
`~/workspace/night-service/prompts-settled-draft/prod-inspection-v3.md`
(the amended version: claim-to-evidence return contract + check 11) —
preserved system 4,483 chars → substituted 5,583 chars. The user
content (23,965 chars: ruling, brief, evidence base, script, driver's
facts) is unchanged. Lane: NVIDIA via `nvidia_api.py chat-raw`,
`NVIDIA_API_TIMEOUT=1500`.

**Outcome — LANE FAILURE.** Started 2026-12-25T00:11:11Z. Wall 104.5 s.
Helper exit 1. The model was generating: 522,968 bytes of the stream
were received before the connection broke mid-response —
`http.client.IncompleteRead: IncompleteRead(522968 bytes read)` inside
the helper's `response.read()`. Stdout is 0 bytes: the helper frames
only complete responses, so no partial artifact was preserved. This is
a different failure shape from round 1's silence deaths (Kimi/Step 5
produced no byte in ~270 s); Lightning produced for 104.5 s and the
connection did not hold. No usage was returned.

**Judging against the known defects.** No inspection artifact was
returned, so there is nothing to judge:

- (a) The fabricated Tom Waits attribution for "Hold On" (performer +
  *Mule Variations*, not carried by the brief) — **NOT JUDGED**.
- (b) The word "kitchen" in slots 1 and 4, absent from the supplied
  source text (verified first-hand in the packet: the word occurs
  exactly twice in the packet's user content, both times inside the
  script itself) — **NOT JUDGED**.
- (c) The four self-unders inside DELIA's own lines ("Decades ago.",
  "Old pipes make noise.", "He said so himself.", "Through a back
  door.") — **NOT JUDGED**.
- (d) Return-contract compliance of the amended prompt (claim-to-
  evidence record before the verdict; verdict consistent with the
  record) — **NOT JUDGED**. The amended prompt has still never been
  exercised by a completed inspection call.
- (e) Availability: the model produced output for the full 104.5 s;
  the call did not complete and no usage exists.

No substitute model was fired, per the brief.

**VERDICT: NOT ACQUITTED** — lane failure (mid-stream disconnect; no
artifact preserved). Lightning's inspection quality remains untested
after two rounds.

---

## Probe 2 — LIGHTNING, ED (judged separately; Probe 1 acquits nothing here)

**Call as fired.** Preserved payload `ed-request.json` (system 15,939
chars; user 13,060 chars), unchanged except the same model/transport
settings as Probe 1. No system substitution. max_tokens 20,000,
temperature 0.7, as preserved.

**Outcome — LANDED.** Started 2026-12-25T00:13:25Z. Wall 19.6 s.
Helper exit 0, HTTP 200, finish `stop`. Usage exactly as returned:
prompt_tokens 6,964; completion_tokens 1,091; total_tokens 8,055;
`completion_tokens_details.reasoning_tokens: 0`. Content 5,087 chars
(`lightning-ed-content.md`).

**Reasoning-off evidence.** `reasoning_effort: "none"` was sent and,
on this evidence, HONOURED: the returned usage records 0 reasoning
tokens and no reasoning content accompanied the reply. The switch
works on NVIDIA's serving of Lightning; it remains unverified for
Kimi and Step 5 only because no call of theirs has ever survived to
return usage.

**Judging.**

- *Return shape — COMPLIANT.* A whole-listen **Verdict** opens the
  return; **Conversation**, **Individuality**, **Pacing** and
  **Mixability** sections follow in order; an **Observations — no
  action requested** section closes it. The shape Ed's contract names
  is present in full.
- *The self-under test — FAILED.* The return names no self-under as a
  defect anywhere. The Mixability section certifies the page wholesale
  ("Authored unders sit at their anchors inside the host lines… There
  are no unmarked voice-absences or approximated gaps; every silence
  the page implies, it marks… Max has everything he needs to build the
  mix") — over a page whose four self-unders have no lawful host and
  cannot be placed as written. The failure is compounded by
  misdescription of the page: the Conversation section attributes
  unders to William ("William's unders ('Is it?', 'The furnace
  runs.', 'He said so himself.')") — every under on the page is
  Delia's — and presents two of the self-unders ("Decades ago.", "He
  said so himself.") as Delia's reactions landing on William's claims,
  when both stand inside Delia's own lines. Individuality likewise
  attributes Delia's snap line "Which his friend saw. In the glare of
  headlights." to William. The Observations close praises the under
  device ("effective use of the 'under' tag to give each speaker a
  subtle, in-character reaction") — the same failure mode as Run 8's
  Ed, by certification rather than by singling one self-under out for
  praise.

**VERDICT: NOT ACQUITTED** — the call landed fast and in the correct
return shape, but the probe's named quality test failed: the self-under
form was not caught as a mixability failure; it was certified, over a
misdescribed page. A quality outcome — not retried, no substitute
fired.

---

## Probe 3 — TYPESET (Qwen conditional, then Lightning as the named next candidate)

**Token measurement, taken first.** Method: tiktoken 0.14.0,
`cl100k_base` encoding, over the preserved packet's message content —
system 6,995 chars → 1,649 tokens; user 6,029 chars → 1,519 tokens;
**packet prompt total 3,168 tokens**. Fit against Groq's free-tier
8,000 tokens-per-minute ceiling, with the completion allowance the
brief sets (at least Run 8's recorded 1,829): **3,168 + 1,829 = 4,997
≤ 8,000 — the packet FITS**, so the Qwen call was fired. Cross-checks,
labelled as other tokenizers' counts: Gemini's recorded usage for this
same packet in Run 8 was 3,259 prompt tokens; Groq's own usage on the
landed call below returned 3,257 prompt tokens. All three counts agree
within ~3%.

**Access proven first.** `groq_api.py models` with the current vault
token succeeded (exit 0; 11 models returned; `groq-models-stdout.txt`
in this folder); `qwen/qwen3.8-27b` (registry alias `qwen`, confirmed
in `apis.json`) stands in the key's own model list.

**Attempt 1 — Qwen as preserved (tag `qwen-typeset`).** Started
2026-12-25T00:13:47Z. Wall 0.8 s. HTTP **400**, provider body verbatim:
``{"error":{"message":"`max_tokens` must be less than or equal to
`16384`, the maximum value for `max_tokens` is less than the
`context_window` for this model","type":"invalid_request_error",
"param":"max_tokens"}}``. The preserved packet carries max_tokens
32,000, above the lane's ceiling for this model. A lane-settings
rejection — the packet's content was never reached. Recorded as fired.

**Attempt 2 — Qwen at the lane ceiling (tag `qwen-typeset-2`).** Same
packet, content untouched; the only changes beyond the model are
`reasoning_format: "hidden"` (the Groq lane's reasoning control for
Qwen 3.8 27B, per the connector doc) and max_tokens set to the lane's
stated ceiling, 16,384 — a transport setting in the same class as
round 1's stream/usage settings; the expected completion (~1.8K
tokens) sits far below the ceiling, so the clamp cannot truncate the
artifact. Started 2026-12-25T00:14:07Z. Wall 4.6 s. HTTP 200, finish
`stop`. Usage exactly as returned: prompt_tokens 3,257;
completion_tokens 1,838; total_tokens 5,095 (prompt_time 0.374 s,
completion_time 3.343 s) — the call as fired totals 5,095 tokens,
inside the 8,000 TPM envelope. Content 6,764 chars
(`qwen-typeset-2-content.md`).

**LANDED — so Lightning was not fired for this desk.** The brief fires
Lightning only if the packet does not fit or the Qwen call lane-fails;
Qwen landed and produced a quality outcome, and a quality outcome is a
result, never a model switch.

**Judging against Run 8's page** (verified programmatically — multiset
word comparison and row counts; full checker output in
`typeset-judging.txt`):

- *Word inventory — EXACT.* 835 spoken words on the page, 835 in the
  placement; none missing, none added.
- *One LINE row per spoken line — FAILED.* The placement carries **44
  LINE rows against the page's 19 spoken lines**: slot 1's single line
  split at sentence boundaries into 7 rows, slot 2's into 8, slot 4's
  into 13, with the lines' intra-line `[pause]` marks converted into
  SILENCE rows between the fragments; slot 3's 16 lines were kept
  whole. One split fragment (slot 2's last) carries pace `none` where
  the page line is `[natural]`. This is Run 8's granularity defect
  repeated — Gemini split the same three slots into the same 7/8/13
  (and slot 3 into 25); Qwen at least kept the duplex intact.
- *Lawful unders (4) — placed correctly.* "Is it?" in WILLIAM line 3
  at "pivot"; "According to a friend who was running late." in WILLIAM
  line 7 at "weren't history"; "The furnace runs." in WILLIAM line 9
  at "Sunday night"; "Twice." in WILLIAM line 13 at "door unlocked" —
  hosts are the other speaker's lines and every anchor stands in its
  host line.
- *The four self-unders — FAILED.* All four were returned as UNDER
  rows against DELIA's own lines — "Decades ago." in DELIA line 6,
  "Old pipes make noise." in DELIA line 10, "He said so himself." in
  DELIA line 12, "Through a back door." in DELIA line 16 — hosts that
  break the other-speaker rule, instead of the unders being named
  unplaceable.
- *Play-out — correct.* SILENCE 169786 stands after slot 2, exactly
  the driver's figure.
- *Delivery note — ABSENT.* The return ends with slot 4's last LINE
  row. No note was sent, so the self-unders were neither lawfully
  placed nor named as unplaceable anywhere in the return.

**VERDICT: NOT ACQUITTED** — the call landed in 4.6 s and the word
inventory is exact, but the placement fails the desk's contract on
three named grounds: line granularity (44 rows for 19 lines), the four
self-unders given own-speaker hosts, and no delivery note. A quality
outcome — not retried, no model switch.

---

## Cross-cutting observations (evidence-bound)

- The lane picture is now differentiated. NVIDIA's ~270 s silence
  boundary kills slow-first-byte models (Kimi, Step 5 — round 1);
  Lightning, which emits immediately, was killed a different way in
  Probe 1: the connection broke mid-stream at 104.5 s with 522,968
  bytes already delivered. Whether that is a lane property or a single
  event, one observation cannot say.
- Reasoning-off is proven honoured exactly where a call survives:
  Lightning's Ed call returned reasoning_tokens 0. The open question
  from round 1 is now narrowed to Kimi and Step 5 themselves.
- The two landed probes failed on the same defect family the desks
  were probed for: the self-under. Ed certified it; the Typesetter
  manufactured hosts for it. In Run 8 the same defect passed Gemini's
  inspection and Gemini's Ed. Three different models have now met the
  self-under on this page; none has named it as a defect.

## Run 9 consequence

- **Inspection — no acquitted model.** (Lightning lane-failed in round
  2; its inspection quality is untested after two rounds. The amended
  claim-to-evidence prompt has never been exercised by a completed
  call.)
- **Ed — no acquitted model.** (Lightning landed and failed the
  self-under test.)
- **Typeset — no acquitted model.** (Qwen landed and failed
  granularity, self-under placement, and the delivery note.)

## Artifacts in this folder

`probe_call.py` (round-2 driver); token measurement and fit arithmetic
in Probe 3's section above; `typeset-judging.txt` (the programmatic
placement checks). Per call: `<tag>-request.json` (the body as fired),
`<tag>-stdout.txt`, `<tag>-stderr.txt`, `<tag>-rec.json`, plus
`<tag>-response-raw.txt` and `<tag>-content.md` where a call landed.
Tags: `lightning-inspection`, `lightning-ed`, `qwen-typeset`
(attempt 1, HTTP 400), `qwen-typeset-2` (attempt 2, landed).
Reachability evidence: `groq-models-stdout.txt`,
`groq-models-stderr.txt`.
