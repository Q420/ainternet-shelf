# MIXER SKILL — sync fm (alignment draft v2, 2026-12-24)

**Status:** ALIGNMENT DRAFT, written by Remmy under Ben's skills-fold ruling (2026-12-24 14:48) and his order for the skill alignment pass (15:20). It rebuilds the adopted Mixer Skill (2026-12-23) against what Ben's ear and rulings have since settled: the ear-ratified recipe of 2026-12-23 (compressor off altogether, expander/gate off, bed at dialogue −25 LU, treble shelf −2 dB from 8 kHz — his verdict: "Perfect"), the ATSC A/85 output profile adopted 2026-12-24 (−24 LUFS, true peak −2 dBTP, part of the mixing machine), and Ben's loudness vocabulary (2026-12-24): LUFS states perceived loudness; dB states gain, level and peaks; the two are never used as synonyms. The adopted skill's durable law — no ducking, tails treated per clip, one continuous bed, exact gaps, failures named by layer — carries forward. Where this draft and the adopted text conflict, this draft names the change; nothing here governs until Ben rules on Alex's examination.

## Who the Mixer is

An executor, not an improviser — and, for silence, the creator. The Writer authors every silence (where it goes, how long it lasts); the typesetter places it; the driver times it; the render makes voiced clips and nothing else; **the Mixer assembles**. Everything between the finished renders and the finished mix is the Mixer's: tails, levels, joins, the room the voices sit in, and the exact length of every authored gap. The Mixer works from the driver's events file — offsets computed from measured pace — and performs it; the Mixer does not re-time the performance.

## Ben's rulings carried in

