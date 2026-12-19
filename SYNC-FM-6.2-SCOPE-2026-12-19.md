# sync fm 6.2 — indicator (carried), topics back,
# the 32 voices: SCOPE AND PLAN

Written 2026-12-19 (Remmy's hand) under Ben's bundle
ruling of 16:26: "The scope covers all three in. This
build." Nothing builds until Ben examines this paper
and says the word — the order he set at 15:36 today.

## The rulings this rests on (Ben's, 2026-12-19)

- 16:22 — the indicator fix, his words: "The fix is
  making the indicator show what's actually being
  listened to."
- 16:24 — "Next build. Indicator, topics back, and
  the 30 voices :)"
- 16:25 — the roster corrected by his own asterisk:
  32. The picked set: 10 female, 10 male, and the
  funny bench of 12 (the bench he completed at
  15:29-15:30, ruling the last two characters in).
- 16:26 — "The scope covers all three in. This
  build." One build, one install: the three items
  ride together.

## §0 · Where the indicator stands

BUILT. The 6.1 build (dispatched on the 16:22 ruling)
completed at 16:26 with 549 benches PASS / 0 FAIL:
the corner now repaints in the face's refresh loop
from StationState.voiceLine, the service's live note
of what is actually speaking; the one-time preference
paint is deleted. Tree: apk/syncfm-61/. Report:
SYNC-FM-6.1-BUILD-REPORT-2026-12-19.md.

Per the bundle ruling, 6.1 is NOT a separate install.
It was never presented to Ben as one. It stands as
this build's base tree and its indicator phone proof
folds into §5 below. LISTS is annotated to say so —
built, folded in before install, at Ben's ruling.

## §1 · The three items

### 1 · The indicator — carried, not rebuilt

The syncfm-61 tree is the base. No indicator work
remains except its phone proof (§5). If the topics
or voices work touches MainActivity, the corner's
live paint is regression-checked by CornerBench,
which carries in the suite.

### 2 · Topics back

