# SYNC FM · ENCODING THE DAYLIGHT HOURS — SCOPE

Written by Remmy, 2026-12-21, on Ben's tap: "Scope the
Daylight Hours encoding paper with those four legs in
it." The rundown of record is the draft Ben received
the same day (SYNC-FM-DAY-EDITION-PROGRAMME-DRAFT-
2026-12-21.md): twelve named hours, noon–midnight,
from High Noon to Last Transmission. The four legs are
from the encoding check against the shipped 6.17.1
tree, delivered to Ben with this paper's offer.

## Governing sentence

**At any hour, the station airs the programme written
for that hour — introduced under its own edition's
name, drawing on strands that stand, with music that
lasts as long as its slot says.**

## The trade, named before anything else

As first written, this build stepped in front of
**Build A — SCOUT ASKS** (the methods programme's
first build) in the queue. **Ben amended that the
same day (2026-12-21 13:47): "Maybe we should build
it in order so we don't run into issues."** The order
stands as the programme paper set it: Build A first,
this encoding build after it. The paper is unchanged
in every other particular; only its queue position
moved, at Ben's word.

## Leg 1 — the 24-hour clock

The schedule holds twelve chunks and the hour mapping
is `hourOfDay % 12`, so 13:00 is After Hours again.
The schedule becomes twenty-four chunks: the overnight
twelve stand exactly as encoded (their content is not
touched), the daylight twelve are added from the
draft, and the mapping becomes the hour itself.
Every bench pin that assumes the twelve-hour repeat
is re-read and re-pinned where the new shape moves it,
each named in the build report.

## Leg 2 — the edition's name is data, not a constant

Every programme brief currently hardcodes the
overnight broadcast identity ("The Night Shift") into
Scout's and Writer's tasks. The broadcast identity
becomes data carried by the chunk — its edition and
its programme name — and the briefs compose from it.
High Noon is introduced as High Noon, on The Daylight
Hours; Midnight Transmission keeps its own name on
the overnight edition. No other wording in the briefs
changes.

## Leg 3 — every themed slot stands on a strand that exists

A themed slot draws the strand named in its data, and
only if that strand stands; otherwise it falls back
to general news. Audited against Ben's seeded topics,
the draft's strands stand except two. This build seeds
them through the standing custom-topic path, the same
way his other topics arrived — name-only, removable,
his:

- **true crime** — under The Case Files.
- **history** — under Forgotten Histories
  (archaeology stands already; it is adjacent, not
  the same, and does not substitute).

And the honest shape of a name-only strand, stated so
the paper matches the machine: it sieves the whole
catalogue for the name in a story's title or gist.
The §11 and §12 feeds feed the paranormal and
true-crime sieves because their stories carry the
words; nothing binds a slot to a section's pile. A
deeper binding is the Source Shelf conversation, and
it is **not in this build**.

The build carries a bench audit: every themed slot in
both editions names a strand that stands in the seed.
A slot that cannot name one fails the bench, not the
broadcast.

## Leg 4 — music lasts as long as its slot says

A MUSIC slot's measure is fixed at 240 seconds of
ambient bed, so the Neon Hour as drawn would air two
four-minute measures and fall silent into the bed. In
programme mode, a music slot now airs for its span —
the minutes from its start to the next slot's start —
as successive measures back-to-back, the way a speech
slot fills to its span under the 6.16 law. The Neon
Hour's 19:05 selection runs its ~25 minutes; the
19:50 carry runs its ~10. The free stream's bed is
untouched, and music between stories elsewhere in
the programme keeps its standing measure — only
slots whose span exceeds the measure stretch, and
the stretch is the slot's own length, never a loop
past it.

## What is not in this build

- The methods kinds (GDELT and its kin) — Build A,
  next in the queue.
- The theme-strictness gate, the broadcastability
  pass, and the Writer formatting skill — the
  editorial build, still its own sitting.
- The presenter-link fix, the lane-call cap, and the
  produceChunk catch — named hazards, still awaiting
  Ben's word, unchanged by this paper.
- Any change to the Overnight Edition's rundown, the
  free stream, the fill law, or the front wait.

## Acceptance, in Ben's terms

On Ben's phone, on the delivered build:
- At a daylight hour, the station airs the daylight
  programme written for that hour — at 13:00, The
  Wide World, not After Hours again.
- The presenter introduces a daylight programme by
  its own name, under its own edition — never as
  part of the overnight show.
- The Case Files tells true crime and Forgotten
  Histories tells history — not general news under
  dark titles.
- The Neon Hour's music runs its span.
- At 00:00 the station hands over to Midnight
  Transmission, and at 12:00 to High Noon, with the
  front wait standing at each switch-on as it does
  today.

## Build identity

Base tree: the current shipped tree at build time
(6.17.1 today). New package, incremented version,
assigned at the build. The rundown text travels to
the builder whole, from the draft of record — not
from this paper's summary of it.
