# sync fm 6.19.0 — THE QUEUE KEEPS — build report

Built 2026-12-21, on Ben's approval the same day: "Build it — queue
retention + mouth-sync, one build, as papered." The build carries two
scope papers whole:

- `SYNC-FM-QUEUE-RETENTION-SCOPE-2026-12-21.md` — governing sentence:
  "Nothing the station has written is ever thrown away by a stop.
  Written work leaves the queue by being told, or by Ben's own hand —
  never by the off switch."
- `SYNC-FM-MOUTH-SYNC-SCOPE-2026-12-21.md` (as amended; the fold into
  this build is its queue section) — governing sentence: "The mouth
  moves when the voice sounds, by as much as the voice sounds — and
  at no other time, for no other sound."

Tree: `apk/syncfm-6180` copied whole to `apk/syncfm-6190`; the 6180
tree was never edited. Build script: `apk/manual/build_syncfm6190.py`,
on the proven hand pipeline of `build_syncfm6180.py`.

**Deliverable:** `apk/builds/sync-fm-6.19.0.apk` — 71,327,665 bytes,
md5 `9c575fc34d1b9045021b4e0c45ee12d5`. Badging verified by aapt2:
package `ca.mrnight.syncfm61`, versionCode 54, versionName 6.19.0,
launcher label "sync fm 6.19.0". Signature verified (apksigner). The
lane keys ride inside as `assets/embedded-keys.txt` (142 bytes —
presence and size only; never opened, copied, printed, or quoted).
A FOR-BEN-ONLY build, as every build on this line.

**Benches: 1408 PASS / 0 FAIL** — the full 6.18.0 suite (1,353)
carried into `bench-6.19.0-2026-12-21/` plus QueueBench's 55 new
pins. Amendments, each named with its reason in the suite headers:
FaceliftBench §6 (the 6.19.0 identity; `airport_lounge_61`),
VideoLayerBench §2 (the syncfm61 ORIGIN), BridgeBench §§3–4 (the
speaking push retired, the voice-level push in its place — the
mouth-sync paper), FillBench §4/§5 (the chunk-pass pin re-pinned to
the pass's shape and the music pin to its act — the retention paper
amends produceChunk and re-frames produceSlot; the fill's substance
stands pinned as it was). Nothing else in the suite moved.

---

## Part 1 — Queue retention

**The custody (new `QueueStore.java`).** The standing queue's store,
built on ProgrammeRegister's home discipline exactly: the file
`programme-queue.txt` lives in the shared shelf folder
(`syncfm-shelf`) when the all-files grant stands, in the app's
private files otherwise; a private copy is adopted to the shelf
exactly once, when the grant stands and no shelf copy exists; saves
go through a temp file and a rename, so a death mid-save leaves the
last whole queue standing. The frame is length-prefixed UTF-8
(magic, version, then every field of every item) — not `writeUTF`,
whose 64 KB ceiling a chunk of written stories would break. It
carries: each standing chunk (hour stamp, schedule index, complete,
the director's consumption point, the produced-slots record, and its
items from the consumption point onward), the speech segments
standing in the voice queue, and the fold pool.

**What stands in an item.** Everything the item is: kind, its speech
segment whole (text, title, source ids, sid override, steer stamp),
a video's id/title/seconds and its full light and dark forms, a
music item's seconds and brief — and, new in this build, the item's
**fold identity** (`slotType`, `strand`), stamped by the chunk at
the moment production lands it, from the slot produceSlot was
filling. Bumpers, produced outside any slot, carry no identity and
never fold.

