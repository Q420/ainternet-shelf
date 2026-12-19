# sync fm 6.0 — the Phonon engine swap: SCOPE AND PLAN

Written 2026-12-19 (Remmy's hand) after Ben's scope-first
correction at 15:36: "Time is no concern. Proper vs
speed. Now before you build should we scope and plan?"
The 6.0 build dispatched at 15:31/15:35 was STOPPED
before it touched anything. This paper is the build's
only basis. Nothing builds until Ben examines it and
says the word.

## The rulings this rests on (Ben's, all 2026-12-19)

- 15:14 — the complaint: "Kokoro sounds like I'm
  listening to a terminal that speaks English." Ben is
  hunting a less robotic voice.
- 15:24 — the ear test verdict (Kokoro as shipped /
  Phonon 31M Harper / Piper lessac-medium, same
  133-word paragraph): "Phonon is the clear winner."
- 15:25 — "Yes Kokoro retires outright." No fallback
  lane. Her shelf essentials go with her.
- 15:31 — "Proceed. / Today we get our radio."
- 15:35 — the source build approved explicitly (tap +
  words), after the first dispatch stopped at its gate:
  compiling Gradium's open-source runtime on this
  machine is a distinct trust step and he has taken it.
- 15:36 — scope and plan first. Proper over speed.

## §1 · What is wrong, and what this fixes

The station's voice is a robot to its owner's ear.
Kokoro is a competent flat reader; Ben has ruled her
sound unacceptable for the station he means to sell.
6.0 replaces the speech engine with Gradium's Phonon
(phonon-31m-en), the engine his ear picked blind over
Kokoro and Piper on identical text.

What this does NOT fix, named now: it does not add the
other catalogue voices or a picker (Harper only — §3);
it does not build bumpers or the character cast (his
idea of 15:29–15:31, unscoped, waits); it does not
change production, blocks, persistence, or the fill —
the 5.3 machine carries whole.

## §2 · The route (step zero, verified by inspection)

Established 2026-12-19 by read-only inspection of
Gradium's published source (github.com/gradium-ai/
xn-ptts, MIT OR Apache-2.0) during the stopped first
dispatch:

- Gradium documents an Android CPU library build
  themselves (android/README.md): Rust + cargo-ndk +
  the Android NDK via ./android/build.sh produces
  libptts_ffi.so for arm64-v8a. NO prebuilt Android
  artifact exists — source build is the only road,
  and it is the step Ben approved at 15:35.
- The C seam fits the station's seam: ptts_new(dir,
  PTTS_UNIT_CPU, "en") loads a LOCAL checkpoint folder
  (the library never downloads — the shelf law in
  their design); ptts_speak delivers float PCM via
  callback at 24 kHz mono; ptts_add_voice(h, name,
  path) registers a catalogue voice file from any
  path; ptts_set_voice selects it.
- Model: phonon-31m-en — public, Apache 2.0 (the 40M
  models are CC BY-NC, non-commercial, out of bounds
  for a sellable app), q8 weights 64.5 MB.
- Voice: Harper (gradium/phonon-voices,
  4SZHfMpw-p46Ywgs, .safetensors) — registers from
  the shelf at load.
- The runtime normalizes numbers/amounts for the
  loaded language and reads raw text with no
  pronunciation dictionary — the Writer's text is fed
  raw; Numbers.java's speech role retires with Kokoro.
- Phone fit: the arm64 build wants ARMv8.2 dotprod/
  fp16; the Galaxy S20 FE 5G (Snapdragon 865) has
  both. Gradium's Android example runs RAYON_NUM_
  THREADS=2 — the station's own thread discipline.
- Integration shape: TO BE SETTLED BY EVALUATION
  (Ben's amendment, 2026-12-19 15:38): Gradium
  supplies a Kotlin/JNA integration wrapper — it is
  assessed FIRST, before any hand-written bridge is
  manufactured. The smallest working route wins,
  theirs or ours; the decision and its evidence are
  recorded in the build report. (The weighing
  includes what their wrapper drags into a
  hand-built, no-Gradle pipeline against what a
  small JNI shim over ptts.h costs to write and
  carry.) Either way the result lands inside our
  pipeline (aapt2 → javac → d8 → zipalign →
  apksigner).
- Toolchain: Rust, cargo-ndk, Android NDK install
  under ~/workspace/toolchain/. Reachability probed:
  rust-lang, Google, PyPI, HF, GitHub all answer.
  ONE untested link: crates.io's real endpoints (a
  bare root probe 403'd; cargo's endpoints can only
  be proven at build time — plan step S2 carries it).

## §3 · Contents of the build

IN:
1. libptts_ffi.so built from xn-ptts source at a
   pinned commit, shipped under lib/arm64-v8a/.
2. A JNI shim + a PhononVoice at the existing speech
   seam: text in → 24 kHz mono PCM out, one segment
   rendered ahead into the one-slot queue, exactly as
   KokoroVoice is consumed today.
3. Harper as the voice (host; guest = same as host,
   the standing default). The drawer's VOICE section
   shows the Phonon engine and Harper honestly; the
   engine choice becomes DEVICE VOICE / PHONON.
4. Essentials: the Phonon checkpoint folder + Harper's
   voice file download ONCE to the shared shelf
   (/storage/emulated/0/syncfm-shelf) and live there
   across builds; the drawer's download action and
   status lines speak Phonon.
5. Feed the Writer's text to Phonon raw (its own
   normalization); Numbers.java leaves the speech path.

OUT (removed from the app, per "retires outright"):
KokoroVoice; the sherpa-onnx speech path and its
bundled libraries; the Kokoro essentials download;
the lexicon machinery; the 28-voice Kokoro picker.
The old Kokoro essentials folder on Ben's phone shelf
is left untouched — the app never looks there again;
deleting his files is his hand, not the build's.

