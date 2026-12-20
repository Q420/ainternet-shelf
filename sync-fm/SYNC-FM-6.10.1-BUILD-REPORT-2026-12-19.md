# sync fm 6.10.1 — build report (2026-12-19)

Scope: SYNC-FM-6.10.1-SCOPE-2026-12-19.md (shelved
5562b651), Ben's words of 23:10 MST, approved by his
tap on the scope card at 23:14. Tree: syncfm-6101,
copied from syncfm-610 (the facelift as built). The
tree diff against syncfm-610 is exactly five files:
MainActivity.java, Topics.java, SetupDrawer.java,
PlaybackService.java, and the new HistoryWipe.java.
Everything else — the pipeline, the cascade, the
voices, the register's behaviour after the wipe —
is 6.10, byte for byte.

## The APK

- builds/sync-fm-6.10.1.apk — **70,938,483 bytes**,
  md5 **00f9dedab2d0e5aef458892792f6f79a**. (The
  byte total again equals the previous build's;
  the md5, package and version all differ.)
- Package `ca.mrnight.syncfm44`, versionCode 37,
  versionName 6.10.1 (aapt2 badging, verified).
- Signer SHA-256
  497a1704232fe11a85c0963a85bbb2082e806d6f83ec0aa0d26fd1bf10cf97dd
  — the standing Slice 0 key (apksigner verify).
- Ben's keys aboard as assets/embedded-keys.txt,
  142 bytes inside the finished APK (presence and
  size only; never opened, never printed).

## §1 · His topics back — the seed at app start

- Topics.DEFAULT_SEED (Topics.java:425) now carries
  fifteen names: his ten first, in his order, then
  the §2 additions (Topics.java:429). The seed's
  comment records the delegation.
- MainActivity.onCreate calls Topics.seedDefaults
  (MainActivity.java:154) immediately after
  super.onCreate and the wipe, ahead of the face's
  construction and well before the first buildStops
  call — so the stops include all fifteen at first
  open, with no grant and no engine start.
- The engine's own seed call stands untouched
  (PlaybackService.java:549); the seed is
  idempotent, so the second call is a no-op. The
  two-homes discipline is unchanged — no line of
  the load/store/merge machinery moved.

## §2 · The five additions

space, science, ufos, archaeology, paranormal —
appended to the seed through the same name-only
door, ordinary custom topics in topics.txt:
togglable, steerable, removable like his ten.

## §3 · The history deleted — once

- New class HistoryWipe (HistoryWipe.java:45);
  once() at :65. MainActivity calls it at the head
  of onCreate (MainActivity.java:153), before any
  Producer can be constructed — the only road to a
  Producer runs through the service, which starts
  on a tap.
- On the first start it deletes told-register.txt
  from both homes — Shelf.shelfDir() when that
  directory stands, and the private files dir —
  each deletion attempted inside its own guard, so
  a refusal can neither crash startup nor skip the
  other home; then it sets the one-time flag
  "history_wiped_6101" in the "station"
  SharedPreferences. The flag is set even when
  neither file exists. After the wipe the register
  accumulates exactly as designed; nothing about
  the Producer changed.

## Stated plainly — two things

1. **The wipe's shelf half may be refused on Ben's
   phone, by the same wall §1 names.** Grants are
   per-package: at 6.10.1's first start, syncfm44
   does not yet hold the all-files grant (Ben
   grants it from card 04, after onCreate has
   run), and Android refuses a direct-path delete
   in shared storage to an app without the grant —
   File.delete() simply returns false. The build
   behaves exactly as the scope and brief specify
   (attempt both homes, set the flag regardless),
   but the likely phone outcome is: the private
   copy dies, the flag sets, and the shelf copy —
   where the 245 live — survives, to be read again
   the first time the Producer loads with the grant
   standing. The bench cannot see this: its JVM
   deletes what it is pointed at, and FreshStart-
   Bench pins the mechanism as specified, not the
   phone's permission wall. Remedies, for Ben's
   word, not taken here: he deletes
   syncfm-shelf/told-register.txt by hand in his
   file manager (the steps already given him at
   23:05–23:07), or a later scope re-attempts the
   shelf deletion when the grant is first seen
   standing. Nothing in this build pretends the
   shelf wipe is proven on the phone.

2. **The wipe lives in its own class, not inside
   MainActivity.** The brief placed the flag code
   in onCreate; the call stands there
   (MainActivity.java:153), but the body sits in
   HistoryWipe because MainActivity cannot be
   loaded on the JVM bench — measured before the
   design was chosen: Class.forName throws
   ExceptionInInitializerError, caused by
   Color.rgb in its static initializers (the stub
   android.jar). The seam follows the house's own
   shape — Topics.applySeed behind seedDefaults,
   "the pure seam… the bench drives it directly" —
   and FreshStartBench drives once() for real and
   pins the call's place in onCreate from the
   face's source.

## Benches — 777 PASS / 0 FAIL

bench-6.10.1-2026-12-19 (output:
bench-output-6.10.1.txt). The 6.10 suite (760)
carried, plus FreshStartBench (17 new checks):
the seed's exact fifteen in order; the seed call
inside onCreate before the first buildStops call;
the engine's seed call standing; the wipe call
inside onCreate before any service start; the
wipe driven for real — both registers deleted on
a simulated first start, the flag standing, no
second firing, a register written after the wipe
surviving later starts in both homes, and the
flag set even with no history standing and no
shelf folder at all.

Named reworks in the carried suite, each marked
in its file's header, check counts unchanged —
the scoped changes move these pins, and the
suite's own discipline (the 6.4 reworks) is that a
moved pin is reworked and named, never silently
dropped:

- TopicsBackBench (15): the seed's counts, ten →
  fifteen; the standing-file fixture is built from
  DEFAULT_SEED and scales on its own.
- CustomTopicsBench (60): the seed-contents check
  names all fifteen; its counts move ten → fifteen.
- TopicsTwoHomesBench: section (a)'s counts —
  fifteen standing, sixteen and back on the
  add/remove round trip.
- FaceliftBench (31): §6 only — the identity
  lines are this build's (SF 6.10.1, VERSION
  6.10.1, airport_lounge_44). §§1–4 stand as
  written for 6.10; the facelift is unchanged.

Identity lines in the shipped sources: face
corner "SF 6.10.1 · LIVE SYNTHESIS"
(MainActivity.java:166); drawer build line
"BUILD 6.10.1 · VERSION 6.10.1"
(SetupDrawer.java:763); hold-music cache name
airport_lounge_44.mp3 (PlaybackService.java:1352;
the dex carries the 44 name and no trace of the
43, and carries HistoryWipe and the flag key).

## Shelved

- sync-fm/build_syncfm6101.py — commit
  b87e84118ff1961ec209e6d0542ba57f89655d82.
- This report — sync-fm/SYNC-FM-6.10.1-BUILD-REPORT-2026-12-19.md
  (its commit SHA rides in the delivery note, as
  a file cannot contain its own).

Nothing was sent to Ben by the builder; the
syncfm-610 and syncfm-69 trees, MEMORY.md and
SYNC-FM-LISTS.md are untouched. Phone proof is
Ben's, per the scope: topics on the face at first
open, and — subject to plain item 1 above — the
first stories ones he has not heard.
