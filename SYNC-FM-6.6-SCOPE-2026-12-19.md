# sync fm 6.6 — Scope Paper

**Written:** 2026-12-19, Remmy's hand, from Ben's design as settled in chat 19:41–19:47 MST.
**Authority:** Ben's order, 2026-12-19 19:47 MST: "make it so" — given to the design in §§2–3 below, in the terms stated there.
**Builds on:** the 6.5 tree (`apk/syncfm-65`). 6.5 stands approved; 6.6 supersedes it as the phone candidate. The APK is withheld from Ben's phone until the room test in §7 passes — the standing playground rule.

---

## 1 · Why

The station starves. The 6.5 signal-flow trace (`SYNC-FM-6.5-SIGNAL-FLOW-2026-12-19.md`) proved the pipeline cannot jam — every wait is bounded — so a silent station is a **starvation loop**: a cycle that completes correctly, yields nothing, and repeats. Ben's diagnosis, in his words:

- 19:41 — *"If the issue is not enough sources open it up to the full 100 and something that we originally found."*
- 19:42 — his bet: the live pool is small; *"54 stories was the whole of it"* — she eats a topic's fresh pool fast, and then the researcher brings back the same headlines to a book that throws them all out.
- 19:43 — *"What catalog is 82 feeds? … Their pool. Pool pool."* — corrected, and accepted: **the pool she actually lives on is the pile: 12 stories at a time, at most 4 from any one source.** Everything upstream of that cap is scenery.
- 19:45 — *"We need to find the middle ground what's the appropriate amount of stories to find and have in the block What's the appropriate amount of stories to have in the buffer? To make sure that streams doesn't stop gathering should only happen once at the very beginning of the press play."*
- 19:46 — *"That's why we have the buffer it just feeds them all the time. It keeps stories coming in so the blocks constantly have something to feed the buffer."*

The fix is his design, not a patch on the fault: **one gather at the beginning, a pile sized like a stock instead of a snack, and the inside of the house — blocks feeding the buffer, the buffer feeding the speaker — in constant motion off that stock.** No machinery is added. The per-cycle re-gather — the loop that could starve forever in silence — is removed.

## 2 · The design (Ben's mechanism, whole)

1. **Press play → one gather.** One sweep, every eligible topic, everything fresh (the 48-hour ingest gate stands). That sweep is the only gathering of the session. The stock it brings in is what the station has until stop.
2. **The stock fills the blocks.** Each topic's gathered, told-filtered candidates are held as that topic's stock for the session. The Writer writes from stock into the topic's block of ten, as today.
3. **The buffer feeds constantly.** Blocks feed the buffer; the buffer feeds the speaker; production keeps the buffer standing full behind the speaker for the whole session — the buffer law, served from stock instead of from re-gathering.
4. **Stop is a new beginning.** Off means off (the power law stands; the buffer dies at off). A fresh press play is a fresh gather: the world is re-swept and the stock rebuilt, with the book applied as it then stands.
5. **A topic out of stock rests.** When a topic's stock is exhausted, that topic rests for the rest of the session. No re-gather, no retell — both are machinery already cut, and neither comes back. General news and the other topics carry the stream.

## 3 · The numbers (the middle ground, as proposed to Ben 19:45 and carried in his "make it so")

| Quantity | Was (6.5) | 6.6 | Why |
|---|---|---|---|
| Pile ceiling per topic per gather | 12 | **40** | A stock, not a snack — hours of material for a fat topic; for a thin topic, simply everything there is. |
| Per-source guard inside the pile | ≤4 | **≤6** | Diversity guard kept, loosened to fit the bigger pile: one fast wire still cannot flood a topic. |
| Buffer depth (written stories standing by) | 3 | **5** | ~5+ minutes of runway: a write must stall five straight minutes before silence can reach the microphone. |
| Block size | 10 | 10 (stands) | Ben's standing reservoir; not in question tonight. |
| Writer poll | 10 s | 10 s (stands) | Now polls stock and buffer state only — no network. |
| Ingest age gate | 48 h | 48 h (stands) | Ben asked its measure at 19:41 and let it stand. |

## 4 · The changes (from the 6.5 tree)

