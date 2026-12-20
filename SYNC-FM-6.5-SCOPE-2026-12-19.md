# sync fm 6.5 — Scope Paper: The Bare Pipeline

*Written by Remmy's hand, 2026-12-19, from Ben's rulings in chat that evening. This paper governs the 6.5 build. Anything not named here is out of scope.*

## 1 · The one issue, and Ben's diagnosis

The station gathers but does not write — on Ben's phone across 6.2/6.3, and in the Appetize room on 6.4, keys aboard, on a clean play. Ben's diagnosis, his words in substance: somewhere there is a hidden layer where writing was *forced*, and the forcing is not allowing writing to happen naturally. The background fill is that layer: a band-aid laid over the original mechanic — *off means off, nothing runs in the background* — instead of asking why the natural path could not keep a story ready on its own.

Ben's standing decision rule for every fork in this paper: **whatever is most simple and reduces the most clutter.** His sequencing: **the pipeline works as intended first; the rest is addressed after.**

## 2 · The bones — what the pipeline is when this build is done

1. Play is pressed. Scout gathers for the topic whose turn it is.
2. Producer checks the pile against the told book — proof only, exact title or source link (unchanged since 2.9).
3. The Writer writes one story into that topic's block. Blocks hold ten. The buffer takes three at a time from the block. The voice speaks from the buffer.
4. Production stays one block ahead of the speaker.
5. When a topic gives nothing, it is marked for this cycle and the writer moves on. When nothing anywhere gives, the writer sleeps and looks again on a plain timer. Nobody waits on a signal.
6. Off means off. Nothing runs in the background. Nothing writes before play asks.

## 3 · The cuts — everything named here comes OUT

1. **The background fill** (5.3): the fill run at app open and after a stop, its production loop, and the FILLING pill state.
2. **The latch as a writer gate** (5.1/6.4): the writer never waits on the change latch. The poll-and-sleep loop replaces it. Dry marks become per-cycle marks, cleared when a new cycle begins.
3. **The dry-expiry machinery** (6.4's ten-minute bound): out with the latch. The per-cycle mark and the sleep between cycles are the whole throttle.
4. **The fifty-back retell and the gap order** (5.0): out. When the world gives nothing new, she waits and the pill tells the truth. No forced old stories.
5. **The blocks-store** (5.3): out. Blocks live in memory for the run. The told register stays — it is her memory, not stock, and it predates the store.
6. **The 24-hour stale-stock discard** (5.3): out with the store.
7. **The epoch machinery** (6.4): reduced to whatever the surviving threads genuinely need. If no thread can outlive a run once the fill is gone, it comes out entirely. The builder reports which, with the code as evidence.

## 4 · What stands untouched

Scout's gather (the 82-feed catalogue swept by topic name; general news takes its feeds unfiltered) · the proof-only doorway · blocks of ten · the buffer, three at a time · the Writer and his lanes in their standing order · Phonon and the 32 voices · topics in their two homes with the seed (6.4) · the self-contained payload — Ben's keys, the voices, the model, inside the file (6.4) · the SETUP drawer as Ben designed it · the face and her corner.

**Named as NOT in this build:** the device-voice removal (Ben's proposal, 2026-12-19 18:19) — it is "the rest," addressed once the pipeline works. Likewise the parked NVIDIA 400 question. Neither is absorbed here.

## 5 · Acceptance

- **Benches:** the bones exercised (gather → check → write → block → buffer), plus negative space: the fill, the latch gate, the retell, and the store provably absent from the tree — the same grep-level audit that proved Kokoro gone in 6.0.
- **Pre-ship validation, at the bench, before any upload** (Ben's rule, 2026-12-19 18:33): the file itself is checked — keys payload present and sized, voices and model aboard, package and version right. A session never opens with troubleshooting.
- **The room test, on the process tree:** one session — open, press play. Node one: *does she write, naturally, with nothing forcing her?* If yes, the stop/start cycles on the set interval (a write confirmed and at least sixty seconds after each start), counted to ten or the minutes' end. If no, the stall is the finding and the reason now has nowhere left to hide — the tree's next branch is designed from what the bare pipeline shows.
- The APK does not go to Ben's phone until the room test passes. His phone is the final ear.

## 6 · Identity

Package `ca.mrnight.syncfm38` · versionCode 31 · versionName 6.5.0 · drawer tag SF 6.5 · standing keystore · manifest components fully qualified · built from the 6.4 tree with the cuts above and nothing else.

## 7 · The trade

Everything else waits behind this: the Technical Breakdown edition, the device-voice question, the programme sitting. The pipeline earns its proof first, per Ben's sequencing.
