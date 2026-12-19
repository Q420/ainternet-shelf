# sync fm 3.9 — Cycle Trace Diagnostic: scope (2026-12-18)

Written at Ben's tap ("Scope the diagnostic with pre-cap counts", 2026-12-18 19:56 MST). Base: the shipped 3.8 tree (`apk/syncfm-38/`). This is a diagnostic build in the 2.8 precedent: a temporary instrumented station whose one job is to make the production cycle say where it stops, on Ben's phone, in shape and counts only. Nothing builds until Ben taps this scope.

## 1 · The case it answers

On 2026-12-18, 3.8 ran on Ben's phone from ~19:38: GATHERING across two frames five minutes apart, NOW SPEAKING empty. The drawer's HISTORY stood at **123 stories, the last told 18:34** — every post-3.5 entry written under 3.6; 3.7 wrote nothing; 3.8 wrote nothing. The drawer's NVIDIA lane test inside 3.8 came back clean (keys present, HTTP 200, first line 1541 ms, COMPLETED) — **the lane is innocent**. Production initiates writes on Groq, not on the tested lane, but the cascade in the shipped Writer falls through cleanly on any lane failure, read whole. The frozen register proves cycles die before stories are marked told. Three live suspects stand:

- **The loop never cycles** (launch/thread) — no cycle ever runs.
- **The gather comes back empty** (feeds/network) — cycles run, nothing arrives.
- **The told window** — the shipped gather caps the pile (twelve, freshest-first, at most four per source) *before* the book is consulted, so a topic whose freshest twelve are all told shows zero validated forever, however much untold material sits below the window. After the heaviest testing day in the station's history (123 told), this fits the 18:34 stop at least as well as a broken loop.

Code reading alone has read every one of these paths clean. The 2.8 precedent governs: stop reading, make the machine say it.

## 2 · The instrument

A **CYCLE TRACE** readout in the drawer, in the lane test's house style: shape and counts only — no story text, no key material, no prompt or answer text, ever. For each production cycle since play was pressed, the trace records one line of counts, and the drawer shows the most recent cycles:

- cycle number and time;
- the target topic's key;
- **pre-cap count** — how many stories the feeds held for that gather before the pile cap;
- **post-cap count** — the pile the cap left (never above twelve);
- **validated count** — how many of the pile the book allowed;
- the write's outcome: not reached / written (with the lane that wrote it, from the Writer's own last-lane record) / all lanes failed;
- the offer's outcome: offered / refused / not reached;
- any exception that ended the cycle, by class name only;
- and a standing header: cycles since play, the register's told count, and the topics currently dry-marked.

The pre-cap count is captured inside the gather, before the cap is applied — a read-only count, taken where the feeds' items are merged. The trace observes the cycle; it does not steer it.

## 3 · What the readout settles

- Cycles = 0 → the writer loop never runs; the fault is in the launch.
- Pre-cap = 0 → the gather itself is empty; feeds or network.
- Pre-cap large, post-cap twelve, validated = 0, cycle after cycle → **the told window**: the diets hold untold stories the cap never lets the book see. The fix that follows is an ordering fix (cap after the told check), scoped separately from the finding.
- Validated > 0, write = all lanes failed → the lanes in the production context, whatever the drawer test says.
- Validated > 0, written, offer refused → the set-aside path.
- An exception name repeating → the stage it names.

## 4 · The discipline

- **No behaviour changes.** The diagnostic ships the 3.8 station with observation added and nothing else altered: same tree plus the trace seams, the drawer section, and the identity below. If the trace's seams cannot be added without touching behaviour, that part stops and is reported, not improvised.
- The 3.8 bench suite (420) carries unchanged; the machine benches must pass exactly as they did, because the machine is exactly as it was.
- The diagnostic is **not a release**: its instrumentation does not ship forward. The build that follows is scoped from the finding, on Ben's word.

## 5 · Build identity

Fresh package, per the standing delivery rules: **sync fm 3.9 · DIAGNOSTIC**, package `ca.mrnight.syncfm27`, versionCode 20, versionName 3.9.0, drawer label "sync fm 3.9 · diagnostic", corner tag SF 3.9, hold-music cache `airport_lounge_39.mp3`. Delivered as one APK labelled exactly `sync-fm-3.9.apk`.

## Standing beside this scope

The three-stories stop (2026-12-18 13:47) remains its own open case; this trace may or may not speak to it, and the scope does not claim it. The programme and ranging-Scout sittings stay parked.
