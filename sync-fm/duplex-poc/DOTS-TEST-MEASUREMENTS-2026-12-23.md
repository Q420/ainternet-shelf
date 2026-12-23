# Dots test — measurements

Run 2026-12-23, on Ben's order ("Run the dots test", 04:20), with
his scope widening of 04:21 folded in (punctuation variants at the
same joints, delivery stats on every render, and William's clone
voice attempted on the full matrix). Bench only: no app, no phone,
nothing about Stage B.

## The questions

Ben's design, in his words: "If you put the dots in the middle of
the sentence between two words we can actually measure the gap that
the dots create" and "test it again at the end of a sentence to see
if it allows the recording to trail on with silence."

1. **Mid-sentence:** what does a series of dots buy at a joint
   between two words — and does the gap grow with the number of dots?
2. **End of sentence:** do dots let the recording trail on with
   silence after the last word — how much, and of what character?
3. **Extension (Ben, 04:21):** price the neighbouring punctuation
   (comma, em dash, full-stop break, exclamation) at the same
   joints, read the 2026-12-21 delivery measures on every render,
   and run the whole matrix in a third voice — William's clone —
   "because we can measure both without affecting each other."

## Method

- **Render path (the proven one):** `phonon-assets/proof/proof`,
  the same harness, checkpoint and shim as the 2026-12-21
  punctuation experiment. 24 kHz mono WAV out. No speed parameter
  exists on this path; none was simulated.
- **Voices:** Harper (`voices/4SZHfMpw-p46Ywgs.safetensors`) and
  Preston (`voices/qIxlZ7Ei8KvWlyQH.safetensors`) from the shipping
  self-contained assets; William = the Placid Barrel clone file
  (`voice-clone/placid-barrel.safetensors`). **The harness loaded
  the clone file without error and rendered the full matrix** —
  no workaround, no substitution.
- **Material:** two base sentences. Within each set the words are
  identical across every variant — verified programmatically
  (strip punctuation, compare token sequences; the MID "break"
  variant capitalises "And", which is part of the sentence break).
  Only the punctuation at one joint changes.
- **Controls:** MID plain re-rendered once per voice. The engine
  is again effectively deterministic: control pairs agree exactly
  on duration and within 0.01 s on the measured gap (pitch: within
  0.1 semitone of median for Harper/Preston; William's two control
  renders sit ~0.5 semitone apart — his pitch noise floor is
  wider, and his small pitch differences below are read against
  that).
- **Gap measurement:** audio decoded via ffmpeg to 16 kHz mono.
  Energy segmentation: 20 ms frames / 5 ms hop RMS; speech
  threshold = max(0.006, 8% of the file's 95th-percentile frame
  RMS). The valley→and gap is the below-threshold run between the
  end of "valley" and the start of "and" (in every file it is the
  single dominant internal silence run in that region, followed by
  the short speech burst that is "and"). Honest precision: about
  **±0.02 s** (frame size and threshold choice), with the control
  pairs agreeing within 0.01 s.
- **Whisper cross-check — reported honestly:** faster-whisper
  (base) word timestamps were run on every render, but they could
  not resolve the gap: whisper tiles the words contiguously (it
  returned a valley→and gap of 0.00 s in every MID file) and its
  word boundaries sit ~0.2–0.5 s earlier than the energy
  envelope's. The energy segmentation is therefore the operative
  measure; whisper served only to confirm word identity and order.
- **Trailing measurement (END set):** total duration; the end of
  the last above-threshold speech; the trailing portion after it
  (file end minus that point), characterised by its RMS relative
  to the whole file's speech level.
- **Delivery measures (extension):** the 2026-12-21 method —
  autocorrelation pitch track, 64 ms frames / 10 ms hop, voiced
  frames only (frame RMS ≥ 0.015, normalised autocorrelation peak
  ≥ 0.4), f0 accepted 60–400 Hz, parabolic interpolation.
  Reported: duration, median pitch, pitch span p10–p90
  (semitones), pitch std, mean loudness (whole-file RMS).
- **Frame quantisation:** the engine emits audio in 0.08 s frames;
  every duration below is a multiple of 0.08 s. A one-step
  duration difference (0.08 s) is one frame, not a trend.

## Inventory — the exact texts

### MID set (joint after "valley")
Base: "The train came through the valley and the whole town heard
it coming."
- plain: "The train came through the valley and the whole town heard it coming."
- comma: "The train came through the valley, and the whole town heard it coming."
- dots3: "The train came through the valley... and the whole town heard it coming."
- dots6: "The train came through the valley...... and the whole town heard it coming."
- dots9: "The train came through the valley......... and the whole town heard it coming."
- dash: "The train came through the valley — and the whole town heard it coming."
- break: "The train came through the valley. And the whole town heard it coming."

