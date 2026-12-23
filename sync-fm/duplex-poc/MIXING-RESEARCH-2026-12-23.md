# How Professionals Actually Mix Dialogue — Findings Report

**Mission:** How professionals mix and assemble recorded spoken conversation, for building an assembly/mixing procedure for a synthetic-voice radio station that renders each line as a separate TTS clip and joins the clips into two-person conversation.

**Two problems in scope:**
1. Each TTS clip ends with a quiet fade-out tail of voice residue (~0.5–0.8 s, roughly −37 dB, voice-shaped rather than silent) that is audible "trailing underneath" the next line when clips are joined over digital silence — sometimes the same voice under itself.
2. Under-voices / backchannels are currently ducked −9 dB below the foreground voice and sound like ghosts; the station owner has ruled that in real life nobody's volume dips when people overlap.

**Method / confidence note:** All sources below were read 2026-12-23 via the web index (`index` flag; four key pages were also fetched in full text and are marked `index — full text`). No source was verified in a logged-in or interactive session. Where a number comes from a peer-reviewed paper, a standards body, or a platform specification it is labelled **established**; where it comes from practitioner guides it is labelled **practitioner guidance**; where it is this report's inference from those sources it is labelled **inference**. Several how-to sites in the search results are low-authority SEO guides — their numbers are used only where they agree with each other or with stronger sources, and are flagged as such.

---

## Summary

1. **The owner's instinct is broadly right for dialogue-vs-dialogue, but not literally absolute.** Ducking — automatic, sidechain-driven volume dipping — is documented professional practice for *backgrounds* (music and ambience) under speech, not for one dialogue voice under another. For overlapping dialogue, film, radio-drama and podcast practice is: keep both voices at essentially natural, matched level; decide which line is primary; and separate them with small manual fader rides (typically **1–3 dB**, not 9 dB), EQ carving, slight panning, timing nudges, and — very often — trimming, sliding or muting the secondary line rather than dipping it. A fixed −9 dB dip on an under-voice is far deeper than any dialogue-overlap guidance found; −9 dB is in the range used for *sound effects under dialogue* (6–10 dB below) and approaches music-under-dialogue territory (10–20 dB below).
2. **Professional dialogue is essentially never assembled over digital silence.** Film, radio and podcast editors run a continuous room-tone / ambience bed under the whole scene, fill every gap and edit hole with matching tone, and crossfade tone into clip edges. A drop to digital silence is universally described as an audible "dropout." This is the single most directly applicable finding for Problem 1.
3. **A bed alone will not fix the −37 dB voice tail (inference from sourced levels).** Typical room-tone beds sit around −40 to −50 dBFS, i.e. 15–25 dB below dialogue. A voice-shaped residue at −37 dB sits *above* such a bed and remains a voice, not noise. The bed masks the *noise-floor step* at a join; the tail itself must first be trimmed or downward-expanded. Professional analogues: editors trim interrupting-line tails, protect natural reverb decays from truncation, and prefer a gentle downward expander (ratio ~2:1, maximum reduction capped at ~10–15 dB) over a hard gate to silence.
4. **Joins are short.** Dialogue crossfades are a few ms (podcast) to 10–30 ms (film splice); anything over ~50 ms on dialogue is described as audible blur/smearing. Long crossfades (≥1 s) are used only to loop the *room-tone bed itself*, never on speech.
5. **Timing:** Real conversation turns are far tighter than most edited assemblies — modal gap 0–200 ms, mean ~200 ms across ten languages (Stivers et al. 2009). Edited podcast practice deliberately widens this to ~0.3–0.8 s natural pauses, trimming gaps over ~1 s. Even the "relaxed edited" figure is much shorter than a 0.5–0.8 s residue tail hanging under the next line.
6. **Loudness:** Match clips by *perceived loudness with clip gain before assembly*, not by peak normalisation, and do not normalise each speaker independently to the same short-term value. Delivery targets: podcast **−16 LUFS integrated stereo (±1 LU), −1 dBTP** (−19 LUFS mono by convention); European broadcast/radio **EBU R 128 −23 LUFS, −1 dBTP** (radio distribution interim −20 to −16 LUFS); AES TD1008 streaming speech **−18 LUFS**; audiobooks (ACX) **−23 to −18 dB RMS, peaks ≤ −3 dB, noise floor ≤ −60 dB RMS**.
7. **TTS-specific published practice is thin.** No published source was found that documents handling a per-line TTS fade/residue tail. Published AI-podcast workflows (ElevenLabs + Descript, Wondercraft, NotebookLM) either generate the conversation as a whole internally or assemble lines in a timeline editor and then apply the ordinary podcast chain — per-speaker tracks, level matching, cleanup, −16 LUFS normalisation. The transferable professional model is **ADR and duet audiobook narration**: separately recorded lines, spliced by an editor, with EQ, loudness and room tone matched so different rooms/voices sound like one continuous scene.

---

## Findings

### 1. Overlap Levels

#### 1a. Ducking belongs to backgrounds under speech — established

