# SYNC FM · THE MOUTH TAKES THE VOICE — SCOPE

Written by Remmy, 2026-12-21, on Ben's tap. Ben's
report: the voice's mouth moves with any audio, the
hold music included, and it no longer tracks the
beats of the speaking the way an older version did —
"obvious and annoying," his words, waited until it
was both.

## Governing sentence

**The mouth moves when the voice sounds, by as much
as the voice sounds — and at no other time, for no
other sound.**

## What is actually wrong (read in the 6180 tree)

The voice side of the station is innocent. The
playback service still publishes the real level,
exactly as the 2.4/2.5 mouth-sync work built it:
the RMS of the voice samples at the playback head —
what is sounding *now* — voice only, zero while
paused, zero at an item's end, and zero while the
hold music plays, in its own documented words:
"the level is the HOST'S VOICE only, never the
music." It stands on `StationState.voiceLevel`,
updated every write and every drain tick.

The face side is where the truth stops:

1. **The face is told the wrong fact.** The host
   pushes the face's speaking state from
   `StationState.playing` — which is true while
   *anything* plays: bed, hold music, music slots,
   the front wait. The face therefore believes she
   is speaking through every bar of music.
2. **The mouth never reads the level.** In the
   face's own script, while "speaking," the mouth's
   target is `Math.random()` — a fresh random
   opening every ~180 ms, with random rests — the
   template mock-up's simulated talking, carried
   through the 6.11 conversion. The real level,
   published a few files away, has no reader on
   the face side at all.

That is the whole diagnosis, and it answers Ben's
"what changed": the old face read the level; the
conversion kept the drawing and replaced the
driver with the mock-up's fake. The fix is a
reconnection. Nothing needs inventing.

## The build

**1. The level crosses to the face.** The host's
standing state push gains the voice level: while
the station runs, the face receives the current
`StationState.voiceLevel` at a cadence comparable
to the face's own 90 ms tick. While the station
stands off, no level is pushed — the power law
holds, no polling a dead station. The level
machinery in the playback service is **not
touched**: it was right, and it stays right.

**2. The mouth takes the level as its target.**
In the face's script, the mouth's target becomes
the pushed real level, through the face's own
standing smoothing and geometry — the lerp, the
gain, the smile-rest are the drawing's behaviour
and they stand. One gain constant may need setting
against the real level's scale (the old gain was
tuned against random numbers); it stands as a
single named constant, and Ben's eyes are its
acceptance, as with every face matter. During
music, the front wait, and every other non-voice
sound, the level is zero by the publisher's
design, so the mouth rests as the smile — the
music problem is not separately fixed; it dies
with its cause.

**3. The fake comes out whole.** The random
syllabic generator is removed, not disabled, not
kept as a fallback. The speaking flag leaves mouth
duty: the builder verifies it has no other consumer
on the face, and if it has none, the host's
speakingState push is retired with it. Removal,
not addition — the standing way.

## What this build does not touch

The drawing: every visual — geometry, blink,
glance, the happy flash, the wake pop — is Ben's
template and stands byte-for-byte. This build
changes what *drives* the mouth, never what the
mouth *is*. The bed and hold music: untouched.
The playback service's level arithmetic: untouched
and already benched. Everything else in the app:
untouched.

## Benches

- A source pin on the shipped face: no `Math.random`
  stands in the mouth's path.
- A pin that the host's level push carries
  `StationState.voiceLevel` — the real signal, not
  the playing flag.
- A pin that the playing flag no longer reaches the
  mouth.
- The standing level benches (the playback-head
  arithmetic) pass unchanged, and the full suite
  with them.

## Queue position

As first written, this correction stood behind the
queue-retention build and was to build alone.
**Ben amended that the same day (2026-12-21 14:28):**
"Can we conclude that with the other build that's
going to happen since this is a pretty small build?"
— it folds into the retention build. One tree, one
delivery, one install; the two acceptances stay
separate and clean (the queue surviving stop is
proven by the count resuming; the mouth is proven
by the music test), so folding costs the verdicts
nothing. This follows Ben's standing efficiency
ruling of 2026-12-20: fold changes into a running
build rather than spawning separate builds where
possible.

## Acceptance, in Ben's terms

On Ben's phone, on the delivered build:
- During the hold music and the front wait, the
  face rests — the smile, still — however long the
  music plays.
- When she speaks, the mouth opens and closes with
  her actual syllables: the beats he remembers
  from the old version, because it is the old
  version's signal, reconnected.
- Paused, the mouth is the smile. Off, the face
  sleeps. No third behaviour exists.