### END set (joint at the end)
Base: "Somewhere out on the lake, the last light was going down."
- stop: "Somewhere out on the lake, the last light was going down."
- dots3: "Somewhere out on the lake, the last light was going down..."
- dots6: "Somewhere out on the lake, the last light was going down......"
- dots9: "Somewhere out on the lake, the last light was going down........."
- exclaim: "Somewhere out on the lake, the last light was going down!"
- dash: "Somewhere out on the lake, the last light was going down —"

42 renders in all: 3 voices × (7 MID + 6 END), plus one MID-plain
control re-render per voice.

## DOTS FINDINGS

### Mid-sentence: the gap the dots create (seconds, energy measure)

| variant | Harper | Preston | William |
|---|---|---|---|
| plain | 0.09 (control 0.08) | 0.07 (control 0.06) | 0.05 (control 0.06) |
| comma | 0.33 | 0.48 | 0.49 |
| **dots3** | **0.36** | **0.51** | **0.50** |
| **dots6** | **0.37** | **0.51** | **0.50** |
| **dots9** | **0.36** | **0.51** | **0.51** |
| dash | 0.08 | 0.06 | 0.05 |
| break | 0.50 | 0.65 | 0.67 |

Whole-file durations (s) move with the gap: Harper plain/dash
3.52, comma/dots 3.84, break 4.08; Preston plain/dash 3.68,
comma/dots/break 4.00; William plain/dash 3.52, comma 3.92,
dots 4.00, break 4.08.

**What the dots buy, plainly:**

- **Dots create a real, measurable pause where almost none
  exists.** Against the plain joint (0.05–0.09 s — just the
  natural seam between the words), a dot series opens the gap to
  ~0.36 s (Harper) or ~0.51 s (Preston, William): **+0.27 s for
  Harper, +0.44–0.45 s for Preston and William.**
- **The price is paid in full by three dots. Six and nine dots
  buy nothing more.** In all three voices the gap at 3, 6 and 9
  dots is the same within ±0.01 s — a hard plateau, not a slope.
  As a written instrument, "..." is a single fixed-size pause;
  writing more dots does not write more space.
- **A comma buys essentially the same pause as the dots** —
  within 0.03 s of the dots figure in every voice (Harper 0.33
  vs 0.36; Preston 0.48 vs 0.51; William 0.49 vs 0.50). At this
  joint, comma and ellipsis are the same size of beat; they
  differ in delivery colour (below), not in length.
- **The full-stop sentence break is the biggest pause of all** —
  0.50 / 0.65 / 0.67 s, roughly 0.14–0.16 s more than the dots.
- **The em dash buys nothing mid-sentence.** Its gap (0.05–0.08 s)
  and its total duration are the plain sentence's, in all three
  voices: at this joint Phonon treats " — " as if it weren't
  there.

### End of sentence: does the recording trail on with silence?

| variant | Harper dur / trail | Preston dur / trail | William dur / trail |
|---|---|---|---|
| stop | 3.36 / 0.54 s | 3.60 / 0.75 s | 3.52 / 0.70 s |
| dots3 | 3.44 / 0.61 s | 3.60 / 0.75 s | 3.52 / 0.70 s |
| dots6 | 3.44 / 0.61 s | 3.60 / 0.75 s | 3.52 / 0.69 s |
| dots9 | 3.36 / 0.54 s | 3.60 / 0.75 s | 3.52 / 0.70 s |
| exclaim | 3.44 / 0.57 s | 3.60 / 0.78 s | 3.52 / 0.67 s |
| dash | 3.44 / 0.61 s | 3.60 / 0.75 s | 3.52 / 0.70 s |

("Trail" = file end minus the end of the last above-threshold
speech. The last spoken word "down" ends at the same point,
±0.05 s, in every variant of a voice.)

Character of the trail, identical in kind across all variants of
a voice: **near-silence / fade residue** — Harper −37 to −38 dB
relative to speech level; Preston and William −29 to −32 dB
(very quiet audible residue, breath/fade-like). It is never true
digital silence, and it is not speech.

**The answer to Ben's question is no — with a useful twist:**

- **End-of-sentence dots do not add trailing silence.** The
  trail after the last word is already there, at full size, with
  a plain full stop. It does not grow from 3 to 6 to 9 dots
  (Harper's dots3/dots6 trail reads 0.61 s against the stop's
  0.54 s, but dots9 falls back to 0.54 s — a non-monotonic
  one-frame wobble, i.e. the 0.08 s frame quantum, not an
  effect). Preston and William show no movement at all: same
  duration, same last-word end, same trail, every variant.
