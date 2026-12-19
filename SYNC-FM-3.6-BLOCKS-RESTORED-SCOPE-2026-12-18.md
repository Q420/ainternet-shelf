# sync fm 3.6 — Blocks restored on the 3.5 base, production skips a stuck topic (2026-12-18)

Authority: Ben's tap, 2026-12-18 17:15 MST — "Build it — blocks on 3.5, production skips a stuck topic." Governing texts, read whole before building: the Topic Plan (`SYNC-FM-TOPIC-PLAN-2026-12-18.md`, §4 is the block law), the Topic Identity Plan (`SYNC-FM-TOPIC-IDENTITY-PLAN-2026-12-18.md`, the registry law that 3.5 carries), and Alex's revised ruling of 2026-12-18 17:11 MST, made after inspecting the shipped 3.4 and 3.5 source first-hand. Trade flag: this build displaces nothing else in flight; the programme sitting, the ranging-Scout sitting, and the catalogue-pool expansion (Ben, 2026-12-18 16:49 — "We need a bigger search pool") stay parked as their own scopes.

## 1 · The base

The build starts from the **3.5 tree** (`apk/syncfm-35/`) — the working line, registry identity and all. Block feeding is restored onto that base. Nothing of 3.4 returns except its block machinery (§3), and that machinery is re-pointed at 3.5's registry: there is no second species of topic anywhere in this build.

## 2 · Build identity

**sync fm 3.6** — package `ca.mrnight.syncfm24`, versionCode 17, versionName 3.6.0, corner tag SF 3.6, hold-music cache `airport_lounge_36.mp3`. A full fresh app, as always; 3.5's number is not reused and 3.4's stays with the set-aside build.

## 3 · What changes

1. **Block feeding, per the Topic Plan §4, whole.** Blocks of ten stories, one topic at a time; the stack of ten is one topic's block. Production stays one block ahead; a block never plays unfilled. When a block finishes, the stream switches to the next topic's full block and the finished topic re-enters filling — no gaps. At home, blocks rotate across the rotation; under a lean, the leaned topic's blocks repeat, refilling each time. A lean tap retargets production at once: the speaking story finishes, then the leaned topic's block plays, gathered first if not yet full. If a topic's block is not yet full when its turn comes, the rotation takes the next full block; the filling topic rejoins when its ten are ready. Bulletins stand as §4 states them: every third produced segment, two stories, guest voice; a bulletin is a way stories leave the block, not a separate supply.
2. **The block machine rides the registry.** Block membership is the 3.5 strand registry in braid order (built-ins in their order, then user topics in file order; toggles as 3.5 keys them). The 3.4 tree's `Blocks.java` is the starting point for the machinery — offer / promote / take and the production trigger — adapted to take its membership and its gather from the registry path (the one `gatherFeeds`, the in-gather filter, the standing pile rules), never from 3.4's separate custom-topic paths, which stay deleted.
3. **THE CORRECTION (Alex's finding, from the 3.4 code).** 3.4's `productionTarget()` returned the first topic whose block was not full and kept returning it until it reached ten — head-of-line blocking: one topic that cannot fill its block monopolises production and no other block ever fills, while playback's `promote()` already knew how to skip an unfilled block. In this build, production cooperates with the skip: **production target selection advances in rotation order after every production cycle — produced or fruitless — to the next topic whose block is not full.** A topic whose cycle came up dry does not hold the target; it is retried when the rotation comes back around, and rejoins promotion the moment its block stands full. No governor, no second production chain, no new scheduling layer: the existing one-story cycle and the gather → Producer → Writer sequence stand; only the target selection moves.
4. **Nothing else changes.** Producer, Writer, Kokoro, the Scout's registry / gather / filter, the drawer, the face, the lean-epoch law at the take-points, the power law — as 3.5 shipped them, byte-identical where this build does not touch them. PlaybackService changes only where block integration and the production cursor require it.

## 4 · Acceptance

Benches:
- The full 3.5 suite (334) passes; any bench whose count changes is named in the build report with its reason.
- 3.4's BlockBench (21) carried and adapted to the registry base.
- NEW — production progression (Alex's test, as fixtures): a topic that cannot fill ten beside one that can — production gives the second topic its turns, its block reaches ten and promotes, while the first is still short; the first topic rejoins and promotes when its supply arrives. A fruitless cycle on topic A is followed by a cycle aimed at topic B, never a second consecutive aim at A while B waits unfilled.
- Lean fixtures: the leaned topic's blocks repeat; a dry leaned topic keeps gathering with no substitution of other topics' stories (identity holds under a lean).
- Search construction stays at 0 references in sources and dex.

Phone proofs (Ben's ear is the verdict):
- At home, hear ten on one topic, then the turn to the next — no gathering gap at the switch.
- Lean into a topic and hear its blocks repeat past ten.
- Add a topic by name and hear it enter the home rotation.
- Named honestly in advance: "music" under a lean still lives on the catalogue's thin supply (33 feeds, 9 of them general). This build fixes feeding, not supply; if music gathers, the pool scope is the named next step, not a defect of this build.

## Standing beside this build

- The three-stories stop (2026-12-18 13:47) remains an open, undiagnosed case; this build neither claims nor excludes it.
- The catalogue-pool expansion (a bigger search pool, Ben 2026-12-18 16:49) is a separate scope — data, surveyed and verified feed by feed — and proceeds independently of this build.
- The programme sitting and the ranging-Scout sitting stay parked.
