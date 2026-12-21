# SYNC FM 6.16.0 · FILL THE CHUNK — BUILD REPORT

Built 2026-12-21 by the builder, on Remmy's dispatch.
Authority: Ben's ruling of 2026-12-21 in his own words
— "the program should be doing is filling up a block
not just one story and one Reddit thing and one news
story it needs to fill up enough to fill up that
chunk" — tapped as "fill every slot to its minutes,"
papered in SYNC-FM-6.16-FILL-THE-CHUNK-SCOPE-2026-12-21.md
(shelved at aaf58526), and tapped again: "Build 6.16 —
fill the chunk, exactly as papered." The paper governs;
its governing sentence: **a slot is done when its
minutes are full, not when its first item lands.**

Base: the 6.15.2 tree copied whole to syncfm-6160. The
6152 tree was never edited.

## What was built, per paper item

1. **The fill loop (NEWS and STORY).**
   ProgrammeSchedule gains the span arithmetic:
   `spanMinutes` (a slot's minute to the next slot's,
   the last slot's to 60), `targetWords` (the span at
   the schedule's own WORDS_PER_MINUTE, 140, for NEWS
   and STORY only), and `chunkMinutes` (the spans
   summed). `produceSlot` computes the target and
   carries it into the two speech producers.
   `produceNewsSlot` — plain and bulletin paths alike —
   and `produceStorySlot` now loop on one question,
   `fillWantsMore(targetWords, words, made, count)`:
   under a target, another segment while the words
   standing are short of it; the segment's words are
   counted as produced (`wordCount`, the plain
   whitespace count) and accumulate. Same producers,
   same word bands, same piles (the one gather / the
   mirror's shelves), same told-marking at acceptance
   (markTold / markPost stand inside the loops, per
   segment as it lands). The schedule's counts stop
   being the limit for a slot carrying a target; the
   last segment overshoots whole — nothing is trimmed.
   A bulletin slot fills as successive two-story
   bulletin segments drawn from the one pile (the
   pile's tail may leave a lone story, written as one,
   as the standing code already shaped it).
2. **A dry pile stands short.** The loops meet the
   pile as their other bound: the news walk ends with
   the pile, the story walk breaks on no pick, the
   bulletin walk breaks on an empty gathering — and a
   slot that made anything returns true, one that made
   nothing returns false and takes the standing retry
   sweep, exactly as before. No invention, no
   borrowing across slots.
3. **PRESENTER, MUSIC, VIDEO are not filled** — and
   are proven untouched: FillBench §5 extracts
   producePresenterSlot, produceVideoSlot,
   produceBumper, and produceSlot's MUSIC branch from
   both trees and compares them whole — byte for
   byte identical. produceChunk itself (both passes,
   the retry sweep, the order) is likewise identical
   (FillBench §4): no presenter-link change, no
   retry-order change, by construction.
4. **The indicator counts minutes.** ProgChunk keeps
   a minutes account, noted as each item lands in
   `add()`: a speech item (a presenter link among
   them) counts its words at the pace; a music or
   video item counts its seconds; a bumper counts
   nothing — a join, not content, as the slot count
   held before it. `readyMinutes()` reads whole
   minutes standing (a part-minute never rounds up);
   `neededMinutes()` is the chunk's spans summed off
   the schedule. The front wait's reading
   (frontWaitSatisfied) and the director's note
   (noteChunkProgress) publish minutes ready of
   minutes needed, and workWords' programme wording
   reads "— N of M minutes ready…". The free stream's
   count ("stories ready") is untouched, as is every
   other stage word.
5. **The front wait stands.** The gate is unchanged —
   the speaker's door opens on the current hour's
   chunk complete — now a full chunk. Scout's
   one-chunk-ahead lead is untouched.

**The degenerate case**, per the brief's guard: a
speech slot whose span computes to nothing carries
no target and is produced by its count, exactly as
today. The standing rundown has a real one — the
Midday Exchange's news at 45, its music slot beside
it at the same minute (span 0) — pinned in FillBench
§1.

## Identity

Package ca.mrnight.syncfm57, versionCode 50,
versionName 6.16.0, launcher label "sync fm 6.16.0",
drawer label "SF 6.16.0 · FILL THE CHUNK · BUILD
6.16.0 · VERSION 6.16.0", VideoLayer.ORIGIN
https://ca.mrnight.syncfm57/, hold-music cache
airport_lounge_57.mp3. Badging read back from the
built APK: package, versions, and label as above.
Signer SHA-256 497a1704…7dd (the standing keystore).
Ben's keys ride inside as assets/embedded-keys.txt
(142 bytes — presence and size only; never opened,
copied, or printed).

## Benches

Suite bench-6.16.0-2026-12-21 (the run log stands
inside it): **1227 PASS, 0 FAIL** — the 6.15.2
suite's 1,183 carried, plus FillBench's 44. Deltas,
each named in the suite headers:

- FaceliftBench §6 (REWORKED): the 6.16.0 identity
  and the 57 cache name.
- VideoLayerBench §2 (REWORKED): the syncfm57
  origin.
- PlayRoadBench §3, §9 (REWORKED): §3's count pin
  reads the gate's minutes account
  (readyMinutes/neededMinutes) where it read the
  filled slots; §9's two programme wordings read
  "minutes ready" where they read "slots ready."
- FillBench (NEW, 44 pins): §1 spans and targets
  driven on the shipped schedule (incl. the
  same-minute degenerate and every chunk's spans
  partitioning its hour); §2 the fill's question
  driven whole — a deep pile fills to the target,
  the last segment overshoots whole, the count is
  silent under a target and rules where none
  stands; §3 the producers' wiring; §4 the dry
  pile standing short; §5 the unfilled kinds byte
  for byte; §6 the indicator's minutes driven on
  the chunk's own account, and the face's words in
  both modes.

One run of the suite was interrupted mid-flight by
a service restart and re-run whole from the top;
the standing log is the complete re-run's.

## Changed files (6152 → 6160, the whole list)

- `PlaybackService.java` — the fill: produceSlot's
  target plumbing; produceNewsSlot and
  produceStorySlot reworked (fill loops, word
  accumulation); wordCount and fillWantsMore added;
  ProgChunk's minutes account (add/readyMinutes/
  neededMinutes); the indicator's two readings and
  workCounted's programme wording; the cache name.