- **The trail is a constant of the render, not something the
  punctuation writes.** Every recording on this path ends with
  ~0.5–0.75 s of fade residue after the last word, whatever the
  final punctuation is. A writer who ends a line with dots is
  not buying the listener any extra silence at the end of the
  line — the engine was already leaving that much room, and it
  leaves the same room after a full stop.
- What end punctuation *does* change is the delivery of the
  final words themselves (next section) — not the tail.

## EXTENSION — punctuation priced, delivery read, voices compared

### Punctuation at the MID joint (delivery measures)

Median pitch (Hz) / pitch span (st) / mean loudness (RMS):

| variant | Harper | Preston | William |
|---|---|---|---|
| plain | 184 / 7.6 / 0.061 | 101 / 9.4 / 0.060 | 117 / 11.1 / 0.092 (control 121 / 10.7 / 0.091) |
| comma | 193 / 8.4 / 0.061 | 121 / 9.6 / 0.062 | 124 / 8.1 / 0.089 |
| dots3 | 196 / 8.3 / 0.061 | 116 / 8.9 / 0.061 | 119 / 9.9 / 0.087 |
| dots6 | 196 / 8.3 / 0.061 | 115 / 8.9 / 0.061 | 119 / 9.9 / 0.087 |
| dots9 | 194 / 8.2 / 0.061 | 117 / 8.9 / 0.061 | 120 / 9.4 / 0.088 |
| dash | 184 / 7.7 / 0.061 | 101 / 9.5 / 0.061 | 123 / 11.5 / 0.092 |
| break | 202 / 8.2 / 0.062 | 120 / 9.2 / 0.060 | 113 / 10.5 / 0.085 |

- **The pause variants restart the sentence higher.** In Harper
  and Preston, every variant that opens a real gap (comma, dots,
  break) also lifts the whole sentence's median pitch against
  plain/dash: Harper 184 → 193–202 Hz (+0.9 to +1.6 semitones),
  Preston 101 → 115–121 Hz (+2.3 to +3.1 semitones). The voice
  comes back from the beat at a higher pitch and stays there —
  the pause is heard in the pitch of what follows, not only in
  the silence. (Preston's break in the 2026-12-21 experiment
  showed the same family of behaviour: weight through timing and
  range.)
- **William does not show the restart lift.** His medians across
  variants (113–124 Hz) straddle his own control-pair spread
  (117–121 Hz): no consistent direction. Either the clone voice
  doesn't restart higher, or the effect is smaller than his
  render-to-render pitch wander. Stated as measured; not
  resolved either way by this run.
- **Loudness is flat at the MID joint** — within ±2% across all
  variants and voices. The pause costs no volume.
- **Dots 3/6/9 are indistinguishable in delivery too** — same
  median (±2 Hz), same span, same loudness. The plateau is in
  the performance, not just the gap.

### Punctuation at the END joint (delivery measures)

Median pitch (Hz) / pitch span (st) / mean loudness (RMS):

| variant | Harper | Preston | William |
|---|---|---|---|
| stop | 177 / 9.0 / 0.079 | 95 / 14.0 / 0.081 | 102 / 13.2 / 0.090 |
| dots3 | 171 / 9.5 / 0.077 | 95 / 13.8 / 0.081 | 100 / 13.0 / 0.090 |
| dots6 | 174 / 9.2 / 0.077 | 94 / 13.8 / 0.081 | 106 / 12.7 / 0.092 |
| dots9 | 177 / 9.0 / 0.079 | 95 / 13.8 / 0.081 | 105 / 12.7 / 0.091 |
| exclaim | 173 / 9.1 / 0.084 | 98 / 13.5 / 0.087 | 118 / 13.4 / 0.097 |
| dash | 171 / 9.5 / 0.077 | 95 / 13.8 / 0.081 | 102 / 12.8 / 0.091 |

- **Exclamation is a loudness mark at the end of a sentence.**
  It raises mean loudness ~7–8% in all three voices (Harper
  0.079 → 0.084; Preston 0.081 → 0.087; William 0.090 → 0.097)
  — consistent with the 2026-12-21 finding that exclamation
  widens range more than it lifts pitch. Median pitch barely
  moves for Harper (−0.4 st) and Preston (+0.6 st); William's
  reads +2.7 st, above his MID control spread, but it is a
  single render per cell — recorded as measured, held lightly.
