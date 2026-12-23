# TRIGGER AUDIT — sync fm 9.1.1

**Scope:** the proof-first scope Alex issued and Ben corrected and approved
(recorded in `~/workspace/night-service/SYNC-FM-LISTS.md`, 2026-12-23 15:42).
Read-only: no code was changed, nothing was built, nothing was installed,
Ben's phone was not touched.

**The standard (Ben, 2026-12-23 15:36):** "The trigger should be: as soon as
it starts playing, they're working on the next block." Play-start fires
production of the next block.

**The standing failure:** in Ben's 9.1.1 phone test (verdict recorded
2026-12-23 01:01), the pre-made hour-0 block played, and at the 01:00 turn
no phone-made block started. The phone never produced the next block.

---

## 0 · Provenance — which tree is 9.1.1 (read this first)

There are two similarly named trees, and they are not the same app:

- **The 9.1.1 source** is `~/workspace/night-service/syncfm-rebuild/`,
  package `ca.mrnight.syncfm911` (18 files, 6,007 lines), manifest
  `build-work/AndroidManifest911.xml` (package `ca.mrnight.syncfm911`,
  label "sync fm 9.1.1"), matching the delivered APK
  (`~/workspace/night-service/apk/syncfm-rebuild/sync-fm-9.1.1.apk`,
  90,809,568 B). BUILD-REPORT-9.1.1-2026-12-22 confirms the tree was
  "copied whole from syncfm910" with package-line and identity changes
  plus the BlockPlayer/MainActivity fixes.
- **The trap:** `~/workspace/night-service/apk/syncfm-rebuild/` is a
  different, earlier line — the native "sync fm 2.0" rebuild of
  2026-12-16/17 (package `ca.mrnight.syncfm`): a continuous segment
  streamer (`PlaybackService.java`, a writer thread filling a 2-segment
  buffer) with **no blocks and no block production at all**. Anyone
  auditing that tree would report the trigger ABSENT. That conclusion
  would be about the wrong app. Every citation below is from the
  syncfm911 tree.

## 1 · The event path, as traced

All paths are in `java/ca/mrnight/syncfm911/` under the tree above.

**Construction (before any play press).** `MainActivity.onCreate` builds the
ground and the desks, in this order (`MainActivity.java:149–173`):

```java
store = new Store(this);
store.seed();
store.adoptShippedBlock();
...
player = new BlockPlayer(this, this, this, store);
Production production = new Production(this, store, new Production.Listener() { ... });
player.setProduction(production);
```

So `production` is non-null before the listener can press play; the shipped
block is adopted into `rendered-chunks/<absHour>` at startup
(`Store.adoptShippedBlock`, `Store.java:156`).

**Play press → play-start.** The face's toggle reaches
`BlockPlayer.toggle()` (`BlockPlayer.java:299`); with nothing active it
calls `startStation()` (`BlockPlayer.java:396–418`), verbatim load-bearing
lines:

```java
long now = Store.currentAbsHour();
blockAbsHour = now;
if (loadBlock(now)) {
    beginBlock(true);
} else {
    if (production != null) {
        production.request(now);
    }
    startBridge("This hour's block is not ready yet — ...");
}
if (production != null) {
    // one chunk ahead, never more
    production.request(now + 1);
}
```

**This is the initiation point Ben's standard names, and it is occupied.**
At the moment playing starts, the player requests production of the current
hour (if its block is missing) and, unconditionally, of the **next** hour.

**The same request stands at the other two request points:**
- `onSequenceExhausted()` (`BlockPlayer.java:479–492`): a block that plays
  out early requests `now + 1` and starts the host bridge.
- `switchHour(long now)` (`BlockPlayer.java:494–512`): at the hour's turn
  (evaluated in `advance()` at item boundaries, `BlockPlayer.java:460–477`),
  the old hour's rendered folder is evicted, the new hour's block is loaded
  if present, and production is requested for `now` and `now + 1`.

**The production chain itself.** `Production.request(long absHour)`
(`Production.java:89–107`) dedupes against in-memory `done`/`inFlight`
sets, short-circuits to `onBlockReady` if `rendered-chunks/<absHour>/block.txt`
already exists on the store, and otherwise starts the `syncfm-production`
worker thread. `drain()` (`Production.java:109–140`) takes queued hours in
request order and runs `produce(absHour)` (`Production.java:142–325`):

