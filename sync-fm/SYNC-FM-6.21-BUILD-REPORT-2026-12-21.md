# sync fm 6.21.0 — THE SCOUT REWORK — Build Report

**Built:** 2026-12-21, on Ben's "Proceed" (16:31 MST) on the amended scope paper
`SYNC-FM-SCOUT-REWORK-SCOPE-2026-12-21.md`. The paper governed; where this
report names a builder's reading, the reading is the builder's, flagged for
Ben's word.

**The APK:** `apk/builds/sync-fm-6.21.0.apk` — 71,413,681 bytes,
md5 `5ed3d2fe332dda8f95b718ba7b8a6b6f`, package `ca.mrnight.syncfm63`,
versionCode 56, versionName 6.21.0, launcher/drawer label "sync fm 6.21.0" /
"SF 6.21.0 · THE SCOUT REWORK · BUILD 6.21.0 · VERSION 6.21.0".
Signature verified: signer SHA-256 begins `497a1704` (the standing keystore).
Ben's embedded keys ride inside as `assets/embedded-keys.txt` (142 bytes —
presence and size only, never opened). Base tree `apk/syncfm-6200` copied to
`apk/syncfm-6210`; the shipped 6200 tree was never edited.

## Benches — 1,485 PASS / 0 FAIL

- **Carried from 6.20.0: 1,448.** The named reworks below net **+2 → 1,450**.
- **New: PoolBench, 35 checks** — the paper's benches.
- **Final: 1,485 PASS / 0 FAIL** (`bench-6.21.0-2026-12-21/run_benches.sh`).

Replaced / reworked benches, each named in its bench's header and in the
suite header:

- **ProgrammeBench §6** — was THE MIRROR, now THE BANK: the Arctic Shift
  address pin and the stickied-pass pin **retire with the Mirror**; the
  section pins Bank.PULL_URL and `Bank.pickFrom` under the mirror's
  discipline (longest untold clearing the floor, told by post ID, the
  shelf's own entries only). §8's slot-source pin reads the pool doors
  (drawPile / pickFrom / drawVideo) and pins the erased live calls' absence
  from the service.
- **DoorwayBench §(c)** — **REVERSED by Leg 4**: the fixture (a
  near-identical headline from a second outlet on the same harbour ferry
  agreement) was ACCEPTED under 2.9's two doors; the event door refuses it,
  and the pin now reads REFUSED, plus a new pin asking the door as a
  question (`isToldEvent`). §(d) (a different event carrying the told gist
  verbatim) and §(e) (the grey zone) stand ACCEPTED — the door's
  conservatism, pinned.
- **ToldWindowBench** — the fixture's 23 stories are now 23 distinct events.
  The old serial-numbered template titles ("Northern valley report N
  crosses the river") are one happening under the event door's measure —
  because under that measure they are. The window arithmetic (12 told, 11
  below) is unchanged and now stated over stories the book can tell apart.
- **AsksBench §13** — the fallback-order pins read the Gatherer's source,
  where the merge and the CBC door now stand; the guard reads as the rework
  states it (the general shelf standing dry after intake).
- **DarkFormBench §2** — the video slot reads the stocked transcript
  (`videoEntry.transcript`); the production caption fetch's absence is
  pinned.
- **FillBench §5** — the video producer's byte-for-byte pin against the
  6.15.2 tree **retires** (6.21 rewires that producer by design); the pin
  reads the rework's shape.
- **PlayRoadBench** — the gather-flag pin reads the Gatherer (the flag is
  set/cleared there now; the field stands on Scout).
- **StallBudgetBench** — the gather half re-aims at
  `Gatherer.GATHER_SILENCE_MS` / `Gatherer.joinWithSilenceBudget`, the
  budget's new home; the lane half is untouched.
- **WidenedPileBench** — the live-gather timing report retires with the
  gather; the tail asserts the erasure (no `gather` / `gatherFeeds` /
  `fetch` / `parse` stands on Scout).
- **FaceliftBench §6 / VideoLayerBench §2** — the standing identity
  reworks: 6.21.0 · THE SCOUT REWORK, `airport_lounge_63.mp3`, the
  syncfm63 origin.

## The erasure inventory (Leg 2)

Every production-path live dependency in the 6.20 tree, its fate, and where
its machinery stands now:

| # | Live dependency (6.20 call site) | What it fetched | Fate |
|---|---|---|---|
| 1 | `Scout.gather` / `gatherFeeds` (PlaybackService produceOne + produceNewsSlot) | The strand's whole feed table, live, per production cycle/slot | **ERASED** from Scout and both call sites. The fetch/parse machinery moved to `Gatherer.fetchFeed` / `parseFeed`; production draws `Pools.drawPile` |
| 2 | The Asks merge inside `Scout.gatherFeeds` (`Asks.asksFor`) | GDELT, Wikipedia, USGS, SWPC, EONET, DriveBC, BC Wildfire, Avalanche Canada, Open-Meteo items, merged live into the pile | **MOVED** to the gather (`Gatherer.gatherShelf`); the Asks are asked only there |
| 3 | The CBC fallback inside `Scout.gatherFeeds` (`Asks.cbcFallback`) | CBC's aggregate, live, when the general pile stood dry | **MOVED** to the gather, same discipline (general shelf dry after intake; through the same intake; recorded) |
| 4 | `Mirror.fetchPosts` / `Mirror.pickPost` (PlaybackService produceStorySlot) | Arctic Shift mirror pages, live, per story-slot pick | **ERASED whole** — `Mirror.java` is deleted. The draw is `Bank.pickFrom` over the bank file; the pick discipline carried over |
| 5 | `VideoFind.search` (PlaybackService produceVideoSlot) | The YouTube results page, live, per video slot | **MOVED** to the gather (`Gatherer.gatherVideos`); production draws `Pools.drawVideo`. `VideoFind.pick` / `parseCandidates` (pure) stand for the gather and the pools |
| 6 | `Captions.fetchTranscript` (PlaybackService produceVideoSlot) | The caption track, live, per video slot | **MOVED** to the gather (fetched for the presumptive pick, stocked with its pool entry); production reads `videoEntry.transcript` |
| 7 | The feed fetch/parse inside Scout (`fetch`, `parse`, `ProgressInputStream`, `joinWithSilenceBudget`, `GATHER_SILENCE_MS`) | Every feed's bytes | **MOVED** to Gatherer, with per-feed failure reporting added (the record names the failure: HTTP code or exception class) |

**Examined and exempt** (not content sources; standing machinery the paper
does not move): the Writer's lanes (`Writer`, `LaneDiagnostic` — the writing
and judging roads, themselves the cascade the judge rides), `PhononVoice`'s
voice-file fetch (a one-time essentials adoption; the essentials ride in
the APK since 6.4 and no download is attempted when they stand), and the
Asks' own wires (`Asks.java` — asked only by the gather, as papered).

**The audit** (PoolBench §1, over the shipped tree): no file outside
{Gatherer, Asks, VideoFind, Captions, Writer, LaneDiagnostic, PhononVoice}
opens a network connection; `Mirror.java` does not exist; PlaybackService
holds no `Scout.gather(`, no `Mirror.`, no `VideoFind.search(`, no
`Captions.fetchTranscript(`; Scout opens no connection and asks no Ask.
**No live path was left standing "just in case." Nothing on this list could
not be erased.**

## Changed files vs the 6200 tree

- **NEW** `Gatherer.java` — the station's only fetcher: the daily gather
  (per-strand shelves through the one intake), the bulletin cycle, the
  video gather, the bank pull, the gather record, the loop (switch-on
  gathers, then bulletins every 30 min, daily gathers at 05/13/21, the
  bank-pull check at each daily gather).
- **NEW** `Pools.java` — the pool store (`pools.txt`, shelf home or
  app-private): shelves by strand name, DAILY / BULLETIN expiry, the draw
  in the gather's old shape (unexpired → freshest-first → told drop →
  standing cap), video stock with transcripts, the told prune.