- **End dots and the end dash change the delivery hardly at
  all** — medians within ~0.4 semitone of the full stop's, spans
  and loudness within noise, in every voice. At the end of a
  sentence, "..." and " —" are delivery-neutral: the voice
  closes the line the way a full stop closes it.

### Voice variation — same punctuation, three voices

- **The voices agree on the shape of every effect and differ on
  its size.** The dots plateau at 3 in all three; comma ≈ dots
  in all three; dash = null mid-sentence in all three; break is
  the largest pause in all three; end dots buy no trail in all
  three. The instrument's *logic* is voice-independent.
- **The price of a beat is voice-dependent.** The same "..."
  buys +0.27 s from Harper and +0.44–0.45 s from Preston and
  William; the same break buys 0.50 s from Harper and 0.65–0.67 s
  from the other two. A writer pricing a pause has to price it
  per voice — there is no universal dot.
- **Baseline seams differ too:** the plain joint's natural gap
  is 0.09 s (Harper), 0.07 s (Preston), 0.05 s (William), and
  the fixed end-of-render trail is 0.54 s (Harper), 0.75 s
  (Preston), 0.70 s (William).
- **The restart-pitch lift after a pause is a Harper/Preston
  behaviour, not (measurably) a William one** — the one clear
  point of disagreement between the voices.
- **William's clone rendered cleanly on the bench harness** and
  behaves like a first-class voice in every measure above. His
  one distinction is a wider render-to-render pitch wander
  (~0.5 semitone between identical control renders, against
  ~0.1 for Harper/Preston), so small pitch effects in his
  renders need bigger differences to be believed.

## Full measurement table (all 42 renders)

Duration (s) / median pitch (Hz) / span p10–p90 (st) / pitch
std (st) / mean loudness (RMS) / voiced frames:

| file | dur | med | span | std | loud | vf |
|---|---|---|---|---|---|---|
| harper_mid_plain.wav | 3.52 | 184.1 | 7.64 | 3.10 | 0.0611 | 209 |
| harper_mid_plain-control2.wav | 3.52 | 183.7 | 7.69 | 3.05 | 0.0612 | 210 |
| harper_mid_comma.wav | 3.84 | 193.0 | 8.37 | 3.21 | 0.0606 | 229 |
| harper_mid_dots3.wav | 3.84 | 195.9 | 8.25 | 3.51 | 0.0615 | 220 |
| harper_mid_dots6.wav | 3.84 | 196.0 | 8.31 | 3.12 | 0.0613 | 217 |
| harper_mid_dots9.wav | 3.84 | 193.8 | 8.22 | 3.10 | 0.0614 | 223 |
| harper_mid_dash.wav | 3.52 | 183.7 | 7.69 | 3.05 | 0.0612 | 210 |
| harper_mid_break.wav | 4.08 | 201.7 | 8.19 | 2.94 | 0.0625 | 208 |
| harper_end_stop.wav | 3.36 | 177.2 | 9.02 | 4.47 | 0.0787 | 202 |
| harper_end_dots3.wav | 3.44 | 171.3 | 9.49 | 4.65 | 0.0775 | 206 |
| harper_end_dots6.wav | 3.44 | 173.6 | 9.21 | 3.89 | 0.0775 | 203 |
| harper_end_dots9.wav | 3.36 | 177.2 | 9.02 | 4.47 | 0.0787 | 202 |
| harper_end_exclaim.wav | 3.44 | 172.7 | 9.10 | 3.46 | 0.0840 | 219 |
| harper_end_dash.wav | 3.44 | 171.3 | 9.49 | 4.65 | 0.0775 | 206 |
| preston_mid_plain.wav | 3.68 | 100.7 | 9.40 | 3.87 | 0.0605 | 193 |
| preston_mid_plain-control2.wav | 3.68 | 100.7 | 9.58 | 3.88 | 0.0610 | 197 |
| preston_mid_comma.wav | 4.00 | 120.5 | 9.62 | 3.89 | 0.0619 | 173 |
| preston_mid_dots3.wav | 4.00 | 116.0 | 8.93 | 3.67 | 0.0608 | 177 |
| preston_mid_dots6.wav | 4.00 | 115.3 | 8.93 | 3.78 | 0.0608 | 178 |
| preston_mid_dots9.wav | 4.00 | 117.1 | 8.95 | 3.67 | 0.0608 | 178 |
| preston_mid_dash.wav | 3.68 | 100.5 | 9.46 | 3.89 | 0.0608 | 200 |
| preston_mid_break.wav | 4.00 | 120.5 | 9.24 | 3.44 | 0.0599 | 173 |
| preston_end_stop.wav | 3.60 | 94.6 | 13.95 | 4.66 | 0.0813 | 166 |
| preston_end_dots3.wav | 3.60 | 94.6 | 13.75 | 4.66 | 0.0813 | 167 |
| preston_end_dots6.wav | 3.60 | 94.0 | 13.43 | 4.65 | 0.0812 | 167 |
| preston_end_dots9.wav | 3.60 | 94.6 | 13.75 | 4.66 | 0.0813 | 167 |
| preston_end_exclaim.wav | 3.60 | 97.7 | 13.53 | 5.51 | 0.0871 | 176 |
| preston_end_dash.wav | 3.60 | 94.6 | 13.75 | 4.66 | 0.0813 | 167 |
| william_mid_plain.wav | 3.52 | 117.3 | 11.05 | 4.06 | 0.0916 | 225 |
| william_mid_plain-control2.wav | 3.52 | 120.7 | 10.70 | 3.91 | 0.0910 | 227 |
| william_mid_comma.wav | 3.92 | 123.8 | 8.08 | 3.54 | 0.0891 | 219 |
| william_mid_dots3.wav | 4.00 | 118.7 | 9.87 | 3.61 | 0.0872 | 217 |
| william_mid_dots6.wav | 4.00 | 118.8 | 9.93 | 3.80 | 0.0870 | 211 |
| william_mid_dots9.wav | 4.00 | 120.2 | 9.35 | 3.74 | 0.0875 | 219 |
| william_mid_dash.wav | 3.52 | 122.6 | 11.45 | 4.07 | 0.0916 | 231 |
| william_mid_break.wav | 4.08 | 113.4 | 10.51 | 3.98 | 0.0852 | 211 |
| william_end_stop.wav | 3.52 | 101.5 | 13.19 | 4.77 | 0.0899 | 195 |
| william_end_dots3.wav | 3.52 | 100.2 | 12.99 | 4.70 | 0.0897 | 197 |
| william_end_dots6.wav | 3.52 | 105.8 | 12.73 | 4.86 | 0.0917 | 199 |
| william_end_dots9.wav | 3.52 | 104.7 | 12.74 | 4.91 | 0.0911 | 196 |
| william_end_exclaim.wav | 3.52 | 118.2 | 13.37 | 4.93 | 0.0970 | 198 |
| william_end_dash.wav | 3.52 | 102.3 | 12.80 | 4.59 | 0.0912 | 196 |