**The persist.** `persistQueue()` writes the standing queue out at
the stop — inside `shutdownEngine`, before the slate clears, so
every road to the shutdown (the face's stop, the service's destroy)
carries it — and at the run's standing points: a chunk's production
completing (the produce loop's `finally`), a fold take, each
director handover, each successful voice take. The stop's conduct
is otherwise unchanged: silence, everything halted, the epoch
advanced first as it always was. A free-stream run never writes the
file (`persistQueue` stands down unless the programme stands), so
the free stream cannot clobber the programme's queue. Snapshots
harvest as they go: a chunk whose hour has passed contributes its
unaired foldable items to the fold pool and leaves the slate — the
produce loop's prune now harvests the same way instead of dropping.

**The read-back.** At a programme start, and at the to-programme
mode landing (the builder's reading, named below), the slate starts
empty as it always did, and into the empty slate `restoreQueue()`
reads the standing queue back **before any new production is
commissioned** — QueueBench §7 pins the read-back ahead of the
production threads in `startEngine`'s own text. Then:

- A retained chunk whose hour is **current** resumes standing: its
  unaired items in their order, its produced-slots record restored
  (production skips those slots — the Writer is never called for
  work that already stands), its completeness as it stood, and the
  front wait's minutes account opening at the retained ready count
  — the account is the chunk's own arithmetic, so a chunk retained
  at 20 of 60 opens at 20. Production continues filling behind the
  speaker exactly as it always did. A resumed chunk whose items
  stand does not re-produce its boundary bumper — it stands among
  the retained items; the hour is not opened twice.
- A retained chunk whose hour has **passed** folds: its unaired
  items stand in the fold pool, and `produceSlot` offers them —
  by kind and strand, the strand read as "general" on both sides
  when unset — **before** any new writing is commissioned for a
  matching slot. A take removes the item; nothing folds twice.
  Speech slots draw the pool against the slot's own bound (its fill
  target, or its standing count where no target stands); a slot the
  pool fills, wholly or in part, stands filled by it, as a slot
  stands on a dry pile. Video and music slots take their one item.
- Speech segments standing in the voice queue at the stop are
  retained with the queue and stand first in the resumed run's
  voice queue, airing ahead of the resumed chunk once the
  front-wait gate opens, as they would have in the run that wrote
  them.

**The register is untouched.** No un-marking, no re-marking, no
second marking path: QueueBench §6 drives a save/load cycle against
a live book and pins the marks, the count, and the book's very
bytes unchanged — and pins that the custody's own code
(persist/snapshot/restore) carries no marking call. Raw piles are
not retained. Pause is unchanged. The free stream is untouched.

**The produce loop's one new door.** A resumed, still-incomplete
chunk is re-entered by production so its unproduced slots fill
behind the speaker. Fresh-born incomplete instances are never
re-entered — the standing poisoned-chunk law is exactly as it was,
and the produceChunk catch stands outside this build, as papered.

## Part 2 — Mouth-sync

**The host.** `MainActivity`'s standing ticker push gains the voice
level: while the station runs, every `pushState` pass pushes
`SyncFmNative.voiceLevel(StationState.voiceLevel)` — the level the
service already publishes (the playback head's RMS, the voice only,
0 in silence, in pause, and under the hold music; that machinery is
untouched). While the station stands off, nothing is pushed. The
push is not change-gated: the level is a stream, and the face's own
lerp walks between readings.

**The face.** In `assets/face.html`, inside the dude's animator
only: the `speaking` flag, its `tickCount`, and the whole
`Math.random` syllabic block are **removed** — not disabled, not a
fallback. The mouth's target is now the pushed level, set through
`dude.setLevel` (clamped to [0, 1]) by the new `voiceLevel` bridge
handler, chased by the standing 0.45 lerp, and opened by the one
named constant `MOUTH_GAIN = 3.2` — the drawing's standing gain,
kept and named. The `speakingState` push and the host's `lastSpeak`
field are retired whole: the flag was verified to have no other
consumer on the face (its only reader was the mouth block; the
face's own `nowSpeaking` headline is a separate, untouched thing).
The drawing is otherwise byte-for-byte untouched — the blink and
the glance keep their `Math.random`, pinned in QueueBench §8 so the
removal is proven to be the mouth's, not the face's life.

**The pins (QueueBench §8).** No `Math.random` stands in the
mouth's span of the shipped asset; the fake's target text
(`0.06 + Math.random()`) is gone from the asset; the host's push
carries `StationState.voiceLevel`; the playing flag no longer
reaches the face (`speakingState` absent from both host and asset).
The standing MouthSyncBench (the service's level machinery) passes
unchanged.

## Changed files

- `java/ca/mrnight/syncfm/PlaybackService.java` — the custody
  (persist/snapshot/restore, the fold pool and its rule, the harvest,
  the produce-loop resume door, the slot record in produceChunk,
  the production stamp and fold offer in produceSlot, the director's
  consumption record), the read-back at both programme doors, the
  persist inside the shutdown, the hold-music cache name
  (`airport_lounge_61.mp3`).
- `java/ca/mrnight/syncfm/QueueStore.java` — **new**: the queue's
  store (frame, conversions, home discipline).
- `java/ca/mrnight/syncfm/MainActivity.java` — the voice-level push;
  the speaking push and its field retired.
- `assets/face.html` — the mouth takes the level; the fake removed
  whole.
- `java/ca/mrnight/syncfm/SetupDrawer.java` — the build line:
  "SF 6.19.0 · THE QUEUE KEEPS · BUILD 6.19.0 · VERSION 6.19.0".
- `java/ca/mrnight/syncfm/VideoLayer.java` — ORIGIN
  `https://ca.mrnight.syncfm61/`.

A tree diff against 6180 shows exactly these six and nothing else.

## The builder's readings, named

Where the papers left a joint to settle, the build settled it thus;
each is flagged for Remmy's verification:

1. **Presenter links and bumpers never fold.** The paper offers
   items "by kind and strand" for "a matching slot." A presenter
   link is written against its own hour's contents — folded into a
   later hour it would introduce writing that no longer stands
   behind it — and a bumper is a join, not content. Both kinds are
   excluded from the fold (their slot types never match), and
   QueueBench §5 pins it. Their unaired items still leave the queue
   at the hour's turn; they are not retained past it.
2. **The read-back stands at both doors that commission
   production** — engine start and the to-programme landing. The
   paper names play; the landing commissions production identically
   (6.15.1's road), so the queue is read back there too, and the
   landing's "never resumed" comment is amended to say so. The
   free-stream landing never reads or writes the file.
3. **Persist points beyond the stop.** The paper names the stop;
   the build also persists as the run stands (chunk completed, fold
   taken, handover, voice take), because the paper's own bench —
   process-death read-back — is only true if the file is current
   when death comes unannounced. The stop's persist is the last of
   them, not the only one.
4. **The custody boundary at the stop instant.** Work standing in
   the queue — chunk items, voice-queue segments — is retained.
   An item still in the Writer's hands at that instant never stood
   in the queue and belongs to the ending run; the paper's sentence
   governs what the station *has written*, and a half-written item
   has not been written.
5. **The mouth's gain.** `MOUTH_GAIN` keeps the drawing's standing
   3.2, now named and applied to the real level. The fake's targets
   were tuned under the same constant, so the mouth's *size* of
   opening stands as drawn; whether 3.2 is the right gain against
   the real RMS is Ben's ear's call at acceptance, and the constant
   is one named line to move.
6. **The push cadence.** The level rides the host's standing
   ~200 ms ticker rather than a new 90 ms timer — no new machinery;
   the face's own 90 ms lerp interpolates between readings, which
   is what the lerp is for. The paper asks a cadence "comparable
   to" the face's tick; this reading holds that it is.

No paper-vs-code disagreement was found: where the code's standing
comments told the old law (the 6.5 cold start, the 6.13/6.15.1
"never resumed"), the comments are amended in place to name this
build's amendment, and the code follows the papers.

## Phone acceptance still owed (the VM cannot prove these)

- Ben's case on the phone: stop mid-chunk (the 20-of-60 shape),
  press play — the same items air in order, the indicator's account
  opens at the retained count, and no story is re-written (the
  register already holds its mark; a re-write would show as a
  second telling of nothing — watch for gaps the fill cannot
  explain).
- The hour-turned fold: stop, let the hour pass, play — the past
  hour's unaired items air inside the current hour's matching
  slots, once each.
- The mouth at the eye: it moves with the voice, rests under the
  hold music and in pauses, and the gain (reading 5) reads right.

Nothing in this build is left incomplete. The Daylight Hours
encoding, Builds B/C, Scout-as-judge, theme strictness, the
presenter-link fix, the lane cap, and the produceChunk catch stand
outside, as papered, untouched.
