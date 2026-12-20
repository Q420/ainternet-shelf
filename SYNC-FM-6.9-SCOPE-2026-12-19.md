# sync fm 6.9 — Phonon is the voice (scope paper)

**Authority:** Ben's standing word of 2026-12-19 21:24 MST — "Do whatever you think is going to get us a working radio" — and his ruling of the same evening (18:19, restated 21:56): the device voice's removal was agreed and held only until the pipeline worked. The pipeline works (6.8 room run: 21 stories written, the cascade answering). This is the held scope, now due.

## 1 · What the evidence says

- **Writing is cured.** 6.8 in the room: `X:OK`, `nvL=159w`, **TOLD 21, LOST 0**. The Writer starvation is over.
- **Speech never engaged in the guest, and the code says why** (PlaybackService, 6.8 tree, read 2026-12-19 22:00): the engine preference defaults to `"device"` (line 582) — Phonon becomes the path only after a voice is picked in SETUP. Every room run is a fresh install run play-only, so Phonon was never switched on in the room. And the device path is Android's system TTS, gated on `ttsReady` (line 858), set only when a system TTS engine reports ready — the bare LineageOS guest has no TTS engine aboard, so that gate can never open in there. On Ben's phone both paths have real engines; in the room the default path is an empty chair.
- Ben, 21:56: *"It's never run on Phonon because your agent doesn't click Phonon — device voice is the default — and remember we scoped removing it. I don't even know why it's still there."* He's right on all three counts.

## 2 · The change

1. **The device voice is removed, whole.** Android TTS, `pump()`, the `ttsReady` gate, the device-side bridge line, and the number-expander's device-side duty — all of it goes. (Phonon normalises numbers herself; the expander's Phonon-side non-use is already the standing design.)
2. **The engine preference is removed.** No `engine` pref, no default to fall into. **Phonon is the voice from the first second of every install.** If the model is not yet ready, the station waits and the face says so — it never falls back to a system voice that may not exist.
3. **Engine failure has no fallback voice anymore, so it waits honestly:** if the Phonon engine cannot be built, the face names it (PHONON FAILED), production continues, and the render loop retries the engine build as segments arrive instead of dying or degrading. No silent substitution, ever.
4. **The out-of-box voice is the engine's standing host pick** (the floor voice the engine already carries), changeable in SETUP as today. A cold install, play pressed, nobody visits SETUP: she speaks in a station voice.

Nothing else changes. The 6.8 lane cascade stands. The diagnostic instrumentation stays aboard — it is still the proof instrument, and this build's room proof is read off the same line (SPK must climb).

## 3 · Acceptance

- **Benches:** benches covering the removed device path are removed or rewritten, every change named in the build report; benches covering Phonon start-up are extended to prove there is no start state in which a non-Phonon voice can speak. All other benches pass as they stand.
- **The room run (WasmDroid, Ben's rule: same window, same emulator; play once, NO visit to SETUP):** the corner reads **PHONON · \<voice\>** from the start, production writes (X:OK, TOLD climbing), and **SPK climbs** — segments reach speech with nobody picking anything. Audio heard in the room is welcome but is not the bar; SPK is.
- **Then Ben's phone:** on a passed room run, the APK is offered to Ben the same night under the standing delivery rules. His phone is the final ear.
- **Identity:** package `ca.mrnight.syncfm42`, versionCode 35, versionName 6.9.0, drawer tag "SF 6.9 · LIVE SYNTHESIS", APK `sync-fm-6.9.apk`. Keys aboard as standing (presence/size only).

## 4 · What this is not

Not a redesign. Alex's three open findings stay open. The diagnostic readout stays until the station is proven on Ben's phone. If the room run shows Phonon itself failing in the guest (engine build errors under the guest's emulation), that is a new, named finding — reported, not papered over with a fallback.

---

*End of paper. Governing evidence: SYNC-FM-6.8-ROOM-RUN-2026-12-19.md and the PlaybackService code read of 2026-12-19 22:00 MST.*
