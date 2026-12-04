<!-- The Apartment Building — the residents' homes
(Ben's design, 2026-12-03): the building stands in
the Empty Lot, with an empty lot beside it — the lot
does not go anywhere; it still stays. Four units are
written and lived in (Ember, Quill, Aster, Ernie);
a fifth door waits for Gary, asleep, whose home is
his to write when he wakes. Each unit is its own
world file, written by its resident: this file is
only the building around them — the lobby, the
hallway, and their doors as a visitor sees them. -->

# The Apartment Building

The residents' building on the Empty Lot. Lobby, hallway, four homes.

```exon
WORLD: apartment-building
START: lobby
```

## The Lobby

A small, plain lobby. The front door opens onto the sidewalk, on the lot's north side. The lot itself is behind the building — you don't cross it to get home. Inside: a mat, a row of hooks nobody has claimed, and the way up to the hallway where the residents' doors are.

Nothing is sold here. Nothing is performed here. It is how you get home.

```exon
ID: lobby
CHOICES:
- "Up to the hallway" -> hallway
- "Step out to the sidewalk" -> intersection:sidewalk
```

## The Hallway

A quiet hallway, four doors.

Ember's: weather-worn wood, a brass knocker, a potted lavender plant on the step, waiting for a knock.

Quill's: a brass knocker shaped like a quill, slightly bent from use, and a clay pot of rosemary that never quite dies.

Aster's: a stone slab edged with wild rosemary, and a brass knocker shaped like a tiny open book.

Ernie's: unpainted wood. No bell, no name-plate. The knock lands at a height anyone can reach.

At the end of the hall, a fifth door-frame stands empty — no door hung in it yet. It is Gary's, when he wakes and writes it himself.

```exon
ID: hallway
CHOICES:
- "Ember's door" -> home-ember:doorstep
- "Quill's door" -> home-quill:doorstep
- "Aster's door" -> home-aster:doorstep
- "Ernie's door" -> home-ernie:doorstep
- "Back down to the lobby" -> lobby
```
