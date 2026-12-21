# Phonon punctuation experiment — measurements

Run 2026-12-21, Step 1 of the sweep Ben approved the same day
("Run the sweep in that order — experiment, encoding build,
presenters paper").

## The question

Does Phonon — the station's on-device voice engine — change its
delivery when ONLY the punctuation and sentence breaks of the text
change? Same voice, same words, no speed changes. If the delivery
moves, the Writer's punctuation is a performance instrument on the
station's own engine, not just on the cloud engines tested earlier
today.

## Method

- **Render path (the proven one):** `phonon-assets/proof/proof`,
  the x86-64 host harness built for the 6.0 route proof — the same
  path that rendered `ear-test-2026-12-19/phonon.wav`. It loads the
  pinned xn-ptts runtime (`phonon-assets/bench/libptts_ffi.so`)
  through the station's own shim, registers one voice file, speaks
  the text whole, and writes 24 kHz mono WAV. No emulator, no phone.
- **Checkpoint and voices:** the shipping self-contained assets
  (`apk/selfcontained-assets/`) — the same checkpoint and voice
  files that ride inside the APK. Harper =
  `voices/4SZHfMpw-p46Ywgs.safetensors` (the floor/default voice);
  Preston = `voices/qIxlZ7Ei8KvWlyQH.safetensors` (Ben's current
  host pick). No substitutions were needed; both voices identified
  in `PhononVoices.java` and rendered.
- **Material:** 4 base sentences × 3 shapings (neutral + two shaped)
  × 2 voices = 24 renders, plus 2 control re-renders of the neutral
  welcome line (one per voice) to establish the noise floor. The
  words are byte-for-byte the same set across each sentence's three
  shapings — verified programmatically (strip punctuation, compare
  token sequences). Only punctuation, sentence breaks, ellipses and
  exclamation marks differ. No speed parameter exists on this path
  and none was simulated.
- **Measurement:** each WAV decoded to mono 16 kHz (ffmpeg);
  autocorrelation pitch track, 64 ms frames / 10 ms hop, voiced
  frames only (frame RMS ≥ 0.015 and normalised autocorrelation
  peak ≥ 0.4), f0 accepted 60–400 Hz, parabolic interpolation.
  Reported per file: duration, median pitch, p10–p90 pitch span in
  semitones, pitch standard deviation in semitones, mean loudness
  (whole-file RMS) — the same measures reported for the Placid Dock
  samples earlier today, so the numbers compare.

## Inventory — the exact texts

### welcome (warm welcome)
- neutral: "Good evening and welcome to the station. We are glad you are here with us tonight."
- warm: "Good evening, and welcome to the station! We are glad you are here with us tonight!"
- reflective: "Good evening... and welcome to the station. We are glad you are here... with us... tonight."

### discovery (curious discovery)
- neutral: "Scientists have discovered something extraordinary beneath the Antarctic ice, and it changes what we thought we knew."
- excited: "Scientists have discovered something extraordinary beneath the Antarctic ice! And it changes what we thought we knew!"
- hushed: "Scientists have discovered something extraordinary... beneath the Antarctic ice. And it changes... what we thought we knew."

### news (serious news)
- neutral: "The bridge at Sicamous has been closed tonight after inspectors found a crack in the main support."
- urgent: "The bridge at Sicamous has been closed tonight! After inspectors found a crack in the main support!"
- grave: "The bridge at Sicamous... has been closed tonight. After inspectors found a crack... in the main support."

### night (night reflective)
- neutral: "It is past midnight and the lake is calm, and somewhere a train is crossing the dark valley."
- reflective: "It is past midnight... and the lake is calm. And somewhere... a train is crossing the dark valley."
- flowing: "It is past midnight and the lake is calm and somewhere a train is crossing the dark valley."

## Measurements

| file | duration (s) | median pitch (Hz) | pitch span p10–p90 (st) | pitch std (st) | mean loudness (RMS) | voiced frames |
|---|---|---|---|---|---|---|
| harper_welcome_neutral.wav | 4.72 | 187.6 | 4.82 | 2.02 | 0.0693 | 275 |
| harper_welcome_warm.wav | 4.96 | 192.8 | 8.87 | 3.33 | 0.0721 | 329 |
| harper_welcome_reflective.wav | 6.32 | 181.6 | 6.56 | 2.91 | 0.0596 | 300 |
| harper_discovery_neutral.wav | 6.16 | 202.8 | 5.89 | 2.50 | 0.0721 | 376 |
| harper_discovery_excited.wav | 6.32 | 201.9 | 5.90 | 2.68 | 0.0719 | 371 |
| harper_discovery_hushed.wav | 7.44 | 191.0 | 7.23 | 3.37 | 0.0568 | 355 |
| harper_news_neutral.wav | 5.20 | 183.5 | 4.93 | 2.23 | 0.0647 | 321 |
| harper_news_urgent.wav | 5.52 | 190.4 | 6.02 | 2.90 | 0.0633 | 306 |
| harper_news_grave.wav | 6.24 | 187.9 | 6.43 | 2.98 | 0.0567 | 284 |
| harper_night_neutral.wav | 5.60 | 181.3 | 6.97 | 2.81 | 0.0655 | 341 |
| harper_night_reflective.wav | 6.72 | 186.2 | 7.24 | 3.93 | 0.0585 | 317 |
| harper_night_flowing.wav | 5.52 | 182.5 | 6.29 | 2.67 | 0.0673 | 357 |
| harper_welcome_neutral-control2.wav | 4.72 | 187.5 | 4.79 | 2.01 | 0.0687 | 276 |
| preston_welcome_neutral.wav | 4.88 | 111.3 | 9.19 | 3.66 | 0.0883 | 272 |
| preston_welcome_warm.wav | 5.20 | 109.4 | 9.63 | 4.46 | 0.0891 | 287 |
| preston_welcome_reflective.wav | 6.08 | 99.5 | 7.65 | 3.66 | 0.0659 | 270 |
| preston_discovery_neutral.wav | 6.32 | 119.8 | 10.28 | 4.27 | 0.0741 | 331 |
| preston_discovery_excited.wav | 6.48 | 123.9 | 10.55 | 4.36 | 0.0776 | 347 |
| preston_discovery_hushed.wav | 7.52 | 105.4 | 11.40 | 4.38 | 0.0634 | 293 |
| preston_news_neutral.wav | 5.60 | 102.4 | 9.30 | 3.63 | 0.0656 | 291 |
| preston_news_urgent.wav | 6.08 | 105.4 | 11.47 | 4.50 | 0.0657 | 263 |
| preston_news_grave.wav | 6.88 | 101.3 | 11.73 | 4.89 | 0.0601 | 268 |
| preston_night_neutral.wav | 5.76 | 102.5 | 7.12 | 3.40 | 0.0597 | 291 |
| preston_night_reflective.wav | 6.80 | 98.6 | 8.76 | 3.73 | 0.0499 | 232 |
| preston_night_flowing.wav | 5.52 | 101.5 | 6.37 | 3.15 | 0.0626 | 309 |
| preston_welcome_neutral-control2.wav | 4.88 | 111.7 | 9.10 | 3.49 | 0.0879 | 268 |

## Noise floor (controls)

The same neutral welcome text rendered twice, per voice:

- Harper: median pitch 187.6 → 187.5 Hz (−0.01 st), span 4.82 →
  4.79 st, duration identical, loudness −0.9%.
- Preston: median pitch 111.3 → 111.7 Hz (+0.06 st), span 9.19 →
  9.10 st, duration identical, loudness −0.5%.

The engine is effectively deterministic for identical text on this
path: the noise floor is ~0.1 semitone of median pitch and ~1% of
loudness. Every difference reported below is far above it unless
called out as a null.

## What moved — deltas against each sentence's neutral

### Harper
- welcome / warm: pitch span +4.05 st (4.82 → 8.87), pitch std
  +1.31 st, median +0.47 st, duration +5%, loudness +4%. The single
  biggest range movement in the experiment: exclamation and the
  comma made her delivery much more animated without much median
  lift.
- welcome / reflective: duration +34%, loudness −14%, median
  −0.56 st, span +1.74 st. Slower, quieter, lower.
- discovery / excited: NOTHING moved. Median −0.08 st, span
  +0.01 st, duration +3%, loudness −0%. A plain null — exclamation
  marks alone did not excite this sentence in this voice.
- discovery / hushed: median −1.04 st, duration +21%, loudness
  −21%, span +1.34 st. A clear downward settling: lower, slower,
  quieter.
- news / urgent: median +0.64 st, span +1.09 st, duration +6%.
  Modest but real.
- news / grave: duration +20%, loudness −12%, span +1.50 st,
  median +0.41 st. Weight through pauses, not pitch drop.
- night / reflective: duration +20%, loudness −11%, pitch std
  +1.12 st, median +0.46 st. Timing and variation, mostly.
- night / flowing: nothing meaningful (median +0.11 st, span
  −0.68 st, duration −1%). Removing all internal punctuation
  changed almost nothing.

### Preston
- welcome / warm: pitch std +0.80 st, span +0.44 st, median
  −0.30 st, duration +7%, loudness +1%. Small — a little more
  pitch movement, no lift.
- welcome / reflective: median −1.94 st, loudness −25%, duration
  +25%, span −1.54 st. The biggest single median move in the
  experiment: lower, narrower, quieter, slower.
- discovery / excited: median +0.58 st, span +0.27 st, duration
  +3%, loudness +5%. Small but real — some lift, unlike Harper's
  null on the same shaping.
- discovery / hushed: median −2.22 st, duration +19%, loudness
  −14%, span +1.12 st. The largest downward median move measured.
- news / urgent: span +2.17 st, median +0.50 st, duration +9%,
  loudness flat. Range, not volume.
- news / grave: span +2.43 st, pitch std +1.26 st, duration +23%,
  loudness −8%, median −0.19 st. Range and timing; the median
  stayed home.
- night / reflective: duration +18%, loudness −16%, span
  +1.64 st, median −0.67 st. Clear settling.
- night / flowing: nothing meaningful (median −0.17 st, duration
  −4%). Same null as Harper.

## Plain summary

Phonon answers punctuation — but its strongest answer is **rhythm
and weight, not pitch lift**.

- **Pauses are the reliable lever.** Every ellipses/break-heavy
  shaping lengthened its sentence by 18–34% in both voices, and
  most also dropped loudness 8–25%. The script literally gives the
  line its beats, exactly as Gradium's article describes.
- **Downward delivery is easy to reach.** Reflective and hushed
  shapings lowered median pitch by 1–2.2 semitones (Preston) and
  ~1 semitone (Harper's hushed), with quieter, slower delivery —
  a settled, grave, intimate register is there for the writing.
- **Upward excitement is the weak direction.** Exclamation marks
  widened pitch *range* in several cases (Harper's warm welcome
  span +4.05 st; Preston's urgent and grave news spans +2.2 and
  +2.4 st) but barely lifted median pitch anywhere (best case
  +0.64 st), and in one case — Harper's excited discovery line —
  did nothing at all. Compare the Muse TTS engine measured
  earlier today, where punctuation **plus pace** moved the Placid
  Dock median ~3.1 semitones sad→excited: Phonon, punctuation
  alone, does not climb like that. What it does instead is move
  around its centre more.
- **Two honest nulls:** exclamation on Harper's discovery line,
  and removing punctuation entirely (flowing) in both voices —
  shaping did nothing there, and the numbers say so.
- **Voice character differs.** Preston (lower, wider-ranging)
  showed the larger median moves; Harper's movement concentrated
  in pitch range and timing. The same shaping does not buy the
  same performance from every voice — casting and shaping will
  have to be learned per voice, by measurement, exactly as the
  presenters paper proposes.

Net: the delivery claim the presenters design needs — *the Writer
can steer how a line lands using only the writing* — stands on
Phonon for pace, pause, weight, loudness and downward register,
and stands only weakly for lifted, excited pitch. A presenter who
must sound excited will need the words themselves to carry the
energy; a presenter who must sound grave, hushed or reflective
can be taken there by punctuation alone.