- **NEW** `Bank.java` — the bank reader over the harvest format
  (`reddit-bank.md` in the pools' home), `PULL_URL` = the shelf's published
  bank file, seven-day staleness, `pickFrom` under the mirror's discipline.
- **DELETED** `Mirror.java`.
- `Scout.java` — the live gather erased whole (gather, gatherFeeds, fetch,
  parse, the silence budget, the Asks merge, the CBC door); the registry,
  the catalogue and the pure pile helpers stand; PILE_MAX / PILE_PER_SOURCE
  package-visible for the pools' draw.
- `Producer.java` — the event door (Leg 4) behind title and link, in both
  `validate` and `isTold`, plus `isToldEvent` asked as a question.
- `PlaybackService.java` — the four production call sites rewired
  (produceOne and produceNewsSlot → `Pools.drawPile`; produceStorySlot →
  the bank; produceVideoSlot → `Pools.drawVideo` + the stocked
  transcript); the gather thread started with the run in both modes;
  `Pools.init` / `Bank.init` at engine start; both production loops await
  the first gather at their heads; the cache name `airport_lounge_63.mp3`.
- `Writer.java` — `callForJudge`: the judge's door on the standing cascade
  (floor one word, no broadcast brief, no edge guard).
- `Diag.java` — additive only: the gather record (`noteGatherRecord` /
  `gatherRecord`) and pool events (`notePoolEvent` / `poolEvents`), cleared
  in `resetRun`. The face line's grammar is untouched.
- `SetupDrawer.java` — the build line. `VideoLayer.java` — the ORIGIN.
- Nothing else in the tree differs (resources, assets, manifest template
  byte-identical to 6200).

## Builder's readings (named, per the standing rule)

1. **The gist door's bar stands at 90%, not 80%.** The design arithmetic
   this build started from put the gist bar at 80% containment. The
   fixtures convicted it: two *different* earthquakes told in the USGS
   formula share 9 of 11 gist tokens (0.82) — the template is identical,
   the place and numbers are the event. At 80% the door convicts different
   events. At 90% it opens only for near-verbatim gists (the syndicated
   wire case). The reading is written into `Producer.eventMatch`'s own
   header, and PoolBench §2 pins both sides of it.
2. **The event door's known miss is pinned, not tuned away.** A wire's
   own-words headline on the same quake ("Strong quake kills four in
   eastern Turkey" against the Survey's formula headline) shares one
   significant title word and does not match. The door is deliberately
   conservative; the miss is named in the code and pinned in PoolBench §2
   so it is a known price, not a discovered one.
3. **The CBC guard reads "the general shelf stands dry after intake"**
   (kept count zero after the told drop *and* the judge), where 6.20 read
   "the pile stands dry after the told drop, before the cap." Same law —
   never a foundation, consulted only when nothing stands — stated over
   the pipeline that now exists. AsksBench §13 pins it in the new words.
4. **The bulletin cycle carries no lane judge.** The Asks' own thresholds
   shape the local conditions; the mechanical gate (administrative items
   never stand) sits on that door, the lane gate does not. Written into
   Gatherer's header.
5. **The video gather stocks up to six candidates per query**, transcript
   attached to the presumptive pick's entry (the first in-band untold
   candidate at gather time). A production pick that differs from the
   presumptive (e.g. the presumptive was told by an earlier slot) draws an
   entry without a transcript and carries no dark form for that slot —
   the standing captionless-video behaviour, over stock.
6. **The evergreen tier is not in Pools.** The bank keeps its own book and
   file (the paper's Leg 6 gives it its own discipline: weekly, by post
   ID); Pools carries the daily and bulletin tiers.

## What stands unproven (phone proofs owed)

- **Everything on Ben's phone.** The benches prove the machinery; the
  station's acceptance is Ben's ear and screen, as always: the first
  gather stocking the pools at switch-on, a chunk produced wholly from
  stock, story slots telling from the bank, a video slot's dark form from
  a stocked transcript.
- **The network-kill test the paper names:** kill the network mid-day and
  the station keeps its schedule from the pools. Bench-provable only in
  shape (production holds no fetch to kill); the lived proof is Ben's.
- **GDELT live answering** — unproven from the VM's shared address since
  6.18 (429s); the gather now depends on it three times a day. The gather
  record will name its failures plainly on the phone's own address.
- **The bank pull's first landing.** The bank file shelved with this
  report is the harvest's current state — **6 entries, all r/LetsNotMeet**
  (the harvest is still running against hostile doors: PullPush 429,
  Arctic Shift 500, Reddit 403). The pull address serves a real file; the
  draw is proven by bench fixtures in the harvest format. Story slots
  will stand short often until the bank deepens — the diagnostics line
  says so when it happens, by design.
- **The lane judge's live answers.** The intake pipeline is proven through
  its seam with a fixture judge; the cascade's real verdicts, and their
  quality, are a phone-side proof. With lanes silent the record says
  "lanes silent — mechanical gate only" and the pools stock on the
  mechanical gate's word.
- **The instrument cap number (2)** stands as the paper adopted it —
  Remmy's proposal, Ben's to strike; it lives in one named constant
  (`Gatherer.INSTRUMENT_CAP`).

## Shelved with this report

To `Q420/ainternet-shelf`, folder `sync-fm/` (gh contents API, sizes
verified after upload): this report, `build_syncfm6210.py`, and
`REDDIT-BANK.md` (the bank the pull address serves).