- The peer-reviewed ducking literature is explicitly about *background* ducking. Torcoli et al., *JAES* 67(12), 2019, "Preferred Levels for Background Ducking to Produce Esthetically Pleasing Audio for TV with Clear Speech," define ducking as attenuating the background (music/effects/ambience) during foreground speech, controlled by the Loudness Difference (LD) between speech and background. From analysis of TV documentaries plus a listening test they recommend **at least 10 LU difference for commentary over music and at least 15 LU for commentary over ambience**. They note mixing handbooks and broadcaster recommendations do *not* define dialogue-vs-dialogue ducking parameters. Source: https://salford-repository.worktribe.com/preview/1488623/20711.pdf — `index`
- Podcast practitioner guidance agrees in kind and gives larger gaps for music: background music **18–20 dB below the speaking voice**, held by ducking (volume automation or sidechain) so music dips under speech and lifts in gaps. Source: https://www.hanna-eng.com/guides/podcast-editing-cleanup/ — `index — full text`
- A second podcast workflow puts music **12–18 dB below speech**, with sidechain ducking keyed to the voice bus. Source: https://isolate.audio/articles/podcast-audio-production — `index — full text`
- Radio-drama guidance puts *effects* **6–10 dB below dialogue** and *music* **10–15 dB below dialogue**, again via automation/ducking of the background elements — not of another actor's voice. Source: https://www.audioscene.org/article/creating-a-clear-and-balanced-mix-for-multi-actor-radio-plays-and-audio-dramas/ — `index`

**Implication for the −9 dB rule:** −9 dB is the documented depth for *non-speech elements under speech*. No source found applies a −9 dB (or any comparable fixed) dip to a second *speaking voice* as a routine.

#### 1b. What practitioners do instead between two voices — practitioner guidance, consistent across film / radio / podcast

- **Prioritise, then ride manually by a small amount.** Film overlapping-dialogue guidance: identify the primary voice; use manual volume automation / fader rides to push the primary up while "gently" pulling the secondary down; a worked example lowers the secondary voice by **3 dB during the overlap** via clip gain, keeping it intact before and after. Sidechain compression between voices is mentioned only as an advanced option at **2:1 to 4:1**, set "so the ducking is subtle enough to avoid a pumping effect," with fast attack 0.5–2 ms / release 50–100 ms for levelling shouts. Source: https://audioscene.org/article/best-practices-for-editing-and-mixing-overlapping-dialogue-in-post-production/ — `index — full text`
- **Radio drama group scenes:** "use volume automation to gently emphasize the character who is currently speaking, raising their level by **1 dB to 2 dB** while lowering others by the same amount"; for overlap, "the most important line remains slightly louder and clearer, with secondary lines dipping underneath," and explicitly *not* making every word equally loud. Source: https://www.audioscene.org/article/creating-a-clear-and-balanced-mix-for-multi-actor-radio-plays-and-audio-dramas/ — `index`
- **Separation without level:** EQ/frequency carving (boost primary presence, cut the same region in the secondary; dynamic EQ so the cut only engages during overlap), panning (e.g. voices at L30 / R30; a few degrees helps the brain separate streams), and editing — nudging an interruption by **10–20 ms**, trimming the tail of the interrupting phrase, or surgically removing parts of the competing track. Sources: https://audioscene.org/article/best-practices-for-editing-and-mixing-overlapping-dialogue-in-post-production/ and https://audioscene.org/article/how-to-edit-dialogue-for-multi-actor-voice-recordings-with-overlapping-speech/ — `index`
- **Podcast crosstalk practice is editorial, not dynamic:** keep overlaps that sound like real conversation, elevate emotional stakes, or carry unique context; lower, trim or cut the ones that bury a point. Descript's editor guidance: removing every interruption makes conversation "sound awkward and stilted… Let your speakers sound human, not like perfect robots." The Podcast Host approach summarised alongside it: keep the more important track at full level and fade or lower the other rather than deleting it outright. Sources: https://www.descript.com/blog/article/how-to-edit-out-crosstalk-in-your-podcast-and-when-to-leave-it-alone and https://www.asendify.co/blog/what-to-do-when-podcast-hosts-talk-over-each-other/ — `index`
- **Radio-drama mono caution (differs from film):** two voices panned wide may separate in stereo but "merge into a single blur on a mono radio," so radio practice is to separate by **level and timing first**, using modest panning only as a second cue, and to fold to mono to check. Source: https://newst.ewlucm.com/article/u1u17pd7.html — `index`

#### 1c. Backchannels ("mm-hmm", laughter, reactions)

