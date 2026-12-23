# MIXER SKILL — sync fm (ADOPTED 2026-12-23)

*Status: ADOPTED by Ben's tap, 2026-12-23 13:06, on Alex's closed examination (second examination: CLOSE, amendments applied). This skill governs the Mixer's assembly from here. It amends the settled Stage B design's Mixer section in the three named places below; the design's authorship boundaries stand.*

*The Mixer's assembly procedure. Drafted by Remmy from the mixing research (`MIXING-RESEARCH-2026-12-23.md`, sourced) and Ben's rulings, for Alex's examination. It does not govern anything until Ben adopts it on Alex's closed examination. Where it changes the settled Stage B design (`STAGE-B-DESIGN-JOINT-2026-12-23.md`, `cb9a9358`), the change is named as a change, in the open, below.*

*Second revision 2026-12-23 on Alex's second examination (verdict: CLOSE — two remaining textual corrections): §6's residue scan aligned to §2, §2 step 3's boundary wording reconciled, the 15 LU bed figure relabelled as applied ambience guidance, the expander attack (1–3 ms) added from the research. First revision 2026-12-23 on Alex's first examination (verdict: NOT READY FOR ADOPTION) and Ben's clarification of the no-ducking ruling (13:02, recorded in SYNC-FM-LISTS): the hand ride is now stated consistently with the ruling; the residue test is narrowed to unintended residue; the tail boundary and fade placement are made precise; the research report is shelved beside this skill so its numbers can be verified.*

## Who the Mixer is

An executor, not an improviser — and, for silence, the creator. The writer authors every silence (where it goes, how long it lasts); the typesetter preserves the marks; the render makes voiced clips and nothing else; **the Mixer assembles**. Everything that happens between two finished renders and the finished mix is the Mixer's: tails, levels, joins, the room the voices sit in, and the exact length of every authored gap.

## Ben's rulings carried in (verbatim substance)

