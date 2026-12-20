# sync fm 6.10.1 — scope (2026-12-19, Ben's words 23:10)

Ben, on the delivered 6.10: "I'm not worried about
removing it properly but let's do one more 6.10 except
it's going to add my topics back. Plus any others that
you think would be relevant. and delete the history so
I can rehear the stories that I missed."

Three items on top of the facelift, which carries over
exactly as delivered. Nothing else moves.

## 1 · His topics back — guaranteed at first open

His ten topics, from the seed that has shipped in the
code since 5.0 (Topics.DEFAULT_SEED, his order): music,
sicamous, technology, conspiracy, gaming, movies,
artificial intelligence, openai, anthropic, trump.

Why they can miss on a fresh install, read from the
code: the seed is applied by the ENGINE at engine
start, into whichever home is in force — and on a
fresh package the file-access grant does not stand
yet, so the live home is the new app's empty private
store, and the face draws its stops before the seed
has anywhere visible to land. The fix is placement,
not machinery: in this build the seed is applied at
APP start, in MainActivity, before the face builds its
stops — so his ten stand on the face at first open,
grant or no grant, engine started or not. They remain
what they have always been: ordinary custom topics in
topics.txt, togglable, steerable, removable — never
hard-coded strands. The two-homes discipline of 6.4 is
untouched: when the grant lands, private folds into
shelf as before.

## 2 · Five more topics — Remmy's picks, named for his veto

Added to the seed through the same door, name-only,
removable like his: **space**, **science**, **ufos**,
**archaeology**, **paranormal**. Chosen from his own
listening: the station's original strands were ai,
science and space before the built-ins were retired,
and the strange is his home ground (it is also where
the sections library points). These are Remmy's
additions under Ben's delegation ("any others that
you think would be relevant") — any of them can be
struck at the tap, and all of them can be removed in
the drawer like any custom topic.

## 3 · The history deleted — once

Ben's reasoning, settled in discussion (23:05–23:07):
of the ~245 stories in the told register he has heard
maybe 40; deleting the history lets him rehear the
ones he missed; the register still acts as it is
supposed to act afterwards; and the proper fix (Alex's
findings) can still be applied later.

So: at this build's FIRST start, before the Producer
loads the register, the app deletes told-register.txt
from BOTH homes — the shelf copy in syncfm-shelf (the
245 live there) and any private copy. A one-time flag
in the app's private preferences marks the wipe done;
it can never fire again. From the next story onward
the book accumulates exactly as designed. The SETUP
history view will stand empty until she tells again —
that is the wipe, seen from the drawer.

## 4 · Identity, benches, delivery

- Tree copied from syncfm-610 (the facelift as built);
  package `ca.mrnight.syncfm44`, versionCode 37,
  versionName 6.10.1; face line "SF 6.10.1 · LIVE
  SYNTHESIS"; drawer build line "BUILD 6.10.1 ·
  VERSION 6.10.1"; hold music asset renamed
  airport_lounge_44.mp3; APK `sync-fm-6.10.1.apk`;
  Ben's keys aboard as assets/embedded-keys.txt
  (142 B, presence/size only).
- Benches: the 6.10 suite (760) carried; new benches
  pin §1 (the seed applied before the stops are built;
  all fifteen names standing after a simulated fresh
  start with no grant), §3 (the wipe deletes both
  register files exactly once; a second start deletes
  nothing; a register written after the wipe survives
  later starts).
- Delivery: straight to Ben's phone in chat on the
  build's landing, attachment labelled exactly
  `sync-fm-6.10.1.apk`. Phone proof is his: topics on
  the face at first open, and the first stories ones
  he has not heard.

## The trade (§1.6)

This build displaces nothing scheduled. The Technical
Breakdown update remains owed after it. Alex's three
findings remain open; §3 is the listener's move Ben
chose, not the fix, and the scope does not pretend
otherwise.