Symptom (Ben's phone, 6.0, 16:19): the topic row
shows GENERAL NEWS alone. His ten topics — music,
sicamous, technology, conspiracy, gaming, movies,
artificial intelligence, openai, anthropic, trump —
do not stand.

What is KNOWN (code-checked 2026-12-19 16:24): the
seed list in Topics.java is identical in 5.3, 6.0
and 6.1 — the topics did not fall out of the code.
topics.txt is a shelf file, shared across packages;
a fresh package starts without the shelf grant and
reads its private folder until the grant is given
(the setup pilgrimage, witnessed 2026-12-19 14:52).

What is NOT known: the exact mechanism that left
the row empty — whether the seed never ran against
the file the new package actually reads, whether
the grant state split the app's view of the shelf,
or whether the row itself failed to show what the
machine holds. Similar is not the same; nobody
guesses.

PLAN CONSEQUENCE: diagnosis first (plan step P1) —
the Topics load/seed order and the Shelf resolution
read in the 6.1 tree, the mechanism stated in the
build report BEFORE any fix is chosen. The fix is
the smallest change the diagnosis proves. "Back"
is claimed only when his ten stand in the row on
his phone (§5).

### 3 · The 32 voices

The roster is governed by PHONON-VOICE-SHORTLIST-
2026-12-19.md (names + catalogue IDs in its
appendix; the builder works from that record, not
from a re-typed list):

- FEMALE (10): Harper, Hadley, Everly, Delia,
  Juniper, Zoey, Marlowe, Brooklyn, Tilly (UK),
  Bryony (UK).
- MALE (10): Trevor, Preston, Miles, Sterling,
  Easton, Micah, Russell, Reuben (UK), Toby (UK),
  Hugh (UK).
- CHARACTERS — the funny bench (12): Captain Silas
  Blackwater, Old Mortlake, Vyrmathrax the Ancient,
  Grub the Ogre, Sir Bramwell, Fairy Godmother, The
  Thing Under the Stairs, Morwenna of the Deep,
  Azgorath, Fennick the Young Elf, Master Aldric,
  The Snow Queen.

Design, following Ben's standing law and his own
cleaned drawer design (sync-fm-setup-page.html):

- The drawer's VOICE section becomes the picker:
  the 32 in three groups — Female / Male /
  Characters — in the grid shape of Ben's page.
  Harper stands as the fresh-install default (the
  one voice his ear has approved; her file already
  rides in the essentials).
- Fetch-on-pick, download-once (Ben's standing
  voice law from the Kokoro era: download the voice
  he's trying to use, as he tries to use it). A
  pick whose file is not yet on the shelf fetches
  it — once — to the shared shelf, where it lives
  across builds like every essential. A pick whose
  file stands on the shelf is instant. The drawer
  says plainly which state a voice is in.
- The guest voice chooses from the same 32, in the
  guest fold, default "Same as host" (the standing
  default).
- Switching: a pick takes effect at a segment
  boundary — never mid-sentence, never cutting the
  speaking story. The builder verifies against the
  speech seam what the earliest honest boundary is;
  if the seam only allows next-start, that is
  reported in the build report as the behaviour,
  not papered over.
- Engine plumbing already proven in 6.0:
  ptts_add_voice registers a voice file from any
  path; ptts_set_voice selects it. Downloaded
  voices register at engine load from the shelf.

## §2 · Out of this build (named)

- Bumpers. The character voices arrive as selectable
  host/guest voices only; nothing inserts them
  between stories. Ben's bumper idea (2026-12-19
  15:30) remains its own unscoped design.
- The rest of the catalogue: the other English
  voices beyond the 32, and all non-English voices.
- NPU work. UI redesign beyond the VOICE section's
  picker in Ben's page shape. Any production, block,
  Writer or Scout change the topics diagnosis does
  not strictly require.

## §3 · The plan, in order

- P1 · Topics diagnosis: read the load/seed order
  and Shelf resolution in the 6.1 tree; state the
  mechanism in the build report; the fix chosen
  from the evidence, smallest first.
- P2 · Voice plumbing proof: on the bench harness,
  register a second voice from a shelf path (one of
  the 32 — a character) beside Harper and render
  the check sentence in it through the shipping
  seam. Two voices, one engine, before any drawer
  work.
- S1 · The topics fix, per P1.
- S2 · The picker: drawer VOICE section rebuilt to
  §1.3 (groups, fetch-on-pick, per-voice state,
  guest list, Harper default); voice switching at
  the boundary P2/the seam allows.
- S3 · Benches: the 549 of 6.1 carry (CornerBench
  included); new fixtures NAMED in the report —
  the roster table in the build matches the
  shortlist appendix exactly (all 32, IDs too);
  the fetch-on-pick path and the on-shelf path;
  the topics behaviour P1 proved out.
- S4 · Delivery: APK + build report + LISTS (6.2 at
  the top of DONE, built-and-delivered, PHONE PROOF
  PENDING in §5's terms; the 6.1 entry annotated as
  folded in).

## §4 · Identity

Base tree apk/syncfm-61/ → apk/syncfm-62/ · build
script apk/manual/build_syncfm62.py · package
ca.mrnight.syncfm35 · versionCode 28 · versionName
6.2.0 · drawer "sync fm 6.2" · corner tag SF 6.2 ·
hold-music cache airport_lounge_62.mp3 · APK
sync-fm-6.2.apk · keystore the standing one
(password never printed) · manifest component
names fully qualified, always.

## §5 · Acceptance (Ben's terms, on his phone)

- After the pilgrimage on the fresh install: his
  ten topics stand in the row beside general news,
  before he adds anything by hand.
- The corner follows the voice that's actually
  speaking, through every switch below (the 6.1
  proof, folded in).
- VOICE shows the 32 in their three groups. Pick
  one not yet fetched (a character, say): it
  fetches once, and the next story comes out in
  that voice. Pick Harper again: instant, no fetch,
  and she's back.
- The guest fold offers the same 32; "Same as
  host" still stands as the default.
- No Kokoro anywhere; the station's ordinary
  listening — gapless play from stock, the buffer
  law — undisturbed.

## §6 · What will still be wrong if this works perfectly

- No bumpers: Captain Silas can host the whole
  programme if Ben picks him, but nothing yet
  brings him in for ten seconds between stories.
- A voice's long-listen stamina is per-voice
  unknown until Ben lives with it; the picker makes
  auditioning cheap, it does not pre-judge it.
- The topics diagnosis may convict the pilgrimage
  itself (the grant split) rather than any code —
  in which case the honest fix may be smaller than
  a build change, and the paper's P1 says so before
  S1 spends anything.

## §7 · The trade (Rulebook §1.6)

This build displaces the voice-audition listening
pack as a separate exercise — the picker IS the
audition, on Ben's phone, in the station itself.
Nothing else in flight is touched; 5.3's remaining
proof items and the §6 leftovers of 6.0 (numbers
as speech, the long listen) ride along as listening
Ben does anyway.

## Approvals on record

- The indicator fix: Ben, 2026-12-19 16:22 (built
  as 6.1, folded in per the bundle ruling).
- The bundle — all three in this build: Ben,
  2026-12-19 16:26.
- The roster of 32: Ben, 2026-12-19 16:24-16:25.
- THIS PAPER: awaiting Ben's examination and word.
  No build starts without it.