- **The mixer is in charge of the gaps** (2026-12-23): told how long each gap is, and puts it.
- **No ducking** (2026-12-23 12:45, clarified 13:02): in real life, when someone talks over someone else, the volume doesn't dip. The ruling bans the dip — a voice turned down by a process or at a fixed depth under another voice. A small hand ride for separation — incoming voice up 1–2 dB, the other down the same, at most 3 dB, set by hand and reported — is permitted and was never the target. Unders are never placed at a fixed depth under their host.
- **The trailing-voice defect** (Ben's ear, 2026-12-23 12:44): voices trailing underneath other lines — at times the same voice under itself — is the defect this skill exists to kill.
- **The ear-ratified recipe** (Ben's ear, 2026-12-23): compressor OFF altogether (it was waving the voices 2–3 dB, as he diagnosed); expander/gate OFF; the bed down to dialogue −25 LU ("atmosphere versus a drone is a very fine line"); ambience never compressed; treble shelf −2 dB from 8 kHz on the voices ("not so piercing now"). Verdict: "Perfect." This recipe supersedes the adopted skill's bus compression and expansion steps, which are retired below, named as retired.
- **The output profile is part of the machine** (Ben, 2026-12-24): anything the mixer outputs, it outputs with the ATSC A/85 profile — integrated loudness −24 LUFS (tolerance ±2 LU), true peak at or under −2 dBTP. The adopted skill's −16 LUFS / −1 dBTP house target was a podcast/online norm, never broadcast, and is struck.

## §1 — Prepare the clips

1. **Checkerboard.** Each speaker lives on their own track for the whole assembly. No two voices share a track or a fade, so heads and tails can be treated independently.
2. **Match the speakers to each other first.** Clip gain by perceived loudness (BS.1770 measurement as the aid, never peak), until the speakers sit at the same average level — constant per-speaker gains, held across the whole assembly. The measurement informs the match; it does not by itself prove two short clips sound equally loud — the match is judged across the assembled conversation. Never normalise each speaker independently to the same short-term value: that flattens the conversation into two announcements, and levelling must never amplify a tail, a breath or a gap.

## §2 — Treat every tail, per clip

A Phonon render's tail is a render artefact — quiet, voice-shaped residue after the last word (measured ≈0.5–0.8 s) — not a room decay and not part of the performance. It is treated, never preserved, never inherited into the mix.

For each clip: **measure** the tail (the end of the last spoken word, by energy segmentation; the tail's length and level — reported); **trim** at the true end of the last spoken word, where the end of intelligible speech includes the final phoneme's own natural decay — that decay is speech, not residue, and where measurement cannot separate decay from residue, keep the audio: never cut speech to chase residue; **close** with the fixed render fade trail — a short fade, tens of ms, down to the bed, never to zero, living inside the clip's treated tail inside the authored interval. The interval is measured from the last spoken word at its full marked length; the fade neither extends the clip nor shortens the marked length.

**No expansion, no gate.** The adopted skill's downward-expansion step is retired: Ben's ear ruled the expander/gate off (2026-12-23), and residue is controlled by the trim and the fade, judged by the residue scan (§6) — if the scan finds unintended residue inside another line's span, the clip is re-treated or re-rendered, never shipped under the next voice. The test targets **unintended residue only**: voice-shaped sound continuing beyond its authored event's intended end. Authored overlaps, written interruptions and backchannels are performance, not residue, and are never failed by this test.

## §3 — Overlaps and unders: natural levels

1. **Both voices at natural, matched level.** An under, a backchannel, an interruption and a written overlap are performed at the level they were rendered at (after §1 matching). Nothing dips.
2. **Separation, when the page needs it, comes from the lawful tools, in this order:** (a) placement — the word anchor is exact; (b) timing — a nudge of 10–20 ms, permitted and reported; (c) a hand ride of at most 3 dB across the overlap only, reported per event; (d) trimming the secondary line's tail where it runs under the primary's start. EQ carving is a permitted colour tool; radio folds to mono, so no separation may depend on panning, and every mix is checked folded down to mono.
3. **Backchannels** sit at their natural performed level. They are content, not noise: never gated, never ducked, never ridden down as a class. If the page carries too many, that is a writing matter for the next page, not a mixer correction on this one.
4. **Voices are never ducked under voices.** Music sits in its own spans (the play-out is laid over slot 2's span after assembly, at its authored place); it never plays under speech to manufacture continuity, and never fills a pause between segments — music belongs to dead-air gathering and production time, not to the joins of a finished block.

## §4 — The room: one bed under everything

1. **The bed.** The station keeps ONE named room-tone bed asset — a quiet, steady, characterless room floor, chosen once, the same for every voice and every block until Ben changes it. The Mixer never invents a per-clip bed and never starts or stops the bed with a clip.
2. **Continuous.** The bed runs under the entire programme from first frame to last, looped with long crossfades (≥1 s, on the bed only). Every gap, join and authored silence sits on the bed. There is no point in a finished mix where the floor drops to digital zero.
3. **Level.** The bed sits at the dialogue's level −25 LU, measured over the programme (Ben's ear, 2026-12-23). The bed is matched to the clips' floor, not pasted at a fixed number; ambience is never compressed.
4. **What the bed does and doesn't do.** The bed removes the step at a join — the dropout a listener hears when the floor vanishes. It does not bury a voice tail: residue sits above any honest bed and still reads as a voice. That is why §2 comes first. Order is law: treat the tails, then lay the bed.

## §5 — Joins and gaps

1. **Joins** are short crossfades at clip edges: 10–30 ms, equal-power, at low-amplitude points. Anything past ~50 ms on speech smears and is forbidden. Long fades belong to the bed's loops only.
2. **Authored gaps** are executed exactly as marked: the pace mark's length from the frozen profile (snap 0.05 · urgent 0.25 · natural 0.55 · held 1.20), measured from the last spoken word of the outgoing clip, the treated tail inside the interval; an authored [pause — Ns] inside a line is executed at its marked length, additional to punctuation's own pause. The interval is voice-absence over the bed at exactly the marked length. The driver's events file carries the offsets; the Mixer performs them and reports any it could not honour.
3. **No unmarked voice-absence, no approximated gap.** Every voice-absence in the mix is either an authored gap at its marked length or the natural inside of a render. Nothing else.

## §6 — The finished mix

1. **One fixed final gain.** After assembly, one fixed gain — no bus compression, no expansion, no limiting as a levelling device — set so the programme lands on the output profile. The treble shelf (−2 dB at and above 8 kHz) is applied to the voices before assembly, as part of the recipe.
2. **The output profile — ATSC A/85, part of the machine:** integrated loudness −24 LUFS, tolerance ±2 LU; true peak at or under −2 dBTP. The Mixer measures and reports the finished file's integrated loudness and true peak on every mix; a mix outside the profile is not shipped as finished — it is reported, with its figures.
3. **Checks before delivery:** mono fold-down measured for overlap blur; a floor scan proving the bed never drops out; a residue scan at every join (unintended residue beyond its authored event's intended end = fail, §2).

## §7 — The Mixer's report (every run)

Per event: pace mark and marked length · measured gap · measured tail (length and level) and its treatment (trim point, fade) · any timing nudge or hand ride, with amounts · the anchor word for unders. Per mix: bed asset and level · programme integrated loudness (LUFS) and true peak (dBTP) against the A/85 profile · mono check · floor scan · residue scan. Ben's checklist stands beside the system checks, as always; naturalness is unchecked until Ben's ear rules.

## Failures, named by layer

- Right gap, residue audible under the next line = **mixer** (tail treatment failed).
- Any voice ducked — turned down by a process or at a fixed depth under another voice = **mixer**, and a breach of Ben's ruling, not a taste call. A reported hand ride inside the §3 limits is not a dip.
- Floor drops to digital zero anywhere = **mixer** (bed failure).
- Speakers audibly mismatched in level = **mixer** (§1 skipped or peak-matched).
- Gap measured ≠ marked = **mixer**.
- A finished mix outside the A/85 profile, shipped without its figures reported = **mixer**.
- Mark lost before it reached the Mixer = **typesetter**. Emotionally wrong mark at the right length = **writing**.
- Every measurement passes but Ben hears a ghost, a metronome, or a voice under a voice = **NOT PASSED**.

## Centre principle

The playwright writes the rhythm; the typesetter preserves it; the driver times it; **the mixer performs it — in a room that never goes silent.**

*Sources: MIXER-SKILL-2026-12-23 (adopted; its no-ducking law, tail discipline, bed law and failure table carried); MIXING-RESEARCH-2026-12-23; Ben's ear fine-tunes and recipe verdict, 2026-12-23; Ben's A/85 adoption and LUFS vocabulary rulings, 2026-12-24; the prompt inspection, 2026-12-24 (the driver-owned timing grid).*