- `ProgrammeSchedule.java` — the span helpers only
  (spanMinutes ×2, targetWords, chunkMinutes),
  appended at the clock section. The rundown's data
  is untouched.
- `SetupDrawer.java` — one line: the build label.
- `VideoLayer.java` — one line: the ORIGIN.

Everything else in the tree — the face asset
included — is byte-for-byte the 6.15.2 tree's.
`filledSlots` and its two bumps in produceChunk
stand as they were: the slot account remains true;
the wait's published count is the minutes account
now.

## Gaps between the paper and the shipped build

None known. Two readings of the paper, made plain:

- A bulletin slot fills by repeating its segment
  shape (successive two-story bulletins from the
  one pile) — the paper names bulletin slots speech
  slots like any other, and the fill loop is uniform;
  the alternative (a bulletin standing at one segment
  while its neighbours fill) would leave the
  bulletin's span to the bed, against the governing
  sentence.
- The indicator's "minutes needed" is the chunk's
  spans summed — on the standing rundown, the hour
  itself (60) for every chunk, since every chunk's
  first slot stands at minute 0 and the spans
  partition the hour. It is computed from the
  schedule, not hardcoded; a future rundown whose
  chunks start later would read its own sum.

Phone acceptance is Ben's, as always: a speech-heavy
hour airing back-to-back for its full span, the
indicator's minutes filling, a dry slot standing
visibly short.

## Deliverable

- APK: apk/builds/sync-fm-6.16.0.apk —
  71,311,281 bytes, md5 ac08ac750e66cd8cdb05dd7209531902.
- Build script: apk/manual/build_syncfm6160.py.
- Bench suite: bench-6.16.0-2026-12-21/ (run log
  inside).
