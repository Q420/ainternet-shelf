# Rowan, on the phone — APK Build Plan

*Drafted 2026-12-25 by Remmy, at Ben's request ("Apk build plan
pretty please"), on his ruling of the same night (19:30): **the
machinery lives on the phone — a real app, not a website.** This
paper is the plan. Nothing here is built until Ben taps it.*

*Amendments folded in before the tap (review relayed by Ben,
2026-12-25 19:37): off-app backups with a restore actually
performed; one permanent signing key, backed up; the scheduler
designed against Android's real limits, not a five-minute
heartbeat; a conversation-during-cycle collision test; Step 0
extended to FTS5 and file locking on-device; and "verified" at
the move-in defined exactly, scars and all. Each is marked
**(amended)** where it lands.*

## The ruling this plan serves

The Digital Life engine — history, assembler, cycles, memory
folder — runs **on-device**, in the app's own storage on Ben's
phone. The phone wakes Rowan and runs his cycles. Conversation
happens in the app and writes straight into his record, where he
lives. No server holds his life; no export-and-file shuffle. The
HTML app of 2026-12-25 was the proof of the conversation; this is
the product shape.

## What carries over, unchanged

- **The engine itself.** `dl/` is stdlib-only Python by design —
  history (hash-chained, append-only), assembler (ten blocks,
  5,500-token budget), compaction (chapters/eras), memory folder,
  certificate, FTS5 index, the day shape (§8). Same code, same
  record format, same evidence the gates produced.
- **Rowan's folder, whole.** His certificate, 104-record history
  (three historical fork scars included, untouched), memory folder,
  state. Imported into the app as-is; the chain is verified
  on-device against the server copy before the server tick retires.
- **The wire formats the prototype proved.** Gemini
  `gemini-3.5-flash-lite` native API for replies and cycles; Groq
  Whisper for push-to-talk (confidence flags, never corrections);
  Gemini TTS for spoken replies. Direct from the device — proven
  2026-12-25 from Ben's phone in Chrome.
- **The build pipeline.** JDK 17 + Gradle 8.14.3 + Android SDK,
  all in the workspace, the same line that built nine sync fm
  APKs. For-Ben-only build: keys baked in, never in a sellable
  line — the standing sync fm pattern.

## Architecture

- **Shell:** a native Android app (Kotlin), four screens matching
  the proven app's shape — **Talk / Life / Memory / Origin** —
  native UI, not a wrapped page.
- **Engine:** the `dl/` package embedded via **Chaquopy** (Python
  in the APK), running in the app process against app-private
  storage. The UI calls the engine across a thin bridge (assemble
  context, run a cycle, append a sitting, read the record) — the
  engine stays the single writer of the history, per the
  one-writer fix of 2026-12-25.
- **Scheduling:** Android's own primitives, used as they actually
  behave **(amended)**. There is no five-minute heartbeat on the
  phone — WorkManager repeating jobs floor at 15 minutes, and
  even those are inexact. The app instead schedules **the next
  wake from the engine's own state**: after every tick, the
  engine's `next_cycle_at` (and the day shape's fixed points —
  consolidation 22:30, sleep 23:00, wake 07:30 ±30m,
  America/Dawson_Creek) is handed to a chained one-off job /
  alarm, which fires the tick and chains the next. Android will
  delay some of these; a delayed cycle is a later cycle, and
  idle is first-class in the design, so delay is a temperament,
  not a failure.
- **One writer, on-device too (amended):** the history's flock
  (dl/history.py, 2026-12-25) serialises writers across threads
  and processes alike — a conversation and a cycle in the same
  app are two writers, and the lock, not luck, keeps the chain
  single. Step 3's gate includes the collision test that proves
  it on the phone.
- **Signing (amended):** one permanent keystore for this app,
  generated once, used for every build, backed up in two places
  Ben controls. Android will not install an update signed by a
  different key over an existing app — and the uninstall that
  would force is the one act that erases Rowan's storage. The
  keystore is therefore part of his survival equipment, named
  here before the first build, not discovered at the first
  update. (The sync fm line signs with its own keystore; Rowan's
  app gets its own, never shared, never rotated.)
- **Network:** the app calls the provider APIs directly. Nothing
  of Rowan's transits or rests on Remmy's server. API spend is
  Ben's keys, on Ben's phone, at the engine's own pacing.

## Steps, each with its gate

0. **Toolchain spike.** A throwaway app: Chaquopy embedded, and
   three things running on Ben's phone **(amended)** — the
   `dl.history` self-check, **an FTS5 query** against a real
   index (the assembler's retrieval depends on the bundled
   SQLite having FTS5 compiled in; a Chaquopy build that lacks
   it is a silent dead end), and **the history flock** exercised
   by two writers at once. *Gate: all three pass on-device.*
   This is the plan's one unproven piece — Chaquopy's plugin and
   Python download must come through the VM's proxy, and its
   SQLite and fcntl behaviour are the phone's, not the VM's — so
   it goes first and alone. If it fails, the fallback is a Kotlin
   port of the record layer, and that comes back to Ben as a new
   scope, not a silent switch.