## Plain summary

- **A series of dots mid-sentence is a real pause with a fixed
  price:** ~0.36 s of gap in Harper, ~0.51 s in Preston and
  William, against a ~0.05–0.09 s natural seam — and the price
  is fully paid at three dots. Six and nine dots are the same
  pause wearing more ink. A comma buys the same length of beat;
  a full-stop break buys more (~0.5–0.67 s); an em dash buys
  nothing at all.
- **Dots at the end of a sentence buy no trailing silence.** The
  recording already ends with a fixed ~0.5–0.75 s of quiet fade
  residue after the last word, full stop included, and the dots
  neither lengthen nor deepen it. The space a line trails into
  is the engine's constant, not the writer's purchase.
- **The pause is also a pitch event** (Harper, Preston): after
  a comma/dots/break beat the voice restarts measurably higher
  and stays higher. William's clone doesn't show it above his
  own pitch wander.
- **Exclamation at the end is loudness, not lift** (+7–8% mean
  loudness, all voices; median pitch essentially unmoved except
  a single-render +2.7 st reading for William, held lightly) —
  the 2026-12-21 result again, at a new joint.
- **For the writer's hand, the priced instrument now reads:**
  nothing (plain) ≈ em dash < comma ≈ dots (one fixed beat,
  voice-priced) < full-stop break. And at line end: the final
  punctuation colours the last words; the silence after them is
  already there and is not for sale.

## Limits, stated plainly

- One sentence per set, one joint per set, one render per cell
  (plus the plain controls). Sentence-specific behaviour is
  possible; the 2026-12-21 experiment's four sentences suggest
  the family of effects is stable, but this run prices these
  two sentences.
- The gap measure is energy segmentation at ±~0.02 s; whisper's
  word timestamps could not resolve the gap at all (contiguous
  tiling, boundaries offset from the envelope) and are not
  evidence here.
- Durations are quantised to the engine's 0.08 s frame; a
  one-step difference is one frame.
- William's pitch measures carry a ~0.5-semitone noise floor
  (his control pair); his median-pitch differences smaller than
  that are not findings.
