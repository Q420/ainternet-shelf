# sync fm 5.0 — buffer-first feeding: scope (2026-12-19)

Scoped in discussion with Ben, 2026-12-19 06:00–06:06 MST, out of his test of the 4.0 closure (ten added topics, restart, seven minutes of gathering with the register at 158) and his restatement of the governing law — the fix's point was that production is **always filling the buffer** (his rulings of 2026-12-17: gather starts at story start, no dead air, the second a story leaves the buffer a new gather starts). Base: the shipped 4.0 tree (`apk/syncfm-40/`). Nothing builds until Ben taps this scope.

## 1 · The feeding mechanism (Ben's scope, in his words where he gave them)

- **"Three stories per topic unless unavailable."** The block of ten stands per topic — a reservoir of written stories. **The block feeds the buffer three stories** at a time, from the top; the buffer plays its three, then the next topic's block feeds three.
- **"Then new ones are written to the bottom of that block."** As the top drains, production writes replacements to the bottom, keeping the block full at ten — production's standing job, working behind the speaker at the speed the top empties, under the standing law: a story leaving for the speaker starts the next gather.
- **"There is always a story on standby in the buffer."** The guarantee the whole shape serves: playback never waits while a story exists anywhere the station may draw on.
- **The short-block rule (Ben, 06:06):** "If it has one or two left, it can push a story from 50 stories ago." A block running short completes its three with a story drawn from the register at least fifty stories back, and that story is marked told again as it airs (a fresh register entry — it leaves the fifty-back zone by being told). If the register holds fewer than fifty stories, the valve is not available. This settles the question left open on 2026-12-17 — when everything on offer is told, the station reaches for the least-stale ground rather than gathering in silence.
- **Unavailable** means a topic whose sweep finds no untold story. Its block drains; production marks it and moves on **within the same filling effort** — a dry topic never holds the buffer hostage (Ben's one-stream ruling, 2026-12-18). Dry topics are retried on later passes under the standing dry-mark machinery.

## 2 · General news, and the end of hard-coded topics

- **"We will add a general news option, which will fill in the gaps."** General news is a built-in topic: its feed table is the catalogue's general/world section, no name filter. It holds a block of ten and feeds three like any topic, and it is the gap-filler of first resort — when the in-turn block cannot feed, the buffer completes from general's block before reaching for the fifty-back valve. The gap order is: the in-turn block → general news → a story from fifty back.
- **"Remove hard coded topics except for general news, it's togglable."** The built-in AI news, science and space strands are deleted from the registry seed — their diets as strand definitions go with them. The topic row becomes: **general news + Ben's own topics** from `topics.txt` on the shelf, which this build does not touch (his current ten carry over as they stand). General news is togglable (its box) and steerable (its button) like any topic, but it is not removable.
- The catalogue (82 feeds, SCOUT-SOURCES §§1–10) stays as the sweep table for user topics and the source of general's table.

## 3 · What does not change

The book and its doorway (exact title / exact link; the 4.0 told-check-before-cap order stands), the register and its format, steering (button steers after the current story; rotation resumes from the directed block), the Writer cascade, Kokoro, the face and the drawer, and the power law. Blocks remain capped at ten writes; the change is what a block *does* — it feeds three at a time and is refilled at the bottom — not its size.

## 4 · Acceptance

- **Benches:** the 4.0 suite (438) carries; new fixtures for the feed-three-and-refill cycle (a block's top three leave, three replacements land at the bottom, the block stands at ten), the short-block valve (one story standing, the three completed by a story from fifty back, re-registered on airing), and the registry without built-ins (general + shelf topics only). Any carried bench pinning the old whole-block promotion is updated and named.
- **Phone (Ben's ear, the real test):** with his ten topics in place, restart, press play — she speaks promptly; topics play three at a time in turn; a drained topic never leaves the station gathering while general or the register's deep end holds a story; HISTORY climbs, and a re-told story appears in it as a fresh entry.

## 5 · Build identity

Fresh package, per the standing delivery rules: **sync fm 5.0**, package `ca.mrnight.syncfm29`, versionCode 22, versionName 5.0.0, drawer label "sync fm 5.0", corner tag SF 5.0, hold-music cache `airport_lounge_50.mp3`. Delivered as one APK labelled exactly `sync-fm-5.0.apk`.

## The trade

This scope answers the dry-state design question left open by the stall case (general news + the fifty-back valve are the station's behaviour at the bottom of the well), so that sitting is no longer owed. The three-stories stop (2026-12-18 13:47) remains open and undiagnosed behind this build; the programme and ranging-Scout sittings stay parked.
