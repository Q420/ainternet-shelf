# sync fm 6.8 — the NVIDIA lane learns to fall back (scope paper)

**Authority:** Ben, 2026-12-19 21:24 MST: "Do whatever you think is going to get us a working radio," with his design stated in the same breath: fallback models on NVIDIA's one API first — *"If Nvidia is giving us fallback models on one API maybe that's how we should operate it"* — and the other APIs as the fallbacks beyond NVIDIA's total limit (his correction: "Then the other, not none of the other").

## 1 · What the evidence says (all probe-proven tonight, NVIDIA-400-PROBE-2026-12-19.md)

- The 6.7 room run's stage line: Scout gathers (72 candidates), the told filter rejects nothing, **every Writer lane fails** — NVIDIA 400, Groq 429, OpenRouter silent. The station starves at the Writer's door.
- NVIDIA's 400, probed with the app's exact request on Remmy's own key: **"DEGRADED function cannot be invoked"** — NVIDIA's hosted function for `nvidia/nemotron-3-ultra-550b-a55b` is degraded on NVIDIA's side. Identical with and without `reasoning_budget`. Not our request, not Ben's key, not fixable from here.
- The sibling `nvidia/nemotron-3.5-lightning-30b-a3b` on the same API and key **answers 200**, and accepts `reasoning_budget: 0` — with the field set it returned clean content, no reasoning phase, 19 tokens. Ben's reasoning-off ruling (2026-12-17) works on the fallback exactly as designed.

## 2 · The change — one mechanism

The Writer's NVIDIA lane becomes a **model cascade inside the one NVIDIA API**, under Ben's key and NVIDIA's total allowance:

1. `nvidia/nemotron-3-ultra-550b-a55b` (the flagship, first, as today).
2. On any failure of the kind the cascade already falls through on (refusal, silence, short answer, error): `nvidia/nemotron-3.5-lightning-30b-a3b`, identical body, `reasoning_budget: 0` as today.
3. Only when **both** NVIDIA models have failed does the cascade move on — to Groq, then OpenRouter, exactly as today. The other APIs are the outer fallbacks, beyond NVIDIA's total limit.

Nothing else changes. The 6.7 diagnostic instrumentation **stays aboard, untouched** — it is the instrument that proves this fix in the room, and the face line must now also say **which NVIDIA model** answered or failed (a small extension of the lane record, named in the build report). Groq's 429 is a rate limit doing what rate limits do; with a healthy NVIDIA lane it returns to being a true fallback and is not touched.

## 3 · Acceptance

- **Benches:** benches covering the lane cascade are extended to prove the new order — flagship failure falls to lightning *inside* the NVIDIA lane before Groq is attempted; both NVIDIA models down falls through to Groq as today — and every bench change is named in the build report. All other benches pass as they stand.
- **The room run (WasmDroid, node one, as before):** she **writes** — the face line shows OK cycles with the answering model named, TOLD climbing, SPK climbing as segments reach speech. That is the proof.
- **Then Ben's phone:** on a passed room run, the APK is offered to Ben the same night under the standing delivery rules — fresh package, exact filename. His phone is the final ear.
- **Identity:** package `ca.mrnight.syncfm41`, versionCode 34, versionName 6.8.0, drawer tag "SF 6.8 · LIVE SYNTHESIS", APK `sync-fm-6.8.apk`. Keys aboard as standing (presence/size only).

## 4 · What this is not

Not a redesign and not the template rebuild — the evidence says the pipeline works and one provider's flagship is down; the rebuild stays parked unless the room convicts something else. Alex's three open findings stay open and untouched. The diagnostic readout stays until the station is proven on Ben's phone; its removal is a later scope.

---

*End of paper. Governing evidence: the 6.7 stage line (Ben's screenshot, 2026-12-19 21:19 MST) and NVIDIA-400-PROBE-2026-12-19.md, both on file.*