Producer brief from the `rundown.txt` asset → Scout supply (RSS feeds +
`reddit-bank.md` on the store, told-book filtered) → Writer call through
the frozen lane cascade (`LaneClient.java`: NVIDIA Nemotron Ultra →
NVIDIA Nemotron Lightning → Groq gpt-oss-120b → OpenRouter free; keys from
the `embedded-keys.txt` asset) → Producer inspection call, with up to 3
write/inspect/render attempts → on-phone render via `PhononRenderer`
(line by line per speaker, 300 ms joins, into `rendered-chunks/<absHour>/`)
→ Producer render review from the files → on success, the hour is appended
to `produced-chunks.txt`, written to `programme-queue.txt`, and
`listener.onBlockReady(absHour)` fires.

**Delivery back into playback.** `MainActivity`'s listener posts to
`BlockPlayer.onBlockReady(absHour)` (`BlockPlayer.java:361–384`): a block
for any hour other than the current one "waits" (it is found on disk at
the turn by `loadBlock`); if the player is bridging, the bridge stops and
the delivered block begins. During a bridge, `bridgePoll`
(`BlockPlayer.java:738–765`) also re-checks every 20 s whether the current
hour's block has landed on disk, and handles the hour's turn. The
production thread lives in the app process; `KeepAliveService.start(ctx)`
is called by the player (`BlockPlayer.java:1104`) so the process stands in
the foreground while the station plays.

**Asset gates — all satisfied as shipped.** The delivered APK's asset
inventory (read from the APK itself) contains every asset the chain reads:
`rundown.txt`, `packet-scout.txt`, `packet-producer.txt`,
`packet-writer.txt`, `writer-broadcast-skill.txt`, `embedded-keys.txt`
(142 B), `story-bank/REDDIT-BANK.md`, `cast-profiles.txt`, `block/`
(the shipped block), the Phonon model and the voice payload. No stage of
`produce()` fails on a missing asset as shipped.

## 2 · Classification

**FAILING DOWNSTREAM.** The trigger exists, and it is wired to play-start
exactly as Ben's standard requires — initiation demonstrably happens in
the code path a play press takes. The chain dies, or can die, *after*
initiation. It is not ABSENT (the request stands in `startStation`), and
it is not DISCONNECTED (the request is issued by the play-start path
itself, not by some unrelated event, and its timing is the standard's
timing: the next hour is requested when playing starts, not at the turn).

### Why production did not start on the phone — what the code proves

"Production did not start" needs one correction from the code: production
*did* start — it was requested at play-start and the worker ran
`produce()` for hour 1. What never happened is production *finishing and
delivering*. The code shows three demonstrated weaknesses, any one of
which is sufficient to produce Ben's observed result:

1. **One-shot initiation, no retry — the smallest demonstrated defect.**
   A failed `produce()` is removed from `inFlight` and is *not* marked
   done (`Production.java:109–140`), but nothing ever asks again during
   that hour. The only request points are `startStation`,
   `onSequenceExhausted`, and `switchHour`. The 20-second `bridgePoll`
   that runs while the host fills checks whether a block has *landed*
   and whether the hour has *turned* — it never re-issues
   `production.request(...)`. So a single failure at any stage — one
   lane timeout, one failed inspection loop, one render error — ends
   that hour's production outright. The next attempt can only begin at
   the hour's turn (`switchHour` requesting the now-current hour), i.e.
   production for the 01:00 block could not even *restart* before
   01:00, and a block produced from the turn arrives mid-hour at the
   earliest, never at the turn. Ben's test asked for a phone-made block
   *at* the turn; under this code, one failure during hour 0 makes that
   outcome unreachable.