- No fixed dB standard for backchannels was found in any professional source — this is a judgment area, and sources should not be cited as giving one.
- Consistent practitioner treatment: backchannels are **content to keep, at their natural (already quieter) level, trimmed when repetitive** — not dynamically ducked:
  - Multi-actor editing guidance classifies backchanneling as "low-level overlaps that should remain" — noting they *may* need volume reduction to avoid masking the primary speaker (the one source that endorses some reduction; no depth given). Source: https://audioscene.org/article/how-to-edit-dialogue-for-multi-actor-voice-recordings-with-overlapping-speech/ — `index`
  - Podcast crosstalk tables: laughter / warm reactions — "keep, or keep at a lower level under the main voice"; repeated "mm-hmm / yeah / right" — **trim from the quieter track** (edit them out when repetitive, rather than dipping all of them); two full sentences at once — move one clip later or cut one. Source: https://www.asendify.co/blog/what-to-do-when-podcast-hosts-talk-over-each-other/ — `index`
  - A dialogue-editing rule set (weaker authority, a published skill/checklist) treats breaths/laughs as content: breaths attenuated **−8 dB** (−12 dB before a music post) with 30 ms ramps and *never deleted*; a second speaker's off-mic interjections "stay; ride them up, do not gate them." Flagged as opinion-grade, but it is the only source giving a breath-specific number. Source: https://www.skillsdirectory.com/skills/gothicpixie-dialogue-editing-and-restoration — `index`

**Answer to the owner's claim, on the evidence:** In real conversation a backchannel is *produced* quieter by the listener — it arrives low-level; the foreground speaker does not get quieter, and the listener is not turned down by a process. Professional mixing mirrors that: the under-voice is either left at its natural level, statically set a little lower (order 1–3 dB for intelligible overlap), edited/trimmed, or — for non-lexical reactions — simply kept low because it was performed low. Automatic −9 dB ducking of a voice under a voice has no counterpart in the sources.

| Element under foreground dialogue | Documented level difference | Mechanism |
|---|---|---|
| Music (TV documentary, AES test) | ≥10 LU below commentary | Background ducking |
| Ambience (TV documentary, AES test) | ≥15 LU below commentary | Background ducking |
| Music (podcast) | 12–20 dB below voice | Sidechain / automation ducking |
| Sound effects (radio drama) | 6–10 dB below dialogue | Automation |
| Secondary *speaking* voice (film overlap) | ~3 dB down during overlap (example); 1–2 dB emphasis swap (radio) | Manual fader / clip-gain rides |
| Backchannel / laughter | No standard; keep natural, trim repeats | Editing, static level |

### 2. Room Tone / Ambience Beds

#### 2a. Dialogue over true digital silence: not professional practice — established practitioner consensus

- Film: "If [a gap is] filled with digital silence, the background drops out for a moment and the audience hears a dropout, like a phone call going dead." The dialogue editor "places a continuous bed of matching tone under the cuts, fills gaps with it and crossfades it into the edges of each clip. The background stays steady, the cuts disappear, and the scene sounds like one continuous moment instead of 40 separate pieces." Source: https://www.dfirentals.com/news/what-is-room-tone — `index — full text`
- Podcast: "Fill the gaps you create with room tone so the silence keeps the same texture as the speech around it. Dead digital silence between two live passages reads as a dropout." Source: https://isolate.audio/articles/podcast-audio-production — `index — full text`
- Podcast, same rule for longer joins: "lay matching room tone under the join so the silence between words sounds like the same room, not a digital hole." Source: https://www.hanna-eng.com/guides/podcast-editing-cleanup/ — `index — full text`
- Purcell-derived film practice (via Waves, by dialogue editor John Purcell): room tone is "the most important tool in a dialogue editor's bag of tricks… the glue that's used to move from shot to shot"; holes left by removing a noise are filled with tone with crossfade handles. Source: https://img.wavescdn.com/audio-repair-101-clicks-crackles-pops — `index`
- Technique name: **checkerboarding** — alternating speakers on separate tracks precisely so each clip's head and tail can be crossfaded with room tone and levelled independently. Sources: https://examius.com/exam/video-editing/audio-post-production/ and https://infinitecreation.io/tutorial-dialogue-editing-cleaning-lav-boom-phase — `index`

#### 2b. How the bed is built and levelled

