# sync fm 4.0 — the told check moves before the pile cap: scope (2026-12-18)

Written at Ben's tap ("Scope the fix — told check before the cap", 2026-12-18 21:07 MST). Base: the shipped 3.8 tree (`apk/syncfm-38/`). The 3.9 diagnostic's instrumentation does **not** ship forward (its scope's discipline); this build is 3.8 plus the one reorder. Nothing builds until Ben taps this scope.

## 1 · The fault, proven

The 3.9 Cycle Trace on Ben's phone (2026-12-18 20:57): six consecutive production cycles, target ai — **pre-cap 23, pile 11, allowed 0**, write and offer never reached. The loop runs and the gather returns; the book refuses every story the pile cap lets through, because the shipped gather caps the pile (twelve, freshest-first, at most four per source) *before* the book is consulted. A topic whose freshest twelve are told validates zero forever, however much untold material sits below the window. Register on Ben's phone at the reading: 127 told. Case file: `SYNC-FM-STALL-CASE-2026-12-18.md`.

## 2 · The fix — one reorder

In the gather, the told check moves ahead of the pile cap:

- After the feeds' items are merged, deduped and sorted freshest-first (exactly as today), each item is asked against the register through a **read-only told lookup** on the Producer: is this story's title key or source link in the told set — the same proof-only doorway the 2.9 strip settled (exact title, exact link, nothing else).
- Told items are dropped there. The pile cap (twelve total, at most four per source) then applies to the **untold** survivors, as it does today.
- `produceOne`'s validate walk is unchanged: it re-checks the capped pile as today, and adoption and markTold happen exactly where they happen today — only for stories actually taken.

The lookup is read-only by design: it mints no ids, adopts nothing, writes nothing. (Checked first-hand in the shipped code, 2026-12-18 21:07: validate() adopts an accepted story as an *untold* entry and only markTold writes the register, so even validate itself ahead of the cap would not bury stories — the read-only lookup is chosen because it is cleaner, not because the alternative is dangerous.)

## 3 · What does not change

- The cap itself: twelve total, at most four per source — the numbers stand; only their position in the order moves.
- The doorway: exact title key or source link refuse; nothing else refuses. The accepted 2.9 cost stands (a re-headlined story under a different link can air twice).
- The register: format, location, and contents untouched; no expiry, no pruning — told-expiry remains the separate, unruled design question named in the case file.
- Blocks, the dry mark, steering, the Writer cascade, Kokoro, the catalogue: untouched.

## 4 · Acceptance

- **Bench:** a new fixture reproducing the trace's signature — a merged pile whose freshest twelve are all told with untold stories below the window — must now cap to untold stories and validate above zero. The 3.8 suite (420) carries; any bench pinning the old cap-before-check order is updated and named in the build report.
- **Phone (Ben's ear, the real test):** with the phone's current register untouched, install, press play — she speaks, drawing on stories below the old window, and the HISTORY count climbs past 127.

## 5 · Build identity

Fresh package, per the standing delivery rules — the lineage count rolls past the 3.9 diagnostic: **sync fm 4.0**, package `ca.mrnight.syncfm28`, versionCode 21, versionName 4.0.0, drawer label "sync fm 4.0", corner tag SF 4.0, hold-music cache `airport_lounge_40.mp3`. Delivered as one APK labelled exactly `sync-fm-4.0.apk`.

## The trade

Scoping and building this now keeps the evening on the stall case: the three-stories stop (2026-12-18 13:47) stays open and undiagnosed behind it, and the structural questions from the case file (a designed dry state, operator telemetry in release builds, told-expiry) stay unruled, awaiting their own sittings. Nothing else named is displaced.
