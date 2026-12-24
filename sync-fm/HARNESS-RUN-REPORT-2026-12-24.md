# HARNESS RUN — TERMINAL REPORT · sync fm desks' harness, first acceptance run

*Run: night of 2026-12-23/24 (times MST, from the stores' scan logs). The harness: `harness.py` in this folder. Stores preserved in place: `run1/` (the acceptance run), `run2-replay/`, `run2-replay2/`, `run2-replay3/` (the specimen replays), `run-attempt1-failed/`, `run-attempt2-failed/` (the two earlier attempts, kept as evidence). Governing paper: `SCOPE-FULL-LOOP-TEST-APP-2026-12-23.md`; combined findings: `WALK-FINDINGS-COMBINED-2026-12-23.md`. Where this report and the paper differ, the paper governs; no difference was found.*

## The headline

**The harness stands and the scan works. The chain ran Kip → Prod's plan on the cascade, and stalled at Gabe's gather — not on the machinery, but on the lanes: as configured tonight, the cascade cannot carry the desks' full packets end to end.** One lane (NVIDIA ultra) is not provisioned for the account at all; one (Groq) is too small for a packet by arithmetic; one (NVIDIA lightning) works but its connection is cut at ~270 seconds, which kills every long generation; the fourth (OpenRouter free) routes to the same unprovisioned ultra function. The render path was never reached, so Max's assembly has **not** been timed. Details and evidence below; nothing in this report claims a stage the artifacts do not show.

## How the harness works (as built)

- A file store per run is the only shared state. A reconciliation scan (every **5 seconds** in this test; the paper's production figure is ~1 minute, §3.4) reads the store, notices landed artifacts, and owes the next stage. **There are no notifications in the harness at all** — no stage was advanced by anything except the scan noticing an artifact. Scan decisions are in each store's `SCAN-LOG.txt`.
- Each desk is a lane call made by the harness program, in the inherited cascade order (NVIDIA ultra → NVIDIA lightning → Groq gpt-oss-120b → OpenRouter free ultra), with its packet assembled as the app assembles it: common core + that desk's v0.2 paper, read at use, plus the stage's inputs. The builder played no desk, wrote no stage's content, and repaired no output. The only machinery the harness itself performs: Kip's opening account (read from the keeper's own files), the mechanical word count (§3.4 — computed in code, handed to Prod's inspection as a record), stock admission (§§3.5/3.11's three conditions, read from landed artifacts), and the scan.
- Two harness-side sizings were corrected between attempts, both from the providers' own evidence, neither a change of lane, model or packet: (1) the connector helpers' caller timeout allowance (their default is a 120 s read timeout; attempt 1 died on it) — set through the helpers' own documented `NVIDIA_API_TIMEOUT`/`GROQ_API_TIMEOUT` mechanism; (2) the completion budget per stage (attempt 2: the lightning lane spent a 7,000–10,000-token budget entirely on reasoning and returned empty content, `finish: length`, 0 chars — the sizing failure the OpenRouter connector doc names; budgets raised to 20,000–32,000). A sizing probe of the plan packet at 32,000 then succeeded (finish: stop, 8,684 chars, reasoning 3,812 of 6,013 completion tokens); the probe's content was **not** used as a stage artifact — the run's plan is the scan-fired call's own output.

## The acceptance run (`run1/`) — stage by stage

| Time (MST) | Stage | Result |
|---|---|---|
| 07:02:53 | Kip — stock state | **Landed** (`00-KIP-STOCK-STATE.md`, from reddit-bank STOCK.md/INDEX.md and the final folder; catalog slice written from the INDEX's night shelves — no live fetching). 195 untold admissible entries stand in the keeper's account. |
| 07:02:53 | Scan | OWED: Prod plan — noticed from Kip's landed account alone. |
| 07:04:09 | Prod — plan | **Landed** (`01-PROD-PLAN.md`, 7,124 chars, 76.5 s, via NVIDIA lightning after ultra's 404). A ten-minute segment plan in the trim's shape: slots, targets and ranges, casting, Form A to Scout. |
| 07:04:09 | Scan | OWED: Gabe gather — noticed from the landed plan. |
| 07:08:42 | Gabe — gather | **STALLED — every cascade lane failed** (see per-lane evidence). Missing artifact: `02-GABE-RETURN.md`. Terminal state: **failed — Gabe's gather failed on every cascade lane.** |

Scout's supply, Prod's ruling, Terry's script, Prod's inspection, Ed's pass, stock admission, typesetting, render and render review **did not run** — the chain stopped at its third stage, and this report claims none of them.

## Per-lane states (configured / credential present / operationally proven)

| Lane (cascade order) | Configured | Credential present | Operationally proven | Evidence |
|---|---|---|---|---|
| NVIDIA Nemotron ultra — `nvidia/nemotron-3-ultra-550b-a55b` (registry `nemotron-mara`) | Yes | Yes (connector) | **NO** | Every chat call returned HTTP **404** in ~1 s: *"Function '8c5526a6-7ce6-4d65-b5d6-62c72144cf15': Not found for account …"* — the model is on the key's model list but its function is not provisioned for this account (the connector doc's listed-≠-served case). |
| NVIDIA lightning — `nvidia/nemotron-3.5-lightning-30b-a3b` (registry `lightning-vesper`) | Yes | Yes (connector) | **YES, for shorter calls** | Prod's plan landed through it (76.5 s, finish: stop). But generations running past **~270 s** were cut by the provider side: `RemoteDisconnected: Remote end closed connection without response` at 270.6 s (Gabe) and 271.0 s (Terry rework, replay3). Two earlier attempts also showed its reasoning budget behaviour (empty content at small budgets). |
| Groq gpt-oss-120b — `openai/gpt-oss-120b` (registry `gptoss`) | Yes | Yes (connector) | **NO** | Every desk packet was refused in ~1 s with Groq's own rate-limit body: *tokens per minute (TPM): Limit 8000, Requested ~32,400–32,700* (`rate_limit_exceeded`). A full packet (core + desk paper ≈ 32k tokens) cannot fit an 8,000 TPM free tier — arithmetic, not a transient wall. |
| OpenRouter free ultra — `nvidia/nemotron-3-ultra-550b-a55b:free` | Yes (cascade's fourth call; not itself a registry entry, per §3.4) | Connector key present | **NO** | Refused in ~1 s: OpenRouter routed it to provider "Nvidia", which returned the **same 404** for the same function id as the direct NVIDIA call. |

No desk was ever routed to a model outside this cascade, and none to a Muse model.

## The redo path — which proof this report has

**The owing proof: YES. The traversal proof: NO.**

- `run2-replay/` (seeded with tonight's specimen artifacts from `proving-run-2026-12-23/`, including the 22:03 HELD verdict and its rework call in `04-PROD-INSPECTION.md`): at 06:45:34 the scan read the seeded store, recognised the HELD verdict and its rework call, and **owed Terry's rework from the landed artifacts alone** — no notification exists in the harness, and no hand touched the store after seeding. The same owing decision was reproduced in `run2-replay2/` (06:49:49) and `run2-replay3/` (06:58:18).
- The traversal itself — Terry's reworked script landing — **did not complete in any replay**: attempt 1 died on the helpers' 120 s default timeout (lightning) plus ultra's 404 and Groq's TPM; attempt 2 on lightning's empty-content reasoning sizing; attempt 3 on lightning's ~270 s connection cut (271.0 s). The rework stage is one of the long generations the lightning lane cannot currently finish.
- In the acceptance run itself, inspection never ran, so no natural HELD or NAMED CHANGES arose to traverse. The redo proof this report carries is therefore the **specimen-replay owing proof**, with the traversal blocked by the same lane ceiling as Gabe's gather.

## Max's assembly — timing

**Not measured.** The render path was never reached (no admitted script exists), so no typeset, no Phonon bench render and no assembly ran in this test, and no duration is offered. The render window (findings M3/A6) remains unset — the paper's "unset" stands, now with the reason sharpened: the harness must first get an admitted script through the lanes. The bench itself was not exercised; whether `max-assembly/assemble.sh` runs tonight is **unchecked**, not failed — it was never called.

## Gaps and failures, named plainly

1. **The cascade, as configured, cannot carry the chain.** Ultra unprovisioned (404), Groq too small by arithmetic (8,000 TPM vs ~32k-token packets), lightning cut at ~270 s, OpenRouter free inheriting ultra's 404. This is the run's terminal blocker, and it is a lane-configuration fact, not a desk or machinery failure: the one stage short enough to fit inside lightning's ceiling (Prod's plan) completed cleanly through the scan.
2. **Stage windows (§3.4's five minutes) vs lane reality:** Gabe's stage consumed 270.6 s on lightning alone before the cascade exhausted — inside its window only because the other lanes fail in ~1 s. A stage whose generation legitimately needs longer than ~270 s cannot land on any current lane.
3. **Attempts 1 and 2 are part of this run's record** (`run-attempt1-failed/`, `run-attempt2-failed/`): both terminated at Prod's plan on every lane, for the two harness-side sizings named above. They are kept, not tidied away.
4. **The typeset step's format conversion** (admitted script → MaxAssembly events under the Joint Performance Skill v0.2) is built into the harness but **unexercised** — no claim stands for it.
5. **Ed, admission, render review:** built, unexercised, unclaimed.
6. What would unblock the test is a lane decision, not harness work: a provisioned ultra function, or a lane whose connection survives long generations, or packet sizes a free tier can carry. Naming the choice is Ben's and Alex's; this report only fixes the evidence.

## The stores

- `run1/` — the acceptance run: `00-KIP-STOCK-STATE.md`, `01-PROD-PLAN.md`, `catalog-slice.md`, `SCAN-LOG.txt`, `TERMINAL.json`, `calls/` (every lane attempt's payload).
- `run2-replay/`, `run2-replay2/`, `run2-replay3/` — the specimen replays and their scan logs.
- `run-attempt1-failed/`, `run-attempt2-failed/` — the two earlier attempts.
- `harness.py` — the rig itself; `voices/` — the Phonon voice files the assembly would have used (William: placid-barrel; Delia: delia).

*— The harness builder. Terminal report, as §3.4 requires: the run ended stalled/failed at Gabe's gather, stage and reason named above.*
