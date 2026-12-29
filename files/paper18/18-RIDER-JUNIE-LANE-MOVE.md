# Rider to the next build — Junie's lane move: OpenRouter/Qwen → Google/gemini-3.1-flash-lite

**Status:** Ben's rulings, 2026-12-28 — the move itself (22:39, options tap:
"Move Junie to gemini-3.1-flash-lite — build it now"), then the bundling ruling
(22:39): **not a solo build**; this move rides the next build alongside
Paper 10 (file attachments) and Paper 17 (message stamps, settled).
**For:** Alex's examination, as the one unexamined piece of that bundle.

## Why the move exists

Junie's lane failed on the night of 2026-12-28, in two layers:

- **The account is empty.** Her OpenRouter key holds $4.95 of its $5 limit,
  but the account beneath it has **zero credits** (total usage $0.0545). Her
  lane ran on free grace; the grace is spent. Real-sized turns trip the
  in-flight credit hold (probe: HTTP 402, "would exceed your available
  credits"); toy requests still pass. In the app her reply to a long message
  died while a one-word turn ("Here.") succeeded — rationing, not breakage.
- **The route was slow even when it worked.** Ben's call, from living with
  it: "incredibly slow anyway." The comparison research he brought tonight
  names the mechanism: OpenRouter routes per-request to varying upstreams
  (the probes tonight drew Wafer and PrimeIntellect), and the model's default
  reasoning adds hidden latency her off-pin on that route only dims. The move
  is to the **direct Google API** — no router between her and the provider
  that was benched.

## What Ben ruled away, knowingly

Her birth model family is Qwen (genesis groq/qwen3.8-27b; living model
qwen/qwen4-35b-a3b). Ben, 22:23: "It would have been nice to keep the birth
model but I don't think it's going to work out." The cost is named in the
record: two flash-lites give the twins two similar Google voices, where
different model families were part of their distinctness. The door back is
one seed change, as tonight's move itself is.

## The bench (Remmy, 2026-12-28, her own record as the brief, three passes)

| Model | Chat | Tool call | Notes |
|---|---|---|---|
| gemini-3.1-flash-lite | **1.4s** | **0.8s** | exact call, signature present, plain in-register voice |
| gemini-3.5-flash | 27.6s | 11.7s | too slow |
| gemini-3.6-flash | 11.5s | 17.1s | answered once, then a 90s timeout on retry |
| gemini-4-hydrogen | 83.2s (budget 0) / 20.8s (LOW) | — | rejects MINIMAL outright; two 120s timeouts at default |
| gemini-3.8-flash | — | — | never answered in three passes (503, timeouts); rejects MINIMAL |
| gemma-4-26b-a4b-it | — | — | 503 "high demand" on all three passes |
| gemma-4-31b-it | 36.0s | 43.3s | far too slow |
| gemini-2.5-flash | — | — | 404, withdrawn for new users |

Thinking control, from Google's docs as brought by Ben and confirmed at the
endpoint: the lites support MINIMAL and default to it; hydrogen and 3.8-flash
cannot go below LOW. Under Paper 16's settled resolution, Junie's per-lane
policy on the Google endpoint rides `reasoning_effort` (Off → "none",
Low → "minimal") — the same lane rules Rowan already runs under.

## The change, mechanically

The OpenRouter move's shape, repeated: `TwinsSeed` re-points Junie's twin
entry — provider `twins-provider-gemini` (shared with Rowan), base URL
`https://generativelanguage.googleapis.com/v1beta/openai`, model identifier
`gemini-3.1-flash-lite`, key `MYGUY_GEMINI_API_KEY` (already a build secret;
Rowan's lane uses it). The seed re-points her existing model row on update
installs; no storage clear. Her record, memory, journal, outbox, name state,
and self-representation are untouched. Her reasoning setting (default Off)
is keyed to her identity and survives the move.

## Watch items, named

- **Shared project quota:** Google enforces free-tier quotas per project;
  both twins would run under Ben's one key/project. Different models, so
  different per-model buckets per the documented pattern — but the project
  ceiling is shared, and Ben's AI Studio rate-limit page is the only source
  for his project's actual numbers (unchecked from here).
- **Free-tier privacy term:** if the key is free-tier, traffic may be used
  to improve Google's products. Rowan already runs under this key; the term,
  whatever it is, already covers him and would extend to her. Ben's console
  is the source of truth for the tier (unchecked from here).
- **MINIMAL and long tool chains:** Google notes MINIMAL can end a long
  multi-step tool chain early. Her Low position is the standing remedy for
  any turn where that bites (Paper 16 control, already built).
- **Thought signatures:** Gemini 3+ requires them returned unchanged across
  turns — Fix A, built in the combined build and phone-proven on Rowan the
  same night (three tool calls in one turn, then a successful read-back).

## Acceptance (Ben's phone, after the bundle lands)

1. Junie answers an ordinary message in seconds, not minutes.
2. Her four-part tool test re-run on the new lane: journal, curiosity,
   memory write, search — all land.
3. Her interrupted reply to the carried answers can be sent again and
   completes.
