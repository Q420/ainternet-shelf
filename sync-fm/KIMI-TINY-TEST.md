# KIMI TINY TEST — is `reasoning_effort:"none"` honoured for Kimi K3.1 Pro on the NVIDIA lane? (2026-12-24)

Ordered by Ben (2026-12-24 16:56 MST), after the four desk-packet probes
(Kimi inspection ×2 via Step 5 reserve, Kimi Ed ×2) all died at ~270 s
with zero response bytes, leaving the reasoning question unanswered for
lack of a usage record. This test fired ONE tiny payload that should
survive, so its usage could answer the question. Driver:
`probe_call.py` in this folder (the probe machinery, reused unchanged);
helper `nvidia_api.py chat-raw`; stdout, stderr and exit captured and
preserved before any parsing.

## The call as fired

Preserved alongside as `kimi-tiny-request.json`. Started
2026-12-24T23:57:21Z (16:57:21 MST).

- Lane / model: NVIDIA, `moonshotai/kimi-k3.1-pro`
- `stream: true`, `stream_options: {include_usage: true}`
- `reasoning_effort: "none"` — sent, as in the four desk calls
- temperature 0.7, max_tokens 2000
- system: "You are a careful checker. Answer briefly and exactly."
- user: a three-sentence paragraph (the old house, dark windows,
  knocking pipes) plus two tasks: (1) does the word "kitchen" appear —
  yes or no; (2) quote the sentence that mentions the pipes.
- Prompt size: ~120 tokens total. (Desk packets that died earlier:
  ~24–29K chars.)

## Measures

- **Wall time: 270.6 s** — the same figure as the four desk-packet
  deaths (270.6–270.8 s), on a prompt roughly 1/200th their size.
- **Time to first response byte: not observable by this driver** (it
  captures the helper's output whole via subprocess). No estimate is
  offered. What the record does show: stdout is 0 bytes — no response
  byte of any kind ever arrived.
- **Helper exit code: 1.**
- **Content returned: none.**
- **Usage returned: none.** No usage object exists for this call, so
  there is no reasoning-token count to quote — the field is not "0"
  and not "> 0"; it is absent because the call never produced a
  response.

## Error, verbatim (tail of stderr; full text in `kimi-tiny-stderr.txt`)

```
http.client.RemoteDisconnected: Remote end closed connection without response
```

(raised in `nvidia_api.py`'s `call_raw` at `opener.open(...)` /
`h.getresponse()` — the remote end closed the connection before sending
any response.)

## Artifacts in this folder

`kimi-tiny-request.json` (the body as fired), `kimi-tiny-stdout.txt`
(0 bytes), `kimi-tiny-stderr.txt`, `kimi-tiny-rec.json` (the driver's
record: outcome "lane-failure", landed false).

## Verdict (under the test's stated rules)

**LANE FAILURE, even at this size.** The call did not complete, so the
reasoning question cannot be answered from a usage record — no usage
was returned. Per the rules, that is the result; no retry with a
different shape was made and no other model was called.

What this test did establish, as evidence: the ~270 s death is **not
packet-size driven**. A ~120-token prompt died at the identical 270.6 s
boundary with the identical signature (connection closed without
response, zero bytes) as the 24–29K-char desk packets. Whatever keeps
Kimi K3.1 Pro from answering on this lane acts before the first byte,
at every size tried. Whether the model was silently reasoning despite
`reasoning_effort:"none"` remains **undetermined** — the switch was
sent on all five calls; no call has ever survived to return the usage
that would prove whether it was honoured.
