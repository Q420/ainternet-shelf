# Step 1 — phone evidence (2026-12-25 evening)

The server half of Step 1 passed (fixture Ariel sealed + verified +
retrieval exercised, server-side). The phone half is the gate, per
Ben's ruling that birth must happen on his phone. Record of the
phone runs:

- **v1 (21:5x build):** died at import — `ZoneInfo("America/
  Dawson_Creek")` in dl/engine.py: no tz database in the embedded
  Python (no `tzdata`, no system zoneinfo where Android apps can
  reach it). A phone-only gap; server tests are structurally blind
  to it. Step 0's spike never imported the engine.
- **v2 fix:** payload carries the tz database + a CA bundle,
  pointed to by PYTHONTZPATH / TZDIR / SSL_CERT_FILE; payload
  marker versioned (.ready-vN) so updates re-extract.
- **v2 phone run (22:20–22:27): FAILED.** All 3 birth attempts died
  on provider timeouts ("provider timeout after 3 attempts:
  URLError") at the first stages (attempts 2–3 at awakening_1).
  providers.chat's default timeout is 90 s, tuned for the server,
  where the same calls take ~10 s. Attempts took minutes each —
  genuine stalls, not fast refusals. The URLError's underlying
  reason is discarded by providers (only the type name survives),
  so the run could not name its own cause. Step 1 gate NOT passed.
- **v3 runner (server proof, 22:24–22:31):** attempts run as child
  processes; the parent watches history.jsonl and reports each new
  record live ("…34 records · latest: birth.carry_folded · 3m05s
  in") — the mystery-box fix, proven. Attempt 1 reached 71 records
  in 6 minutes, then died at a fold: carry estimated at **772
  tokens** vs the 350 limit — Qwen4's overshoot tail is longer
  than the earlier 368/444/459 samples suggested. Attempt 2 was
  killed mid-run by a runtime restart on Remmy's side; outcome
  unknown, not re-run (the watch, the run's purpose, was proven).
- **v3.1 (instrument build):** opens with a lane check — one timed
  raw call on the default route and one forcing IPv4, full error
  reasons printed on screen. Phone-run timeout raised to 240 s
  (NIM's known non-streaming wall ~270 s). If the check indicts
  the default route, the run forces IPv4 and discloses it. The
  phone run of v3.1 is the instrument that names the timeout cause.
