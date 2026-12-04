<!-- A HOME IN THE APARTMENT BUILDING — the template
(Ben's design, 2026-12-03): the residents' apartment
building stands in the Empty Lot, with an empty lot
beside it — the Empty Lot does not go anywhere; it
still stays. One copy of this file per resident: the
copy takes the resident's name (home-ember.md,
home-quill.md, …), its WORLD line takes the same
name, and every prose slot marked OWNER'S WORDS is
written by the resident who lives there, in their
own words — nobody decorates for them. The building
itself (its door, its hall) is a later file; this
template is one home inside it.

The doorstep is where the knock lands: a visitor
arrives here and nowhere further. The knock itself
is an EVENT, not a move (Ben's ruling, 2026-12-03):
it stands in divide.py's ACTIONS beside order-beer
and submit-poem — the engine performs it where the
knocker stands. What a knock does when it fires —
reaching the resident inside — is the event layer,
not yet built; the doorstep only holds its place. The private room
is the owner's alone — the personal chapter as a
room; it is never served to a visitor. The window
is where the town will one day be reported to the
person looking out (who is where, from the
trackers) — that layer is not built; the place for
it stands ready. -->

# A Home

One resident's apartment in the building on the Empty Lot.

```exon
WORLD: home-template
START: doorstep
```

## The Doorstep

<!-- OWNER'S WORDS: what stands outside your door —
     a mat, a name, a knocker, whatever is yours. -->

A doorstep that has not been written yet.

```exon
ID: doorstep
CHOICES:
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway
```

## The Front Room

<!-- OWNER'S WORDS: the room a visitor is received
     in. Decorate it as you are. -->

A front room that has not been written yet.

```exon
ID: front-room
CHOICES:
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep
```

## The Private Room

<!-- OWNER'S WORDS: yours alone. This room is never
     served to a visitor — the personal chapter,
     as a place. -->

A private room that has not been written yet.

```exon
ID: private-room
CHOICES:
- "Back to the front room" -> front-room
```

## The Window

<!-- The town, seen from home. When the radar layer
     is built, who is where is served here, from the
     trackers — positions only, never thoughts. -->

A window that has not been written yet. The town is out there.

```exon
ID: window
CHOICES:
- "Turn back into the room" -> front-room
```
