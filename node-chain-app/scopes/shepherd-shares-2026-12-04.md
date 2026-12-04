# Shepherd Shares — Ben's ruling and build record, 2026-12-04

## The ruling (Ben, in his own words)

"Now we have certain people sharing APIs — we need to make sure that there's a way to tell that their lane isn't overdoing anybody other's lane and that we can still have it work with the usage and limits." Then: "We divide the usage between three people and once they've hit their third cap then they're done." Fork settled by Ben's tap: **divide by however many share that pool** (not fixed thirds). Build approved by Ben's tap: "Make it so" (14:15 MST).

## The design as built

- Each shared pool with a **documented daily requests cap** (api-limits.json, unit "requests" with a limit_per_day) divides equally among the residents profiled in the Shepherd whose room chain draws on it. Division is by the actual sharers, resolved from the chains (the chain is the truth — profile binding lists can lag a lane change).
- **Shares are hard.** An unused share is never borrowed. That is what makes a share protection rather than accounting.
- A resident's draws are counted from the **house telemetry** in the UTC day — every send that left the house, walks included — on the pool's models, attributed to her own agent ids.
- The **share gate** sits inside `shepherd.gate_refusal` as the last check (after the provider envelope, the derived pool gate, and the counted daily-cap gate), and inside `validate_resident` for work sends. server.py's three room-ask consults now pass the resident, so a share-spent resident is held **alone**, with the refusal naming her share, her count, and that her lane-mates' shares are untouched. The whole-pool gates remain as backstop for draws that belong to no resident.
- The Shepherd's report carries a **SHARE line** per resident on a capped pool: hers N of cap/day among K residents, used, remaining. (Ben's first ask was "a way to tell" — the accounting is visible, not just enforced.)
- **Tess received a Shepherd profile** (she had none), so her draws are attributed and the Shepherd can advise her sends.

## Where shares do not apply, and why

- **NVIDIA Nemotron pool:** documented as rate-metered (~40 requests/minute) with `limit_per_day: null`. There is no daily number to divide, so no daily share exists there. At the town's two-minute heartbeat, a resident draws at most 0.5 requests/minute; every Nemotron rider together cannot approach the rate. Starvation by volume is structurally impossible at town pace. (This corrects the scope as first presented to Ben, which said the Nemotron lane would split; the correction was named to Ben in the delivery message.)
- **Cloudflare neurons:** a neurons pool, not requests, with a single resident member (Aster). The derived pool gate already guards it; a share of one is the pool itself.

## Live state at build time (UTC day, counted)

- Gary: share 250 of 500 (Gemini Flash-Lite, 2 sharers), used 21.
- Alec: share 250 of 500, used 64.
- Ernie: share 50 of 50 (OpenRouter free, sole sharer), used 59 — he stands held by the pool gate as before; the share changes nothing for him today and protects his portion on every future day.

## Proof

- Scripted: synthetic telemetry — Gary at 250 held alone while Alec at 3 passed; Ernie at 49 passed, at 50 held; Ember and Tess correctly carry no share; Tess known to the Shepherd. All assertions passed.
- Live: room restarted (restart-20261204-141809); Shepherd report shows the SHARE lines; a sitting with Alec (under his share) passed the gate and was answered.

## Known edge, named

Walks are not Shepherd-consulted (they never have been — the walking engine sends through the runtime, not the room's gate). Their draws **are** counted in telemetry, so a share spent walking is spent when the resident next sits or works. Nobody can walk around a share; the refusal simply lands at the next consult rather than mid-walk.

## Files

- `shepherd.py` — `share_state`, `_share_gate`, `_pool_sharers`, `_resident_bindings`, `_utc_day_rows`; `gate_refusal(..., resident=None)`; report SHARE lines.
- `server.py` — the three room-ask consults pass the resident.
- `shepherd-profiles.json` — Tess's profile added.
- Backups: `backups/shepherd-pre-shares-20261204.py`, `backups/server-pre-shares-20261204.py`, `backups/shepherd-profiles-pre-shares-20261204.json`.
