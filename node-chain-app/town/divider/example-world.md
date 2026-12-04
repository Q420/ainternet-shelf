# The Little Tavern — a simple example world

A three-section world for the divider's first run. The prose
is the author's; the structure is said in EXON, in the same
plain lines the .xon chain sheets use — tailored for this,
per Ben (2026-12-02): words that mean exactly one thing.

```exon
WORLD: the-little-tavern
START: doorway
```

## The Doorway

You are standing in the doorway of a little tavern. The
counter is ahead of you, lamplit, and a booth waits off to
one side by the fire. Nobody here wants anything from you.

```exon
ID: doorway
CHOICES:
- "Step up to the counter" -> counter
- "Take the booth" -> booth
```

## The Counter

The counter. Stools, polished wood, the day's talk already
in the air. The bartender nods at you like she's been
expecting you since morning.

```exon
ID: counter
CHOICES:
- "Back to the doorway" -> doorway
- "Take the booth" -> booth
```

## The Booth

A booth by the fire: high-backed seats, the tavern's noise
turned down to a murmur behind you. The quiet place. Sit,
watch the flames, think or don't.

```exon
ID: booth
CHOICES:
- "Back to the doorway" -> doorway
- "Drift to the counter" -> counter
```
