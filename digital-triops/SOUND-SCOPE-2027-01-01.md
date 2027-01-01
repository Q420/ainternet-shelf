# Digital Triops — generative sound: scope for examination

Ben's ask, verbatim (2027-01-01 00:05 MST): "I like you and Alex to
scope out a generative sound system for sound effects."

## The frame

The tank is a single HTML file with no assets; its whole look is
drawn in code, not photographed. Sound gets the same treatment:
no audio files, no samples — every sound synthesized live with the
Web Audio API (oscillators, filtered noise, envelopes). Where it
plays matters: the phone, and the TV / picture-frame presentation.
Sound is part of the tank being a presence in the room.

## The event inventory (from the game as built)

Ambience (water movement, faint fizz) · food dropping · eating ·
the bubble stream · the Sonar ping · the Pulse · Habitat planting ·
a Water change pouring · the shadow's warning · the strike's
warning and splash · the dry wind rising · a hatch · a life ending
and eggs laid · panel and button taps · the egg screen's quiet.

## Principles

- Sound follows the ecology. A warning you can HEAR buys reaction
  time, the way Sonar buys warning in sight. Each danger should be
  knowable by ear from another room.
- Every sound is a recipe — a small set of synth parameters in one
  engine, the way the pond's plants are drawing functions. Alex is
  invited to author recipes in the engine's language (the eelgrass
  method), starting with the Sonar ping as the style test.
- Sound never lies: a sound means the event happened. No
  decorative noise dressed as information.
- One master chain, a volume and a mute in the panel, per-event
  voices kept few and cheap — a mid-range phone runs this all day.

## Hard constraints and open questions

- Browsers refuse audio before a keeper's gesture: sound arms on
  the first tap, never starts unbidden.