2. **Every stage after initiation is a hard external dependency.**
   `produce()` cannot complete without, in order: live RSS fetches
   (`Production.fetch`, 10 s/15 s timeouts), at least one keyed lane in
   the frozen cascade answering twice (Writer, then Producer inspection;
   `LaneClient.callLane`, 20 s connect / 120 s read), and the on-device
   Phonon engine creating a handle and rendering every section
   (`PhononRenderer.renderSection` returns −1 on any native failure,
   which fails the whole hour). There is no partial-success path and no
   offline path: the first hard failure returns `false` and (per point 1)
   is final for the hour. Note the drawer's own standing fact, carried
   in BUILD-REPORT-9.1.1: the OpenRouter lane — the cascade's last
   resort — stands **unkeyed** in the build as shipped, so the cascade
   effectively ends at Groq.

3. **Phone production had never once run before Ben's test.** This is
   the build's own paper, not an inference: BUILD-REPORT-9.1.1-2026-12-22,
   "Standing unprovens, carried unchanged from 9.1.0": *"phone production
   against the live lanes (the Writer cascade, feed gather, oEmbed
   checks, Producer inspection and on-device Phonon render have only
   ever run on the VM)."* The first execution of the chain on a phone
   was Ben's test itself. An unproven chain with one-shot initiation
   and no retry failed its first live run at some stage after
   initiation; the code cannot say which stage — see §4.

### What is NOT the cause, on the evidence

- Not a missing trigger, a missing `Production`, or null wiring:
  construction and the play-start request are both in the code as read.
- Not a missing-asset failure: the APK carries every asset the chain
  reads (§1).
- Not an hour-reckoning mismatch: player and production share
  `Store.currentAbsHour()` / `Store.hourOfDay` (`Store.java:86, 230`)
  and the same `renderedDir(absHour)`; `onBlockReady`'s
  `absHour != now` guard discards only early deliveries, which
  `loadBlock` still finds on disk at the turn.

## 3 · Code vs papers — disagreements named

1. **The delivery framing vs the build's own report.** The 9.1.1 build
   report honestly carried phone production as a standing *unproven*
   (quoted in §2.3). The delivery to Ben nonetheless centred the
   pre-made block, and Ben's test — the pre-made block as apparatus,
   phone production as the test — failed at the turn (SYNC-FM-LISTS,
   2026-12-23 01:01, his restatement). The code agrees with the build
   report's caution, not with any impression that phone production had
   been demonstrated. The gap was known on paper and still shipped as
   the test's load-bearing assumption.
2. **The machinery paper does not describe this trigger.**
   `SYNC-FM-MACHINERY-2026-12-21.md`'s trigger language (full-file grep:
   "trigger", "play-start", "next block") addresses *bumper* triggering
   at eligible joins in the produced sequence — a different mechanism.
   The play-start production trigger's design source in the record is
   the builder spec embodied in `Production.java`'s own header
   ("Production order is the current hour's chunk first, then the next
   hour's — one chunk ahead, never more"), not the machinery paper.
3. **The settled design vs the shipped block's shape (context, not the
   trigger).** The lists record (2026-12-23 00:27) that the shipped
   block's items sat *at* the hour's marks but summed to ≈20 minutes,
   so the hour burned through in ~23 minutes and the remainder was
   bridge. That is a production-content defect, separate from this
   audit's question, but it is why the hour-0 runway Ben's test
   depended on was ~23 minutes of programme plus bridge, not an hour
   of programme.

## 4 · Unchecked items

- **Which stage `produce()` died at on 2026-12-23 is UNCHECKED.** The
  only on-device traces are (a) the face's plain-words work line —
  `onProductionNote` (`BlockPlayer.java:386–390`) shows the failure
  notes ("every writing lane failed", "the Producer inspection could
  not be run", "the voices could not render", "could not finish this
  hour's block", render-review rewrites) on the face, visible only
  while playing or bridging, and nobody recorded which note, if any,
  appeared; and (b) the store's files on the phone (`produced-chunks.txt`,
  `programme-queue.txt`, `rendered-chunks/<absHour>/`), which were never
  read back. SYNC-FM-LISTS says the same in its own words: "the
  production notes live on the phone."
- **The validity of the shipped lane keys on 2026-12-23 is UNCHECKED.**
  `embedded-keys.txt` is present in the APK (142 B); this audit did not
  read key values, and validity cannot be determined from source.
- **On-device Phonon behaviour is UNCHECKED from code** — the seam
  class's native linking was itself a standing unproven in the build
  report.
