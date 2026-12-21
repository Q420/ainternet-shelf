# SYNC FM · THE QUEUE SURVIVES STOP — SCOPE

Written by Remmy, 2026-12-21, on Ben's tap. Ben's
case, in his words: 20 of the 60 minutes written, he
presses stop; on play, all of it is gone — "that's a
lot of wasted stories… stories that are not being
told, which Scout is going to think were told, so he
won't find them again." His ruling on the shape:
"that stuff should stay in the queue."

## Governing sentence

**Nothing the station has written is ever thrown
away by a stop. Written work leaves the queue by
being told, or by Ben's own hand — never by the
off switch.**

## Where the work dies today (traced, not guessed)

Read in the shipped tree (6171), 2026-12-21:

- Produced chunks live in `progStore`, a map of
  chunk instances by absolute hour, held in the
  playback service's memory. A chunk's written items
  exist nowhere else.
- The face's stop runs `endStream()`: the engine
  shuts down and the service stops itself
  (`stopSelf()`). The map dies with the service.
- The next press of play is a cold start, by a
  design note written for 6.5: "Off means off —
  nothing follows a stop."

That note predates both the programme and the fill.
In 6.5 there was no hour of writing standing in
memory for a stop to destroy. There is now — and
since 6.14 the register marks a story told when it
is *written*, so everything stop destroys is also
struck off Scout's map of the world permanently.
The register is not the fault and is not touched by
this build: marking at acceptance stands. The fault
is custody. Stop was designed when there was nothing
to keep; now there is, and stop must learn to keep
it. This paper amends the 6.5 stop, at Ben's word,
for written work only.

## The line the register draws

The register's shadow is exactly the boundary of
what must be retained:

- **Written items are marked.** A segment the Writer
  produced stands in the told register. If it is
  discarded unaired, it can never be found again.
  Everything marked must be kept.
- **Raw piles are unmarked.** Material Scout has
  gathered but the Writer has not written is in no
  register; if it dies, Scout can find its like
  again. Piles may die at stop, as they do today.

Retention covers finished writing, and only finished
writing. That is not a compromise — it is the whole
of the loss.

## What the build does

**At stop:** before the service ends, every standing
chunk instance — the current hour's, the one being
filled (at whatever minutes it has reached), and
the next hour's, if Scout had begun it — is written
out to the station's shelf as standing queue data:
each item's text, its order, its slot, and its
hour stamp. Then stop proceeds exactly as today:
silence, everything halted, off means off for
*activity*. What changes is custody, not conduct.
The queue's home follows the register's home — the
shared shelf folder when the all-files grant stands,
the app's private folder when it does not — with the
register's own standing caveat: private custody
survives stop and process death, not uninstall.

**At play:** before any new production is
commissioned, the standing queue is read back.

- If a retained chunk's hour is the current hour,
  it resumes standing: its written items air in
  their order, the front wait counts what already
  stands toward the minutes account, and production
  continues filling the chunk behind the speaker
  from where it left off. Ben's case, answered
  exactly: 20 written minutes survive the night
  and are the first 20 the station speaks.
- If a retained chunk's hour has passed, its
  unaired items do not die with their hour. They
  fold into the current hour as pre-written fill:
  Producer is offered them, by kind and strand,
  before any new writing is commissioned for a
  matching slot, and judges them as it judges
  anything. An item aired leaves the queue; an
  item never aired stays in the queue. Nothing
  folds twice, and nothing is re-written — the
  Writer is never called for work that already
  stands written.

**Unchanged:** pause (production already stands
warm under pause; this paper is about stop). The
told register — no un-marking, no re-marking, no
second marking path. The free stream — its written
blocks already persist on the shelf by standing
design; this build's scope is the programme chunks,
where the loss is proven.

## Benches

- Stop with a partial chunk standing (20 of 60):
  on play, the same items air in order, the Writer
  is not called for them, and the minutes account
  opens at 20, not 0.
- Process death, not just stop: the queue is read
  back from its shelf home on the next start.
- The hour-turned case: a retained item from a
  past hour is offered as pre-written fill, airs
  once, and leaves the queue.
- Register integrity: across a stop/play cycle,
  no item is un-marked, none is marked twice, and
  no retained item is ever re-gathered as new.

## Queue position

Directly behind **Build A — SCOUT ASKS** (in flight
as this paper is written), per Ben's tap, and ahead
of the Daylight Hours encoding — a correction to
live machinery before new programming is encoded
on top of it. The encoding paper's order is amended
by this one's existence; nothing in either paper's
scope changes.

## Acceptance, in Ben's terms

On Ben's phone, on the delivered build:
- Write part of an hour, press stop, press play:
  she speaks the writing that was standing, and
  keeps writing behind it. The count resumes where
  it stopped.
- Stop at night, play in the morning: last night's
  unaired writing is in today's programme as fill —
  told at last, not burned.
- No story the station has written is ever struck
  off Scout's map without having been heard.