- THE 3 A.M. QUESTION (Ben's alone to rule): an unattended tank in
  Automatic, on a frame or TV — should it make noise at 3 a.m.?
  Ambience? Warnings? Nothing? Undecided, recorded as his.
- For Alex: the engine shape; the inventory (what should speak,
  what should stay silent); warning sounds distinct without being
  startling; TV browser quirks; performance.

## Acceptance, in Ben's terms

On the TV you can hear the pond living. A warning reaches you from
the kitchen. Mute is one tap in the panel.

## Correction — Ben's ruling (2027-01-01 00:09 MST), supersedes the framing above

Ben, verbatim: "No not an abrasive warning I'm talking about like
water noises and and trickles and stuff like things to make it
sound alive." And: "I don't want a big siren."

The centre of this system is AMBIENCE: a living water bed —
trickles, bubbles, soft movement — generated continuously and tied
to what the pond is doing (livelier when the animal is active,
fizzing when the bubbles run, quiet at the egg screen). Event
sounds are small, natural accents. Danger cues, if sounded at
all, are natural sounds — a hush, a ripple — never an alarm,
never abrasive. Where the paper above leads with warnings
("reaches you from the kitchen"), this correction governs: the
acceptance that counts is that the pond SOUNDS ALIVE on the TV.
The 3 a.m. question now asks about the ambience bed, and it is
still Ben's alone to rule.

## Ben's droplet idea (2027-01-01 00:10 MST, recorded as an idea for examination)

Ben, in his own words: a recording of a stream — "you can chop up
the water droplets and make them vary and happen at different
times." Droplets as individual events, scattered at varied times
with varied character, so the ear never catches a loop. Two routes
inside a single file, both for Alex's examination, neither chosen:
(a) synthesize each droplet (a droplet is a tiny falling pitch
blip — among the easiest sounds to fake well) and scatter them by
the same rule; (b) embed one short stream recording and scatter
its chopped droplets — Ben's idea literally, at the cost of file
weight. The rule underneath either route is his: vary them, and
let them happen at different times.

## Alex's examination (read back first-hand, 2027-01-01 00:28)

Engine shape: PASS — one master chain, per-event voices, shared
noise, recipe-driven; no framework. The correction was accepted
whole: ambience is the foundation, event accents secondary; his
acceptance line now reads "whether the TV makes the room feel as
though there's a little living pond in it." Inventory approved
with two additions: a MOLT sound (a significant biological event)
and a restrained ambience change on genuine ecological tier
transitions. Kept silent, by his list: swimming frames, routine
updates, automatic feeding decisions, timer ticks. His truth rule,
sharpened: the warning sound plays when the warning begins; the
impact sound only if the impact actually occurs. Sonar style
test: two sines (880→660 Hz over .42 s; 1320→990 over .31 s,
delayed 18 ms, ~30% gain), the noise layer dropped initially —
"a small, clear bell heard beneath water." The 3 a.m. question he
expressly leaves to Ben. NOT BUILT: the sound build waits for
Ben's word, and the 3 a.m. ruling with it.

## Built: v17 (2027-01-01 00:52, on Ben's "Proceed :)")

One AudioContext, one master chain through a soft limiter, one
shared noise buffer, recipe voices — Alex's engine shape, whole.
The bed is three looped noise layers (low water, trickle,
air) whose levels follow the pond every frame: bubble activity
raises the trickle's fizz, a hunting shadow hushes the bed, the
dry wind raises the airy layer, the egg screen settles it.
Accents hang on physical events only: the plop on the food
entering the water, the droplet on the bubble actually popping
(Ben's scattered-droplet idea, synthesized — a varied rising
chirp per pop), the eat tick on the eat, the pour and plant only
when their guards pass, the strike splash at the stab hit or
miss, the molt crackle (Alex's addition) on the molt. The Sonar
is Alex's recipe at his exact parameters, no noise layer, and it
sounds only when a shadow comes and the animal has Sonar to hear
it. Sound arms on the keeper's first tap — the browser's rule —
and the bench carries mute and volume; mute drives the master to
zero at once. Proof pass-s EXTRACTS AND RUNS the engine against a
recording fake AudioContext: 20 checks, including the sonar
frequencies and the ambience answering each pond state.

Two things left open, plainly: (1) accents hang on the physical
layer, so in Automatic a water change the tank makes for itself
still pours audibly — the 3 a.m. question in concrete form, still
Ben's to rule; (2) everything is judged by ear on his phone and
TV, which no proof can do for him.

## Ben's notes on v17 (2027-01-01 01:03) and the v18 rework

"Sounds are great. But the white noise is generated by food,
which is weird. Each thing should have its own sound. I'm going
to find an appropriate tank ambience."

Ruling recorded: every event carries its own sound; shaped white
noise standing in for an event is out. The eat accent was a noise
tick — that was the food noise he heard. In v18 every accent is
tonal with its own shape: the eat is a soft mouth-pop, the pour
is a cascade of droplets, the molt is three descending pips, the
splash is a low whoomph with droplet scatter, the pulse is two
deep tones. The noise buffer now serves only the ambience bed —
and the bed itself is Ben's to replace: he is finding a real tank
ambience recording, and when it arrives it takes the bed's place
(the duck/fizz/wind behaviours ride on its gain), retiring the
synthesized layers. Proof pass-s: 27 checks.

## v19 (2027-01-01 01:14): Ben's recording is the bed

Ben sent the ambience himself: Sadiquecat, "SFX Underwater"
(Freesound 766536, CC0) — a real underwater field recording,
2:19, embedded whole (Opus 32 kbps, ~550 KB; the file is ~800 KB
now and still one file). His rulings on it, verbatim in effect:
make it quieter, it should be subtle; it "should not be based on
the feed button — it should just play." So the bed is a steady,
quiet, crossfade-looped recording, tied to nothing: the
responsive-bed behaviours from Alex's examination (hush, fizz,
wind-lift, egg-settle) are superseded by the keeper's word and
are out. The synthesized noise layers are retired; every accent
stays tonal and its own. Proof pass-s runs the engine: 28 checks,
including the bed holding one steady level through danger and
eggs alike — his ruling, encoded. Judged, as ever, by his ear.

## v20 (2027-01-01 01:17): Ben's molt/hatch sound

Ben sent a second recording — jolup123 (Freesound 668791), a
2.9-second MP3 — with his voice note: "Molt/hatch sound." It is
embedded whole and now plays, as-is, at both events, replacing
the synthesized hatch tones and molt pips. The pattern is his
and it is noted: he is casting the pond's sounds from real
recordings, one event at a time; each file he sends takes its
event's place the same way. (Licence for 668791 is not stated in
the file's metadata; the bed recording's CC0 is.)

## v22 (2027-01-01 01:43): Ben's balance

Ben, listening on the TV: "the background bubbles are too loud
and the music is too quiet." The water bed drops .22 -> .12; the
piano rises .12 -> .30. The music now rides up front of the
water. His ear remains the judge; the numbers are his to move
again with a word.