- **The mixer is in charge of the gaps, not the render** (2026-12-23 04:38); the mixer is told how long to put each gap, and puts it — his first way.
- **No ducking** (2026-12-23 12:45): "In real life when someone talks over someone else the volume doesn't dip down." **Clarified by Ben (13:02): "A small hand ride is fine — that's not what my ruling meant."** The ruling bans the dip: a voice turned down *by a process or at a fixed depth* under another voice — no sidechain ducking, no automation dip, no static −9 dB. A small hand ride for separation, set by hand and reported (§3), is permitted and was never the target. The Stage B practice of placing unders at −9 dB is **withdrawn**.
- **The trailing-voice defect** (Ben's ear, 2026-12-23 12:44): voices trailing underneath other lines, at times the same voice under itself, is the defect this skill exists to kill. Ben's direction: figure out the proper way to assemble.

## Changes to the settled design, named

1. **Unders at −9 dB — REMOVED.** Replaced by the overlap practice in §3 (natural levels; separation by placement, timing and at most a 3 dB hand ride — permitted under Ben's clarified ruling, 13:02).
2. **Tail trimmed to a frozen per-voice constant — REPLACED.** The profile no longer carries tail constants. Each clip's tail is measured and treated per clip (§2), because measured tails wander (Harper 0.58–0.82 s against a 0.54 constant) and a constant either leaves residue or eats speech.
3. **"Exact silence" — CHANGED in content, not in length.** An authored gap is still exactly its marked length, measured from the last spoken word. What fills it changes: the gap is an absence of *voice* over a continuous room bed (§4), never a drop to digital zero. The writer's lengths are untouched; the floor under them is new.

Everything else in the design's Mixer section stands: word positions measured per render; the floor resolved before placement; gap markers split the render and insert the marked length; unders placed at exact word anchors; written interruptions and simultaneous speech preserved; unintended same-speaker foreground overlap rejected; internal punctuation pauses live inside the render and are never re-added to a gap.

## §1 — Prepare the clips

1. **Checkerboard.** Each speaker lives on their own track for the whole assembly. No two voices share a track or a fade. (Professional standard practice, so heads and tails can be treated independently.)
2. **Match the speakers to each other first.** Clip gain by *perceived loudness* (BS.1770-style loudness measurement as the aid, never peak), until the speakers sit at the same average level. The measurement informs the match; it does not by itself prove two short clips sound equally loud — the match is judged across the assembled conversation, not clip by clip in isolation. Never normalise each speaker independently to the same short-term value — that flattens the conversation into two announcements. Programme normalisation is one final gain at the end (§6), never a per-clip leveller, and levelling must never amplify a tail, a breath or a gap.

## §2 — Treat every tail, per clip

A Phonon render's tail is a render artefact — quiet, voice-shaped residue after the last word (measured ≈0.5–0.8 s, ≈−37 dB) — not a room decay and not part of the performance. It is treated, never preserved, never inherited into the mix.

For each clip, in order:

1. **Measure.** Find the end of the last spoken word (energy segmentation, the dots-test instrument). Measure the tail: its length and its level. Report both.
2. **Trim** the clip at the true end of the last word. The boundary: the end of the last word is the end of intelligible speech *including the final phoneme's own natural decay* — that decay is speech, not residue. Residue is what follows it. Where the measurement cannot separate decay from residue, keep the audio: never cut speech to chase residue; the expansion below and the §2 test judge what remains.
3. **Expand what remains.** If residue survives the trim, apply gentle downward expansion so it falls *toward the bed level*, never to silence. Where the boundary was uncertain and audio was retained, the retained stretch may hold both the final phoneme's decay and render residue together: preserve the speech — the phoneme is never treated as residue — and let the expansion and the residue scan judge what remains: starting settings from podcast practice — threshold 4–6 dB above the clip's measured floor, ratio 2:1–2.5:1, maximum reduction capped at −10 to −14 dB, attack 1–3 ms, hold 60–100 ms, release 180–300 ms. A hard gate is forbidden (it slams to digital black and pumps). These are starting settings, not a guarantee: whether residue is actually buried is decided by the residue scan (§6), never by the settings.
4. **Fade into the bed.** Close the clip with a short fade — tens of ms — down to the bed, never to zero. The fade lives inside the clip's treated tail, which sits inside the authored interval (the design's standing rule: the tail is inside the interval, never before it). The interval is measured from the last spoken word at its full marked length; the fade neither extends the clip nor shortens the marked length.

The test after treatment targets **unintended residue only**: voice-shaped sound continuing beyond its authored event's intended end — a line trailing under the next line, or a speaker's own previous line trailing into their next. Authored overlaps, written interruptions and backchannels are performance, not residue, and are never failed by this test. If the audit can hear or measure unintended residue inside another line's span, the treatment failed and the clip is re-treated or re-rendered — never shipped under the next voice.

## §3 — Overlaps and unders: natural levels

1. **Both voices at natural, matched level.** An under, a backchannel, an interruption and a written overlap are performed at the level they were rendered at (after §1 matching). Nothing dips.
2. **Separation, when the page needs it, comes from the editor's tools, in this order:** (a) placement — the word anchor is exact; (b) timing — a nudge of 10–20 ms is permitted and reported; (c) a **hand ride of at most 3 dB** — the incoming primary up 1–2 dB, the secondary down the same — applied as clip gain across the overlap only, and reported per event; (d) trimming the secondary line's tail where it runs under the primary's start. EQ carving and slight panning are permitted colour tools, secondary to level and timing; radio folds to mono, so no separation may *depend* on panning, and every mix is checked folded down to mono.
3. **Backchannels** ("mm-hmm", "yeah", laughter, reaction sounds) sit at their natural performed level. They are content, not noise: never gated, never ducked, never ridden down as a class. If the page carries too many, that is a writing matter for the next page, not a mixer correction on this one.
4. **Ducking exists in this station for backgrounds only** — music and effects under speech (music 12–20 dB below voice, effects 6–10 dB below, per radio/podcast practice) — and never between two voices.

## §4 — The room: one bed under everything

1. **The bed.** The station keeps ONE named room-tone bed asset — a quiet, steady, characterless room floor, chosen once, the same for every voice and every block until Ben changes it. The Mixer never invents a per-clip bed and never starts or stops the bed with a clip.
2. **Continuous.** The bed runs under the entire programme from first frame to last, looped with long crossfades (≥1 s, on the bed only). Every gap, join and authored silence sits *on* the bed. There is no point in a finished mix where the floor drops to digital zero.
3. **Level.** The bed sits at the dialogue's floor: a starting target of 15 LU below the matched dialogue level, measured over the programme — an application of the sourced ambience guidance (Torcoli et al.: ≥15 LU for commentary over ambience) to the station's chosen synthetic bed, not a room-tone standard; the tutorial range of −40 to −50 dBFS is the starting country, set once against the voices and reported. The bed is matched to the clips' floor, not pasted at a fixed number.
4. **What the bed does and doesn't do.** The bed removes the *step* at a join — the dropout a listener hears when the floor vanishes. It does **not** bury a voice tail: residue at −37 dB sits above any honest bed and still reads as a voice. That is why §2 comes first. Order is law: treat the tails, then lay the bed.

## §5 — Joins and gaps

1. **Joins** are short crossfades at clip edges: 10–30 ms, equal-power, at low-amplitude points. Anything past ~50 ms on speech smears and is forbidden. Long fades belong to the bed's loops only.
2. **Authored gaps** are executed exactly as the design settles: the pace mark's length from the frozen profile (profile v2 stands: snap 0.05 · urgent 0.25 · natural 0.55 · held 1.20), measured from the last spoken word of the outgoing clip, the treated tail inside the interval; a writer's gap marker splits the render at its joint and inserts the marked length, additional to punctuation's own pause. The interval is voice-absence over the bed (§4) at exactly the marked length.
3. **No unmarked voice-absence, no approximated gap.** Every authored voice-free interval is marked and exactly timed; the bed running underneath it is continuous and is not itself a silence to be marked. Every voice-absence in the mix is either an authored gap at its marked length or the natural inside of a render. Nothing else.

## §6 — The finished mix

1. **One final loudness pass.** After assembly: gentle bus compression is permitted (2:1–3:1, a few dB of peak reduction — practitioner practice, labelled as such), then one integrated loudness normalisation of the whole programme.
2. **Target — HOUSE CHOICE, Ben's to move:** −16 LUFS integrated, true peak ≤ −1 dBTP (the podcast/streaming family, and the only loudness number a published fully-synthetic two-host workflow states). The broadcast family (−23 LUFS, EBU R 128) is the alternative if the station ever delivers as broadcast. The Mixer reports the measured integrated loudness and true peak of every mix; it never silently ships off-target.
3. **Checks before delivery:** mono fold-down listened/measured for overlap blur; a floor scan proving the bed never drops out; a residue scan at every join (unintended residue beyond its authored event's intended end = fail, §2).

## §7 — The Mixer's report (every run)

Per event: pace mark and marked length · measured gap · measured tail (length and level) and its treatment (trim point, expansion applied, fade) · any timing nudge or hand ride, with amounts · the anchor word for unders. Per mix: bed asset and level · programme LUFS and true peak · mono check · floor scan · residue scan. Ben's checklist stands beside the system checks, as always; naturalness is unchecked until Ben's ear rules.

## Failures, named by layer

- Right gap, residue audible under the next line = **mixer** (tail treatment failed).
- Any voice ducked — turned down by a process or at a fixed depth under another voice = **mixer**, and a breach of Ben's ruling, not a taste call. A reported hand ride inside the §3 limits is not a dip.
- Floor drops to digital zero anywhere = **mixer** (bed failure).
- Speakers audibly mismatched in level = **mixer** (§1 skipped or peak-matched).
- Gap measured ≠ marked = **mixer**.
- Mark lost before it reached the Mixer = **typesetter**. Emotionally wrong mark at the right length = **writing**.
- Every measurement passes but Ben hears a ghost, a metronome, or a voice under a voice = **NOT PASSED**.

## Centre principle

The playwright writes the rhythm; the typesetter preserves it; **the mixer performs it — in a room that never goes silent.**

*Sources: `MIXING-RESEARCH-2026-12-23.md` (every number above traces to it; established vs practitioner vs inference labels live there). House choices are labelled where they occur: the −16 LUFS target, the single shared synthetic bed, and the 3 dB ride ceiling as a hard cap.*