- **Whether Ben's test run kept the app process alive for the full
  hour** (foreground vs back-minimized vs PiP) is UNCHECKED; the
  keep-alive service stands while playing by code, but the phone's
  actual process history is not in any record read here.

## 5 · Shelf verification (the machinery paper)

Alex flagged `SYNC-FM-MACHINERY-2026-12-21.md` as a possible Shelf hole.
Verified as follows:

- The paper **exists locally**: `~/workspace/night-service/SYNC-FM-MACHINERY-2026-12-21.md`.
- It is **absent from the Shelf**: a find across the whole local Shelf
  checkout (`~/workspace/ainternet-shelf/`) returns no such file (the
  only MACHINERY match is `sync-fm/MACHINERY-PASSAGES-DRAFT-2026-12-23.md`),
  and the GitHub connector's sync records
  (`~/workspace/ainternet-shelf.muse-github-snapshot-sync.json`, 56
  entries) contain no entry for it — again only the
  MACHINERY-PASSAGES draft is recorded.
- So the hole is real in this form: the machinery paper itself was never
  shelved; what reached the Shelf is a later draft of passages from it.
  Whether the GitHub repository holds the paper outside the sync record
  and this checkout is **UNCHECKED**.

## 6 · The phone test that completes the criterion

The acceptance criterion is an explanation from the code **and a phone
test**. The code half is §§1–2. This test — Ben's hands, ~one hour,
nothing installed — identifies the exact stage. It changes no code.

**Before pressing play (2 minutes, reading only):**
1. In the app's file-access view (or a file manager, if the all-files
   grant stands), open the station's store folder (`syncfm-shelf` on
   shared storage if the grant stands, else the app's private folder —
   the app itself names which on its SETUP card 04).
2. Note what stands in `rendered-chunks/`: which hour folders exist.
   Note the contents of `produced-chunks.txt`.

**The test:**
3. Inside an hour whose block is ready (the shipped hour is fine),
   press play and leave the station playing — app on screen or
   back-minimized, per the 9.1.1 back ruling, but do not stop it.
4. Watch the face's work line during the hour and **write down any
   production note word for word**. The notes name their stage:
   "could not read the rundown" / "every writing lane failed" /
   "the Producer inspection could not be run" / "the voices could not
   render" / "a block failed its render review — the desks are
   rewriting it" / "could not finish this hour's block".
5. At the next hour's turn, note whether a phone-made block starts,
   or the host bridge starts ("not ready yet — the host fills in").

**After the turn (reading only):**
6. Re-open the store. Read `rendered-chunks/` and `produced-chunks.txt`
   again.

**What each outcome proves:**
- A new hour folder in `rendered-chunks/` containing `block.txt`, and
  the hour appended in `produced-chunks.txt` → production **completed**;
  if its block still did not start at the turn, the defect is in the
  player's turn hand-over, and this audit's classification must be
  revised.
- An hour folder with WAVs but **no** `block.txt` → production died at
  render or render review (the last stages).
- **No** new hour folder at all → production died before render: brief,
  Scout, Writer, or inspection — and the work-line note from step 4
  says which.
- A "desks are rewriting it" note followed by no folder → the
  write/inspect/render loop burned its 3 attempts and gave up, exactly
  the one-shot failure mode in §2.1.
- No note, no folder, bridge at the turn → production failed silently
  from the listener's seat (e.g. the worker died on an uncaught path
  `drain()` swallows as `ok = false`); the store evidence still
  separates "before render" from "at render".

## 7 · Bottom line

The trigger Ben ruled is the trigger the code has: play-start requests
the next hour's production, one chunk ahead, never more
(`BlockPlayer.startStation`, `Production.request`). Production did not
start *delivering* on the phone because initiation is one-shot and the
chain behind it is a sequence of hard external dependencies that had
never run on a phone before — a single failure anywhere in it ends the
hour's production with no retry, and the only retry points are the
request points themselves. The smallest demonstrated defect is the
**missing retry**: the 20-second readiness poll that already runs
during every bridge never re-issues the production request it is
polling for. Which stage actually failed on 2026-12-23 is UNCHECKED;
the phone test in §6 is the instrument that names it. No correction is
proposed here — per the agreed scope, Ben decides what gets built,
after this audit.