NOT IN (named, so nobody builds them): the other 31
catalogue voices and any voice picker; bumpers and
the character cast; Piper; any change to production,
blocks, BlockStore, fill runs, Writer, Scout, Topics.

## §4 · The plan, in order

Pre-build (Ben's four, 2026-12-19 15:38 — nothing is
built until these stand):
- P1 · Repository inspection: our existing Android
  build and audio architecture, read and understood
  (the seam, playItem, the buffer, the drawer).
- P2 · Upstream inspection: the exact Phonon version
  pinned, its native dependencies, and the Android
  integration Gradium supplies — wrapper included.
- P3 · Integration plan: the smallest route from
  Java → Phonon → PCM → sync fm's existing audio
  output, written down before code.
- P4 · Acceptance criteria: §6 of this paper.

Guardrails (Ben, same message): no UI redesign (the
drawer change is limited to the VOICE section naming
the new engine and voice — labelling, not design);
no unrelated optimization; no premature NPU work —
the CPU route only.

Build:
- S1 · Toolchain: install Rust + cargo-ndk + Android
  NDK under ~/workspace/toolchain/. Check: versions
  recorded; nothing system-wide.
- S2 · Source build + route proof: clone xn-ptts at
  the pinned commit; run their android build; then
  PROVE speech — a host-side build of the same source
  synthesizes the ear-test paragraph, or the .so is
  exercised by the smallest honest harness available.
  If crates.io or the compile fails genuinely, STOP
  and report the wall; no substitute engine, no fake.
  Check: a .wav from the compiled runtime + the .so
  present and sized.
- S3 · The seam: the route P3 chose (their wrapper,
  or the JNI shim if the wrapper fails evaluation) +
  PhononVoice behind the existing interface;
  whole-segment renders. Check: bench harness
  renders a known sentence (incl. a bare year and a
  quantity) to plausible-duration 24 kHz PCM.
- S4 · Integration: base tree syncfm-53 → syncfm-60;
  Kokoro out per §3; drawer VOICE section rebuilt to
  speak Phonon (drawer is Remmy's-own-hands territory:
  the changes follow Ben's cleaned page's shape and
  are enumerated in the build report); identity per
  §5. Check: tree diff named file by file; production
  machinery byte-identical or seam-only.
- S5 · Benches: the 523 of 5.3 carry; Kokoro/sherpa/
  lexicon/Numbers benches retired or updated and
  NAMED; new fixtures for the Phonon seam, shelf
  resolution, and zero Kokoro/sherpa references in
  the built dex. Check: full suite green or the
  delta explained line by line.
- S6 · Delivery: APK + build report + LISTS (proposal
  out of PROPOSALS; 6.0 at the top of DONE, PHONE
  PROOF PENDING). Phone proof is Ben's (§6).

## §5 · Identity

Package ca.mrnight.syncfm33 · versionCode 26 ·
versionName 6.0.0 · drawer "sync fm 6.0" · corner
SF 6.0 · hold-music cache airport_lounge_60.mp3 ·
APK sync-fm-6.0.apk · tree apk/syncfm-60/ · build
script apk/manual/build_syncfm60.py · keystore the
standing one (password never printed) · manifest
component names fully qualified, always.

## §6 · Acceptance (Ben's terms, on his phone)

- THE MILESTONE (Ben, 2026-12-19 15:38): "a
  successful compilation isn't a successful marriage.
  We need to hear Phonon speaking through Sync FM."
  A library-side render, however clean, does not
  pass this build; Phonon heard through the
  station's own audio output does.
- Press play: the station speaks in Harper's voice —
  a person, not a terminal.
- No Kokoro anywhere: not in the drawer, not in the
  downloads, not in the sound.
- Cold play from stock still gapless (the 5.3 proof
  carries — the mouth changed, not the machine).
- A story with numbers in it reads them as speech,
  not digits or silence (Phonon's own normalization,
  his ear the judge).
- The long listen: Harper over real listening time —
  stamina, CPU, battery. UNKNOWN until he runs it;
  named here so nobody claims it early.

## §7 · What will still be wrong if this works perfectly

- One voice. The catalogue picking (10F / 10M / the
  funny bench) is done on paper only; those voices
  arrive in a later build, on Ben's word.
- No bumpers yet — the joins between stories stay
  music and silence until that scope is written.
- Harper has read 46 seconds for Ben, ever. Whether
  she holds up as a radio host across an evening is
  a phone fact this build exists to discover.
- The battery ledger reopens: a new engine means the
  5.1 power work's conclusions must be re-earned by
  listening, not assumed carried.

## §8 · The trade (Rulebook §1.6)

This build displaces: the voice-picking listening
pack (the shortlist rendered for Ben's ear) — it
waits behind 6.0, with Harper standing as host
meanwhile. It does NOT displace 5.3's phone proof,
which is Ben's to run whenever he likes; 5.3 is
already built and stands on its own. Nothing else
in flight is touched.

## Approvals on record

- The swap itself: Ben, 2026-12-19 15:31 ("Proceed").
- The source build of xn-ptts on this VM: Ben,
  2026-12-19 15:35 (tap + "Approve the source build")
  — stands, and is consumed by plan step S2 when the
  build runs under this paper.
- THIS PAPER: examined and amended by Ben,
  2026-12-19 15:38 — the wrapper-first evaluation
  (§2), the four pre-build items and the guardrails
  (§4), and the marriage milestone (§6) are his
  amendments, folded in the same hour. His message
  closes "Then build": the build runs under this
  amended paper.