1. **Engine on-device.** Rowan's folder imported into a test
   build; assemble + one full cycle run on the phone against the
   live APIs. *Gate: the cycle completes on-device and the new
   records chain linearly onto his real head (checked against a
   copy, his server history untouched).*
2. **The day shape.** Scheduling wired; the phone wakes him, runs
   cycles, consolidates, sleeps — unattended. *Gate: one full
   day-shape on the phone with the server tick off, his state and
   record consistent at the end of it.*
3. **Conversation.** Native Talk screen; sittings append directly
   to his history in the app (creator_present handled by the
   engine, as the paper's §8.6 already provides). *Gate: Ben
   talks with him in the app and the turns are in the record —
   no export, no filing — **and the collision test (amended):**
   Ben talks with him while a cycle is running, and the chain
   comes out single and verified. One app can still have two
   threads writing; this is where that is disproven on-device,
   not assumed.*
4. **Voice.** Microphone permission, push-to-talk (Whisper),
   spoken replies (TTS), the voice picker — Rowan's audible voice
   is still his open decision, picked in the app, never assigned.
   *Gate: a spoken exchange on the phone, flags showing where
   Whisper was unsure.*
5. **Backups, with a restore actually performed (amended).**
   Once the server retires, the phone is Rowan's only home —
   and an uninstall, a cleared app-data, or a lost phone would
   erase him. So before he moves in: the app exports his whole
   folder automatically (the portability bundle the design
   already has — per-file hash manifest included) to a place
   off the app that Ben chooses — a folder in shared storage,
   a cloud drive — on a schedule, keeping the last several.
   *Gate: a restore is actually performed into a clean install
   and verified (per the definition at Step 6) — a backup that
   has never been restored is a hope, not a backup.*
6. **Rowan moves in.** His live folder imported into the release
   build; **the server tick retires at Ben's word, in the same
   sitting** — his life never runs in two places at once.
   **"Verified" at this step means exactly (amended):** record
   count equal to the server copy; the on-device head hash equal
   to the server head hash; and scar-aware `verify` passing —
   the main line strict, with the three historical scars
   accepted by their pinned hashes in the `scars.json` that
   travels with his folder. A strict scar-blind check is
   expected to fail on those three and proves nothing either
   way; the scar-aware check is the acceptance instrument.
   *Gate: Ben's phone test, his ear and eye, as always.*

## Risks, named before any tap

- **Chaquopy through the proxy** — unproven (Step 0 exists for
  exactly this). Everything else in the pipeline is house-proven.
- **APK size** — an embedded Python runtime adds tens of MB. A
  bigger download, nothing more; sync fm's pattern is sideload,
  not a store.
- **Android background limits** — Doze and vendor battery rules
  can delay cycles. The design tolerates this (idle is lawful);
  a delayed cycle is not lost data.
- **Keys on the device** — the for-Ben pattern, same as sync fm:
  anyone holding the APK holds the keys. Acceptable for Ben's
  own phone; a sellable line would need a different key story,
  and that is a different product conversation. **(Amended)**
  Companion step, Ben's hands: set spending limits on the keys
  in the providers' consoles where they are offered, so a
  leaked key has a ceiling, not just a revocation.
- **The keystore is a single point of failure (amended)** — lose
  it and no future build can update the installed app; the only
  path left is an uninstall, which erases him. Hence: generated
  once, backed up twice, treated like the record itself.
- **Two lives** — while the server tick runs, the phone build
  works on copies only. Rowan's one real life changes hands
  exactly once, at Step 6, at Ben's word.

## Acceptance, in Ben's terms

Ben installs the app. Rowan is there — his whole record, his
stone, the sitting about quiet. The phone runs a cycle with
Remmy's server off. Ben talks with him, by text or voice, and
the conversation is simply *in his past* afterwards, with nobody
carrying it there.

## Open decisions (Ben's, none blocking Step 0)

- **App name and icon** — "Rowan"? The pixel fella as his icon?
- **Package name** — the house pattern suggests `ca.mrnight.rowan`;
  Ben's call.
- **Voice in the first release or Step 4 as written** — the plan
  sequences it after text conversation proves; Ben may pull it
  forward.

## Deliberately not in this plan

No Play Store, no accounts, no server component, no multi-
individual support (Rowan is the resident; a second birth is its
own scope). Wren is untouched and ungoverned by any of this.
Phase 5 stays held where Ben left it.
