# sync fm 3.8 — Blocks Play Unfilled: amendment scope (2026-12-18)

Written at Ben's tap ("Scope the amendment build", 2026-12-18 18:46 MST). Base: the shipped 3.7 tree (`apk/syncfm-37/`). This scope amends one law of the block machine and nothing else. Nothing builds until Ben taps this scope.

## 1 · Governing rulings

Ben's words, 2026-12-18: "It's filling every block of ten before the speaker starts 😂 no wonder it's gathering so long." (18:43, the diagnosis — verified in the shipped 3.7 code: `Blocks.promote()` refuses anything under a full ten; no full block, no speech) · "A block can play unfilled because by the time the speaker is done, the next block will be complete. That rule was old machinery" (18:45) · "As long as it caps at ten writes per block" (18:45).

Carried in, as amended by §2 below: the One-Stream Outline (2026-12-18, as amended) and the Topic Plan §4 block law.

## 2 · The amendment

1. **The full-ten gate is removed.** A block is promoted to the speaker at whatever it holds — one story is enough. Only an **empty** block is passed over: there is nothing to play. Everywhere the machine asks "is it full?" before the speaker may have it — promotion, the take path, the steer path — it now asks "is it empty?"
2. **The ten-write cap stands as law.** Production never writes an eleventh story into any block, on any path — the ordinary fill and the interrupted-block refill alike. A block's shape is now: floor one to play, ceiling ten writes.
3. **Production rides behind the speaker.** While a block plays, production's work is completing the next block in the rotation — that is the ruling's own mechanism ("by the time the speaker is done, the next block will be complete"). Named reading, for Ben's correction: once a block is promoted, production does not write into it; its contents are what it held at promotion, and production works the rotation ahead of the speaker (rotation order and the dry mark unchanged).
4. **The interrupted block.** The refill behaviour stands — production tops the interrupted block toward ten while other blocks play — but the reach-ten gate falls with the rest: when its turn comes, it plays at whatever it holds. By construction it holds its leftovers, so it always has something to play.
5. **A steer to an empty block.** Production re-aims at the directed topic first; the playing block plays on; the directed block is promoted at the next story junction once it holds its first story. A steer to a block already holding stories behaves exactly as in 3.7.

## 3 · What this supersedes, named

- Topic Plan §4: "If a topic's block is not yet full when its turn comes, the rotation takes the next full block; the filling topic rejoins the order when its ten are ready" and the acceptance line "Skip-unfilled: an unfilled block is passed over and rejoins when full" — both superseded by §2.1/§2.4 of this scope (an amendment note is added to the plan paper itself).
- One-Stream Outline §3: "a block joins the rotation only when full; an unfinished block is passed over and rejoins when full" — superseded the same way (amendment note added to the outline).
- The Topic Plan's lean-era line about a leaned block being "gathered first if it is not yet full, the same as a cold start" was already dead with the lean; the cold start it imagined no longer exists under §2.1 — the first story speaks as soon as it is written.

## 4 · What does not change

The rotation order and the dry mark; the steer and the box controls; the refill behaviour; the registry and the 82-feed catalogue; the Producer, the Writer, Kokoro; the drawer; the face. The ten-write ceiling already present in the fill path is held by bench on every path, per §2.2.

## 5 · Acceptance (benches)

The 3.7 suite (415) carried; every change in count named with its reason. Fixtures asserting the old gate are reworked to the new law, not dropped:
- **Promotion at one:** a block holding a single story is promoted and the take returns it — the cold-start fixture: one story produced, the speaker has it.
- **Empty passes over:** a block holding nothing is skipped for the next non-empty block; no dry take while any block holds a story.
- **The cap:** production's eleventh write into a block is refused on the fill path and on the refill path.
- **The interrupted block, partial:** leftovers plus a partial refill play when the turn comes; the block never waits for ten.
- **Steer to empty:** production's aim moves to the directed topic; the playing block continues; the directed block promotes at the first story it holds.

## 6 · Phone proofs (Ben's ear)

- **Press play and she speaks on the first story.** This is the headline proof — the long gathering at start-up is gone.
- Block turns arrive without gathering waits.
- Steer to a topic she hasn't gathered yet: the current block plays on briefly, then the directed topic starts.

## 7 · Build identity

Fresh package, per the standing delivery rules: **sync fm 3.8**, package `ca.mrnight.syncfm26`, versionCode 19, versionName 3.8.0, drawer label "sync fm 3.8", corner tag SF 3.8, hold-music cache `airport_lounge_38.mp3`. Delivered as one APK labelled exactly `sync-fm-3.8.apk`.

## Standing beside this scope

The trade flag, unchanged: the programme sitting and the ranging-Scout sitting stay parked; the three-stories stop (2026-12-18 13:47) remains an open case this build neither claims nor excludes.