1. **Gather once per session.** At engine start, sweep every eligible topic once and build the per-topic stock (the existing gather, the existing told-drop applied to the stock at build time, the existing dedupe). Production thereafter draws from stock only. The per-cycle gather call in the production loop is **removed**.
2. **Pile caps raised** per §3 (12 → 40, per-source 4 → 6) in the one place the caps live.
3. **Buffer take 3 → 5** in the one place the buffer depth lives.
4. **Dry machinery reduced to a stock fact.** The per-cycle dry-mark set existed to pace re-gathering. With no re-gathering, a topic whose stock is empty and whose block is empty is simply *resting*: production skips it for the session. Remove the cycle dry-mark machinery; keep at most a per-topic stock-exhausted flag.
5. **The per-write proof check stays.** Stock is told-filtered at build time; a story can still sit in two topics' stock, so the Producer's proof-only validation at write time (exact title/link) remains the guard, exactly as shipped. Stories are still marked told at write time.

## 5 · Untouched

- The feed catalogue as shipped (the verified survey set in the Scout sources asset) — **and the builder counts it first-hand from the shipped asset and reports the true count in the build report.** The "82" in the record is a survey figure, challenged by Ben at 19:43 and never verified against the shipped file. Palette, not cupboard.
- The 48-hour ingest gate; freshest-first order; gist cap; cross-feed dedupe.
- The Writer lanes, their order, their keys, their silence budgets — all of it.
- The book: register format, told-at-write, proof-only doorway, never-expiring told.
- Phonon, the 32 voices, the device-voice fallback, hold music.
- The face, the SETUP drawer, topics two-homes + the seed, steering (button steers, box toggles), the self-contained payload.
- Identity rules: new package, incremented version (see §7).

## 6 · Edges (ruled by Ben's simplicity rule; named here so they are seen, not found)

- **Topic toggled ON mid-session:** it has no stock — it was not in the opening sweep. It joins at the next press play. (The once rule, read strictly: gathering happens at the beginning of a press play, and only there.)
- **Topic steered to whose stock is spent:** the steer lands on a resting topic; its block is empty; rotation carries on to stocked topics. No special case.
- **Restart inside a session (stop → play):** a fresh gather, per §2.4. If the world has published nothing new and the book holds the rest, the stock is honestly thin — that is supply, not machinery, and this build's promise is that machinery can no longer counterfeit it.
- **Long listen:** total stock across 11 topics at the new ceiling is up to ~440 stories ≈ 7+ hours at ~1 minute a story. A listen longer than the stock outlasts the design; the stream then rests on general news' stock and whatever remains. Named, not solved — the middle ground is tonight's ruling, and this is its edge.

## 7 · Acceptance

- **Benches:** the 6.5 suite carried, minus benches for machinery §4 removes, plus new benches proving: (a) exactly one gather per engine start, and zero gathers thereafter, across production cycles, steers, and buffer drains; (b) stock is consumed once each and never re-gathered; (c) pile ceiling 40 / per-source 6 at the cap boundary; (d) buffer stands at 5 when stock allows; (e) a stock-exhausted topic rests and production skips it without error; (f) a fresh start after stop re-gathers. Negative-space audit for the removed per-cycle gather path and the dry-mark machinery, per the 6.5 pattern.
- **Pre-ship validation:** keys aboard (presence/size only), payload integrity against 6.5's, the shipped catalogue counted and reported (§5).
- **The room test, on the finished tree, before the APK is offered to Ben's phone:** the scoped protocol — one guest, one install, one continuous session: cold open, press play once, she writes from the opening stock; then stop → start cycles in that same session, a fresh write confirmed after each start, ≥60 seconds' dwell between stop and next start, per-cycle record (HISTORY before/after, dwell, screenshot at each write). If she never writes on the first start, that is the answer — report and stop. A forced fresh session or reinstall = NOT RUN, never substituted.
- **Identity:** package `ca.mrnight.syncfm39`, versionCode 32, versionName 6.6.0, drawer tag "SF 6.6 · LIVE SYNTHESIS", APK `sync-fm-6.6.apk`.

## 8 · What this build does not do

- No diagnostic log lines, no pill changes (Alex's proposal of 19:39 sits with Ben, unruled — not in this scope).
- No lane changes, no catalogue additions (the "full 100 and something" of 19:41 is answered by the pile ceiling: the shipped catalogue's fresh stock is no longer capped at 12 a topic — widening the catalogue itself is a separate paper if Ben calls it).
- No retell, no re-gather, no background fill — the cuts of 6.5 stand.

---

*End of scope. The builder receives this paper whole. Any fork not settled here is settled by Ben's standing rule: whatever is most simple and reduces the most clutter — and reported as a named judgment call in the build report, never buried.*