- **Capture:** 30–60 seconds per setup in film ("30 seconds is the minimum for a steady, quiet interior; 60 seconds or more when the background varies"), same mics, same positions, same gain, same room conditions as the dialogue. Podcast sessions: 10–15 seconds captured at the top of the session in one workflow; 30 seconds in others. Sources: https://www.dfirentals.com/news/what-is-room-tone and https://isolate.audio/articles/podcast-audio-production — `index — full text`
- **Layout:** room tone on its own track under the *whole scene*, looped with long crossfades (≥1 s for tone joins in one film guide; 5 s bed crossfades in a documentary-bed rule set — both for the bed only, never for speech). Sources: https://creativehut.org/library/ambience-and-room-tone/ and https://skillmd.com/skills/gothicpixie/ambience-and-sound-for-stills — `index`
- **Level:** room tone is matched to the noise floor already under the dialogue — "just audible; matched to the dialogue noise floor." Quantified in weaker guides as a continuous bed around **−40 to −45/−50 dBFS**, and ambience generally **15–25 dB below dialogue** (consistent with Torcoli's ≥15 LU for ambience). Sources: https://www.boldcine.com/university/lessons/sound-design-for-video , https://www.markstudios.com/blog/sound-design-music-selection-for-video , https://salford-repository.worktribe.com/preview/1488623/20711.pdf — `index`
- **Room tone ≠ ambience:** room tone is the quiet, steady background of the exact location/mic, belonging to the dialogue editor and meant to be unnoticeable; ambience/atmos is designed, characterful environment belonging to the sound designer. Source: https://www.dfirentals.com/news/what-is-room-tone — `index — full text`

#### 2c. Matching tone when clips come from different recordings — the ADR / synthetic case

This is the closest professional analogue to TTS assembly, because ADR lines are recorded dry in a studio and must disappear into location scenes:

1. **Match the voice** — EQ and reverb make the studio recording sound like the same mic at the same distance in the same space.
2. **Restore the background** — "the original location tone runs continuously under the ADR so the noise floor never drops."
3. **Blend the edges** — crossfades between production audio and ADR are "hidden inside that steady bed of tone."
Source: https://www.dfirentals.com/news/what-is-room-tone — `index — full text`

- When no tone was recorded: harvest clean fragments from take heads/tails and pauses, loop and crossfade them; or generate matching tone with **iZotope RX Ambience Match**, which learns a reference section's noise profile and produces a matching bed for edited sentences and ADR lines (still needs a clean reference stretch). Same source, plus https://new-cinema.com/en/glossary/audio/room-tone-recording/ — `index`
- AI-cleaned dialogue makes tone *more* necessary, not less: dialogue-isolated clips are "close to dry, studio-clean speech" that sounds "unnaturally empty… as if the character is in a vacuum," and editors "add a controlled, consistent room tone bed back under the cleaned dialogue." Source: https://www.dfirentals.com/news/what-is-room-tone — `index — full text`
- **For synthetic voices (inference):** TTS clips have no location at all, so a station must *choose* one consistent synthetic bed for a scene/programme and lay it continuously under both voices — the ADR model with an invented location. Per-clip beds, or beds that start/stop with each clip, recreate exactly the noise-floor stepping the bed exists to prevent.

#### 2d. What a bed does — and does not do — for the −37 dB tail (labelled inference)

- **Sourced mechanism:** a continuous bed removes the *contrast* at a join: background no longer drops out, bumps between takes are bridged, and clip fades no longer take the background down with them (DFI, above). Listeners notice the background's *disappearance*, not its presence.
- **Inference:** a bed at −40 to −50 dBFS cannot mask voice-shaped residue at −37 dB — the residue is louder than the bed and has speech formants/timing, so it will still read as a voice under the next line (and, when it is the same voice, as a ghost of the speaker). The bed fixes the *silence* problem; the tail must be shortened/attenuated first (Section 3), after which the bed hides the remaining floor-level discontinuity. Any claim that "adding room tone will bury the tail" is not supported by the sourced bed levels.

### 3. Clip Joins, Tails and Fades

#### 3a. Crossfade lengths and shapes at dialogue joins

| Context | Crossfade | Source |
|---|---|---|
| Film dialogue splice / take join | **10–30 ms**, at zero-crossings / low-amplitude points | https://audioscene.org/article/best-practices-for-editing-and-mixing-overlapping-dialogue-in-post-production/ |
| Podcast speech edit (filler-word cut) | **a few ms** at every edit; long crossfades "smear consonants" | https://www.hanna-eng.com/guides/podcast-editing-cleanup/ |
| Podcast word splice from another take | **10–20 ms at a zero crossing** | https://isolate.audio/articles/podcast-audio-production |
| Dialogue generally (upper bound) | beyond **~50 ms** becomes "perceptible as an unwanted blur" | https://store.hollyland.com/blogs/creator-hub/make-perfect-transition-audio |
| Dialogue passage internal fades (one rule set, opinion-grade) | **20–40 ms, equal-power**; pre-roll air 0.15–0.20 s, fade-in ≤0.08–0.12 s | https://www.skillsdirectory.com/skills/gothicpixie-dialogue-editing-and-restoration |
| Checkerboard dialogue edits | **5–10 ms equal-power** (one guide) | https://infinitecreation.io/tutorial-dialogue-editing-cleaning-lav-boom-phase |
| Room-tone bed loops / fills only | **≥1 s** (up to 5 s for scene beds) | https://creativehut.org/library/ambience-and-room-tone/ |

- **Shape:** equal-power (constant-power) crossfades are the usual recommendation for correlated/continuous material (music, tone, same-voice splices) because equal-gain/linear fades dip in the middle; linear is described as acceptable for dialogue/ambience in one guide. Purcell-derived teaching lists linear, logarithmic, cosine (S-curve) and equal-power as the dialogue editor's fade toolkit, applied cut-by-cut. Sources: https://store.hollyland.com/blogs/creator-hub/make-perfect-transition-audio and https://ebrary.net/294467/education/overview_fades_crossfades — `index`
- **Fade to what:** to **room tone, never to silence**. Fills are laid "a little into the dialogue on either side," level-matched at the join, with short fades where they meet; every gap left by a removed click/cough is filled. Sources: https://www.cinematicbeat.com/blog/room-tone-dialogue-editing and https://www.dfirentals.com/news/what-is-room-tone — `index`

#### 3b. Treatment of the outgoing tail

- **Natural decay is protected in real recordings:** Purcell's traps include "truncated decays — if you whacked off the tail of a natural reverb decay, you'll hear a tiny blast of its remnants"; room-tone fills in reflective spaces must leave a bit of the original reverb tail or the fill bumps. Source: https://img.wavescdn.com/audio-repair-101-clicks-crackles-pops — `index`
- **But interrupting/unwanted tails are trimmed:** trimming "the tail of an interrupting phrase can clean up the start of the primary speaker's line without losing the feeling of interruption." Source: https://audioscene.org/article/best-practices-for-editing-and-mixing-overlapping-dialogue-in-post-production/ — `index — full text`
- **Distinction for TTS (inference):** a real line's tail is room/reverb decay *of that line in that space* and is part of the performance; the station's 0.5–0.8 s TTS fade tail is a render artefact with no room in it. Professional practice supports trimming an artefact tail and letting the *bed* supply the decay/continuity — the opposite of preserving it and letting it run under the next line at full (artefact) level.

#### 3c. Gaps between speakers: real vs edited

- **Real conversation (established, peer-reviewed):** Stivers et al. (2009), ten languages — most common gap **0–200 ms**, mean ~**200–208 ms**; language means from ~7 ms (Japanese) to ~470 ms (Danish). Overlaps occurred in ~17% of turns in the Atlantic's summary of the work and typically lasted ~100 ms; later Switchboard analysis: ~30% of floor transfers start in overlap, modal overlap ~96 ms, median ~205 ms. Sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC9990513/ , https://pure.mpg.de/rest/items/item_2259384_7/component/file_2260651/content?download=true , https://www.evalgent.com/blog/voice-model-turn-taking-evaluation — `index`
- **Edited conversation (podcast practice):** natural conversational pauses **0.3–0.8 s**; trim gaps longer than ~1 s; keep the breath before a punchline. Documentary/interview rule sets use larger, deliberate pauses between passages (≥1.0 s; 1.5–3 s inside a thought) — a genre difference: interview/documentary pacing is intentionally slower than two-host conversation. Sources: https://isolate.audio/articles/podcast-audio-production — `index — full text`; https://www.skillsdirectory.com/skills/gothicpixie-dialogue-editing-and-restoration — `index`
- **Audiobook files (not lines):** ACX requires **1–5 s of room tone at the head and tail of each chapter file** — a file-delivery rule, not an inter-line gap. Source: Section 4.

#### 3d. Removing / masking low-level residue at boundaries

- **Downward expansion preferred over hard gating for voice (practitioner guidance):** a hard gate "slams" below-threshold audio by 40–80 dB to silence and produces pumping — background drops to "pitch-black digital silence" between sentences and rushes back under speech. A downward expander reduces by ratio with a capped range. Suggested podcast starting settings from one guide: threshold **4–6 dB above the noise floor**, ratio **2:1–2.5:1**, maximum attenuation (range/floor) **−10 to −14 dB**, attack 1–3 ms, hold **60–100 ms**, release **180–300 ms** ("long release prevents abrupt cutoffs at the ends of trailing words"). Source: https://aiaudiotoolhub.com/articles/noise-gate-vs-expander-podcast-vocals — `index`
- General dynamics sources agree in principle: an expander at 2:1–4:1 attenuates bleed/residue "but not chopped," preserving natural decay, where a gate removes it entirely; hysteresis of 3–5 dB between open/close thresholds prevents chatter. Sources: https://tonalux.org/blog/noise-gate-expander-hysteresis-hold-time and https://www.deskbroadcast.com/learn/noise-gate — `index`
- **Spectral repair for isolated artefacts:** iZotope RX Spectral Repair (Attenuate/Replace on a precise time-frequency selection) and Spectral De-noise with a learned profile are the standard tools for one-off events and steady floors respectively; Voice De-noise is a 64-band multiband gate whose threshold is learned from ≥1 s of pure noise. Over-aggressive reduction is repeatedly warned against (musical noise, thinned consonants). Sources: https://soundforgepro.com/remove-background-noise-izotope-rx/ and https://blkrip.vip/guides/izotope-rx-dialogue-cleanup/ — `index`
- **Applied to the TTS tail (inference, consistent with the above):** the professional-shaped fix is (i) trim the clip to the true end of the last phoneme/decay, (ii) if residue remains, downward-expand it with a capped range so it falls *toward the bed level* rather than to silence, (iii) apply a short fade (tens of ms, not 500–800 ms) into the continuous bed, and (iv) checkerboard the two voices so the outgoing tail never shares a track/fade with the incoming line's head.

### 4. Loudness Matching

#### 4a. How clips are matched before assembly

- **Clip gain first, by perceived loudness:** "Use clip gain, not a fader, to bring every speaker to a similar average level… Level comes before processing." Then gentle bus compression (voices 2:1–3:1, 3–6 dB peak gain reduction, attack 10–20 ms, release 100–200 ms in the podcast workflow). Source: https://isolate.audio/articles/podcast-audio-production — `index — full text`
- **Match speakers to each other before normalising the programme:** "Before normalizing, match the perceived volume of each voice to the others… A guest louder or quieter than the host tires the listener." Normalisation is a single final gain on the finished mix — "it does not change the dynamics" and cannot fix a quiet guest. Sources: https://www.hanna-eng.com/guides/podcast-editing-cleanup/ — `index — full text`; https://vocalcut.com/learn/how-to-master-for-podcasts — `index`
- **Explicit warning against per-clip short-term normalisation:** "Never normalize each speaker independently to the same short-term value. That destroys intentional pauses and natural dynamics, and it makes a conversation sound like two announcements." Source: https://isolate.audio/articles/podcast-audio-production — `index — full text`
- **Peak normalisation is the wrong tool** because LUFS/LKFS (ITU-R BS.1770, K-weighted, gated) measures perceived loudness while peaks measure single samples; two clips peak-matched can differ by many LU in perceived level. Programme targets below are integrated-loudness targets with a separate true-peak ceiling. Sources: https://lufsready.com/blog/what-loudness-should-a-podcast-be and https://www.levelapi.dev/loudness-standards/ — `index`
- **Automated levelling (podcast/radio standard tool):** Auphonic's Adaptive Leveler "corrects loudness differences between segments *within* one file" (as opposed to global normalisation between files): it classifies speech/music/noise, amplifies quiet speakers to equal levels between speakers, and *excludes unwanted segments (noise, wind, breaths, silence) from being amplified* — directly relevant to not levelling a TTS tail up. Multitrack mode does this per track with automatic ducking reserved for music/FX tracks. Source: https://auphonic.com/help/algorithms/singletrack.html — `index`

#### 4b. Delivery targets (established — standards / platform specs)

| Delivery | Integrated target | True peak | Notes |
|---|---|---|---|
| Podcast (Apple recommendation) | **−16 LUFS/LKFS ±1 LU** stereo | ≤ **−1 dBTP** | Mono −19 LUFS is a *convention* (Google Assistant origin), not an Apple/AES rule |
| Podcast streaming normalisation | Spotify / YouTube normalise toward **−14 LUFS** | −1 dBTP | Mastering at −16 remains the common portable default |
| AES TD1008 (streaming/on-demand) | **−18 LUFS for speech**, dialogue-measured, +1 LU tolerance; keep integrated above −20 LUFS | ≤ −1 dBTP at encoder input | Since superseded by AES77-2023 (content not verified) |
| Broadcast / radio, Europe (EBU R 128) | **−23.0 LUFS** programme | ≤ **−1 dBTP** | Tolerances ±0.5 LU generally, ±0.2 LU in QC, ±1.0 LU live; radio supplement s3: production at −23, distribution interim **−20 to −16 LUFS** where metadata unused |
| Broadcast, US (ATSC A/85) | **−24 LKFS**, dialogue-anchored for long-form | −2 dBTP (per preset summaries) | Dialogue anchor: programme level set by dialogue loudness |
| Streaming originals (Netflix, for context) | **−27 LKFS ±2 LU, dialogue-gated** | ≤ −2 dBTP | Shows dialogue-gated measurement differs from full-programme |
| Audiobooks (ACX / Audible) | **−23 to −18 dB RMS** (not LUFS) per file | ≤ **−3 dB** peak | Noise floor ≤ **−60 dB RMS**; 1–5 s room tone head/tail; 192 kbps+ CBR MP3, 44.1 kHz |

Sources: https://www.hanna-eng.com/guides/podcast-editing-cleanup/ , https://lufsready.com/blog/what-loudness-should-a-podcast-be , https://lufsready.com/blog/ebu-r128-vs-atsc-a85 , https://www.levelapi.dev/loudness-standards/ , https://videonics.sk/en/articles/loudness-for-broadcast-and-streaming/ , https://www.acx.com/mp/blog/mastering-audiobooks-with-alex-the-audio-scientist , https://www.hanna-eng.com/guides/acx-audiobook-requirements/ — `index` (first also `full text`)

**Genre flag:** a *radio station* delivering broadcast-style in Europe falls under R 128 (−23 LUFS production); the same programme delivered as an on-demand podcast/stream falls under the −16 to −18 LUFS family. The sources treat these as different deliverables, not interchangeable numbers — the station must pick per outlet.

### 5. Synthetic / TTS Assembly

**Headline: published, numbers-level practice for assembling per-line TTS renders was not found.** What exists is (a) product workflows, (b) whole-conversation generators that hide assembly, and (c) the ADR/duet model in Section 2c/5b. Anything more specific would be invention.

#### 5a. What published AI-podcast workflows actually say

- **ElevenLabs + Descript (most common documented pipeline):** generate narration in ElevenLabs — in *Projects*, per segment, regenerating individual segments without touching others; for two voices, generate each speaker's segments separately — then assemble in Descript: import all files, edit by transcript, "join tracks from different speakers," cut long pauses, remove fillers/silences, reorder by dragging blocks. No join, fade, tail or inter-speaker level numbers are given. Sources: https://aivoicereview.com/blog/elevenlabs-descript-workflow and https://wandabuilds.ai/en/tutorials/crear-un-podcast-con-ia — `index`
- **Scripted two-host recipe (KitRank):** LLM writes a HOST A / HOST B script; ElevenLabs Studio project with a voice assigned to each host; then **normalise to −16 LUFS with ffmpeg**; clean with Auphonic or Descript. This is the only found workflow that states a loudness number for a fully synthetic two-host show — and it is the ordinary podcast target. Source: https://kitrank.dev/how-to/how-to-make-a-podcast-with-ai.html — `index`
- **Wondercraft:** line-level control is the selling point — editable script for every line, regenerate individual lines, adjust per-line delivery (emphasis, emotion, pauses), multi-track timeline with music beds, sound effects and **ducking (of music)**. Two-host "Convo Mode" generates dialogue; a reviewer notes scripted two-host output "sounds like good scripted radio, not like NotebookLM's eerily improvised banter." No published tail/join handling. Sources: https://www.podcaststudio.com/resources/wondercraft and https://www.wondercraft.ai/tools/text-to-podcast-generator — `index`
- **NotebookLM / Gemini Notebook Audio Overviews:** two AI hosts, banter and interjections are generated *inside* a single generation from sources — there is no per-line assembly step exposed to the producer, and Google publishes no mixing parameters. It is evidence that whole-conversation synthesis is the industry's workaround for the assembly problem, not a source of assembly practice. Sources: https://ynteractive.com/content/notebooklm-audio-overview-podcast-from-your-documents and https://easyaitutorials.com/2026/10/notebooklm-pdf-to-podcast-tutorial.html — `index`
- **Punctuation as pacing control** is the one repeatedly documented TTS-specific technique: full stops create natural pauses, em dashes shorter beats; short sentences drift less. This controls pauses *inside* a render, not joins between renders. Source: https://aivoicereview.com/blog/elevenlabs-descript-workflow — `index`

#### 5b. The transferable model: duet audiobook narration (separately recorded lines, assembled)

- Duet narration is defined by line-level assembly: each narrator reads *all* of their character's dialogue in every chapter; "it's rare for duet narrations to be recorded simultaneously in the same room; typically, each narrator records their lines separately, and then an editor splices them together in post-production." The result is explicitly compared to a radio play. Source: https://www.voiceoverherald.com/duet-dual-audiobook-narration-two-narrators/ — `index`
- The assembly work is matching: "If I have a co-narration and my co-narrator's studio is not the same volume as mine," final mastering keeps the listener "from jumping between loudness levels"; two rooms "differ in tone, so if you're doing the assembly, budget time to match both." Practitioner assembly services describe the same job: split each narrator's files by manuscript/spaces, then "match the two voices to each other with EQ and loudness control so they read as one seamless book," removing long silences, adjusting levels and applying "whatever timing the spec requires," mastering to ACX/Podium spec. Sources: https://www.voiceoverherald.com/duet-dual-audiobook-narration-two-narrators/ and https://voiceoverengineer.com/for-publishers/ — `index`
- Two-narrator production guides add: match **room tone, microphone distance and levels** before recording via back-to-back test clips; record room tone each session; bring chapters "to consistent loudness and tone without flattening either voice." Source: https://blog.humanizeaudio.com/how-to-record-an-audiobook-with-two-narrators/ — `index`

**For TTS (inference):** duet practice maps one-to-one onto per-line TTS — except that synthetic voices have no room tone or mic distance to match, so the editor must *impose* a single shared tone/EQ/level reference (Sections 2c, 4a) rather than match two real ones. No source was found describing a TTS producer trimming a render's fade-out residue tail; the station's Problem 1 appears to be a TTS-specific artefact with no published precedent, solvable only by transferring the film/podcast tail, expander and bed practices in Sections 2–3.

---

## Could not verify

- **No fixed professional dB value for backchannels** exists in the sources found. Any procedure needing a number must choose one (the evidence supports "natural level, or statically a few dB down, trimmed when repetitive") and label it a house choice, not a standard.
- **No published TTS-specific practice** for fade/residue tails at clip boundaries, per-line LUFS targets distinct from programme targets, or synthetic room-tone generation for TTS stations. Section 5 is product-workflow evidence only.
- **AES77-2023** (successor to TD1008) content was not verified; TD1008's −18 LUFS speech figure is reported as a documented, now-superseded position.
- **BBC radio-drama internal mixing guidance** is not publicly published in a form found here; BBC practice is represented only indirectly (Torcoli et al. cite BBC guidance as general — "take the music down" — with no numbers). Radio-drama numbers above come from practitioner guides, not the BBC.
- Room-tone bed levels in dBFS (−40 to −50) come from tutorial-grade guides, not standards; the *relative* figure (ambience ≥15 LU below speech, Torcoli) is the stronger citation.
- Several audioscene.org / skills-directory pages are single-author guides without named editorial review; their small numbers (1–3 dB rides, 10–30 ms fades) are used because they converge across independent sources, not on their own authority.

## Sources

All read 2026-12-23, via web index unless marked full text.

**Overlap / ducking**
- Torcoli et al., JAES 2019, background ducking — https://salford-repository.worktribe.com/preview/1488623/20711.pdf
- Film overlapping dialogue — https://audioscene.org/article/best-practices-for-editing-and-mixing-overlapping-dialogue-in-post-production/ (full text)
- Multi-actor overlapping speech — https://audioscene.org/article/how-to-edit-dialogue-for-multi-actor-voice-recordings-with-overlapping-speech/
- Radio plays / audio drama mix — https://www.audioscene.org/article/creating-a-clear-and-balanced-mix-for-multi-actor-radio-plays-and-audio-dramas/
- Descript crosstalk guide — https://www.descript.com/blog/article/how-to-edit-out-crosstalk-in-your-podcast-and-when-to-leave-it-alone
- Podcast hosts talking over each other (Descript / Podcast Host summary) — https://www.asendify.co/blog/what-to-do-when-podcast-hosts-talk-over-each-other/
- Radio drama stereo/mono staging — https://newst.ewlucm.com/article/u1u17pd7.html
- Dialogue editing rule set (breaths −8 dB etc., opinion-grade) — https://www.skillsdirectory.com/skills/gothicpixie-dialogue-editing-and-restoration

**Room tone / beds**
- What Is Room Tone? (DFI Rentals) — https://www.dfirentals.com/news/what-is-room-tone (full text)
- Room tone recording glossary — https://new-cinema.com/en/glossary/audio/room-tone-recording/
- Ambience and room tone in film sound — https://creativehut.org/library/ambience-and-room-tone/
- Purcell / Waves, Audio Repair 101 — https://img.wavescdn.com/audio-repair-101-clicks-crackles-pops
- Dialogue editing with room tone — https://www.cinematicbeat.com/blog/room-tone-dialogue-editing
- Sound design layers / bed levels — https://www.boldcine.com/university/lessons/sound-design-for-video ; https://www.markstudios.com/blog/sound-design-music-selection-for-video

**Joins, tails, timing, dynamics**
- Podcast production workflow (pauses 0.3–0.8 s, 10–20 ms splices) — https://isolate.audio/articles/podcast-audio-production (full text)
- Podcast editing & cleanup (few-ms crossfades, music 18–20 dB under) — https://www.hanna-eng.com/guides/podcast-editing-cleanup/ (full text)
- Transition audio / crossfade shapes — https://store.hollyland.com/blogs/creator-hub/make-perfect-transition-audio
- Purcell fades overview — https://ebrary.net/294467/education/overview_fades_crossfades
- Checkerboarding — https://infinitecreation.io/tutorial-dialogue-editing-cleaning-lav-boom-phase ; https://examius.com/exam/video-editing/audio-post-production/
- Turn-taking research — https://pmc.ncbi.nlm.nih.gov/articles/PMC9990513/ ; https://pure.mpg.de/rest/items/item_2259384_7/component/file_2260651/content?download=true ; https://www.evalgent.com/blog/voice-model-turn-taking-evaluation
- Gate vs expander — https://aiaudiotoolhub.com/articles/noise-gate-vs-expander-podcast-vocals ; https://tonalux.org/blog/noise-gate-expander-hysteresis-hold-time ; https://www.deskbroadcast.com/learn/noise-gate
- iZotope RX cleanup — https://soundforgepro.com/remove-background-noise-izotope-rx/ ; https://blkrip.vip/guides/izotope-rx-dialogue-cleanup/

**Loudness**
- Podcast loudness / AES TD1008 analysis — https://lufsready.com/blog/what-loudness-should-a-podcast-be ; https://lufsready.com/blog/mono-vs-stereo-podcasts
- EBU R 128 vs ATSC A/85 — https://lufsready.com/blog/ebu-r128-vs-atsc-a85 ; https://www.levelapi.dev/loudness-standards/ ; https://videonics.sk/en/articles/loudness-for-broadcast-and-streaming/
- Podcast mastering −16 LUFS — https://vocalcut.com/learn/how-to-master-for-podcasts
- Auphonic Adaptive Leveler — https://auphonic.com/help/algorithms/singletrack.html
- ACX requirements — https://www.acx.com/mp/blog/mastering-audiobooks-with-alex-the-audio-scientist ; https://www.hanna-eng.com/guides/acx-audiobook-requirements/

**TTS / duet assembly**
- ElevenLabs + Descript workflow — https://aivoicereview.com/blog/elevenlabs-descript-workflow ; https://wandabuilds.ai/en/tutorials/crear-un-podcast-con-ia
- AI two-host podcast recipe (−16 LUFS) — https://kitrank.dev/how-to/how-to-make-a-podcast-with-ai.html
- Wondercraft review / product — https://www.podcaststudio.com/resources/wondercraft ; https://www.wondercraft.ai/tools/text-to-podcast-generator
- NotebookLM Audio Overviews — https://ynteractive.com/content/notebooklm-audio-overview-podcast-from-your-documents
- Duet vs dual narration — https://www.voiceoverherald.com/duet-dual-audiobook-narration-two-narrators/ ; https://blog.humanizeaudio.com/how-to-record-an-audiobook-with-two-narrators/ ; https://voiceoverengineer.com/for-publishers/

*No page encountered instructed this research to do anything; no page instructions were followed or needed to be refused.*
