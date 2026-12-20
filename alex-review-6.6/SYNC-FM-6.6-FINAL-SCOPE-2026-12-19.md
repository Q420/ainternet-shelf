# sync fm 6.6 — Final Scope

**Authority:** Ben's statement, 2026-12-19 20:05 MST, and his go in the same breath ("Go"). This paper supersedes both earlier 6.6 drafts of this evening. It is written from Ben's sentences and nothing else.
**Stakes, in Ben's words:** this is "our last build before we rebuild the whole entire app."

## 1 · Ben's scope, verbatim

> "In our current scope 10 stories per block as I already stated several hundreds of times it feels like. Sync goes and picks a story from each topic. Then a new topic is written for that so there's always something in the fucking block. It's so easy there's anything beyond that is just extra fucking moving parts. It doesn't need to be there doesn't need to exist. Stories. Tell the stories. Put a new story in."

## 2 · What that means, with nothing added

1. **A block holds 10 stories.** One block per topic.
2. **The speaker picks a story from each topic, in turn.**
3. **When a story leaves a block, a new story is written into that block** — so there is always something in the block.
4. **Anything beyond this is removed.** If a piece of machinery is not one of these three things, and it can stand between a block and its replacement story, it does not need to exist. The builder removes it and lists every removal in the build report.

Everything Ben has already settled and this statement does not mention stands as shipped in 6.5: the book and its proof-only check, told marked at write time, the Writer lanes and their order, the buffer the speaker draws from, the topics and their seed, Phonon and the voices, the face and the drawer, the self-contained payload with his keys aboard.

## 3 · Acceptance

- **Benches** prove §2's sentences on the finished tree: a block returns to ten after a story is taken from it; the speaker's turn runs topic by topic; and a negative-space audit names what was removed under §2.4.
- **Pre-ship validation:** keys aboard (presence/size only), payload integrity against 6.5's.
- **The room test, before the APK is offered to Ben's phone** — his standing rule, protocol as scoped earlier today: one guest, one install, one continuous session; press play once, she writes; then stop → start cycles in the same session, a fresh write after each start, at least 60 seconds between a start and the next stop, a per-cycle record. If she never writes on the first start, that is the answer — report and stop. A forced fresh session or reinstall means NOT RUN.
- **Identity:** package `ca.mrnight.syncfm39`, versionCode 32, versionName 6.6.0, drawer tag "SF 6.6 · LIVE SYNTHESIS", APK `sync-fm-6.6.apk`, built from the 6.5 tree into `apk/syncfm-66`.

---

*End of paper. The governing text is §1. Anything in this build that cannot be traced to §1 or to a settled ruling Ben already made does not belong in it.*
