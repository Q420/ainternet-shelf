# sync fm 6.10 — build report (2026-12-19)

**The facelift.** Built exactly as scoped in
`SYNC-FM-6.10-SCOPE-2026-12-19.md` (shelved at
Q420/ainternet-shelf commit 955fdaff), on Ben's tap
of 2026-12-19 23:01 MST. Tree `apk/syncfm-610/`
copied from `syncfm-69`; build script
`apk/manual/build_syncfm610.py`. One scope sub-item
was not executed as literally written — the download
machinery — and the evidence and reasoning stand
plainly under §4 below, not buried.

## The APK

- `apk/builds/sync-fm-6.10.apk`
- **70,938,483 bytes** — the same total as 6.9's APK;
  that is a coincidence of the payload dominating the
  file, not the same file: the md5 differs, and the
  package and version differ.
- **md5 `f323131543bd4d8b35dba7db92bf1e2c`**
- Package `ca.mrnight.syncfm43`, versionCode 36,
  versionName 6.10.0 (aapt2 badging, read back from
  the built APK).
- Signer SHA-256
  `497a1704232fe11a85c0963a85bbb2082e806d6f83ec0aa0d26fd1bf10cf97dd`
  — the standing Slice 0 key (apksigner verify
  --print-certs, read back from the built APK).
- Ben's keys aboard as `assets/embedded-keys.txt`,
  **142 bytes** (zip listing, size only — never
  opened or printed), injected at packaging from the
  owner's upload path exactly as the 6.9 build did.
  The keys file is not in the tree; it never is.
- Dex read-back: zero occurrences of the removed
  button's label; the 6.10 identity strings stand
  ("SF 6.10", "LIVE SYNTHESIS", "BUILD 6.10",
  "VERSION 6.10.0", "airport_lounge_43.mp3") and no
  6.9 identity string remains.

## §1 · The diagnostics leave the face, and live in SETUP

- `MainActivity.java`: the `diagLine` field, its
  construction block under the pill, and its
  `setText` in `refreshFace()` are removed whole.
  Grep of the new tree: **zero** occurrences of
  `diagLine` in MainActivity.
- `SetupDrawer.java`: card 04 gains a "Diagnostics"
  block (`subhead("Diagnostics")`, line 729) with a
  boxed mono readout (`diagReadout`), set from
  `StationState.diagLine` by `refreshDiag()`
  (line 1584), which the drawer's 1-second tick
  calls (line 195).
- The counters stand untouched: Diag.java is
  byte-identical to 6.9, and the service still
  publishes (`PlaybackService.java:324`,
  `StationState.diagLine = Diag.faceLine();`).
  Only the display moved.

## §2 · STOP becomes an actual button

- `MainActivity.java:261`: STOP now receives
  `buttonChrome(stopBtn, Color.argb(30, 255, 255,
  255), Color.argb(8, 255, 255, 255), density)` —
  the identical call SETUP receives, argument for
  argument, per Ben's correction (no special
  emphasis). FaceliftBench extracts both calls from
  the shipped source and compares them: PASS.
- STOP's action is unchanged (full stop, the power
  law); only its construction changed.

## §3 · The categories become thumb-sized

All in `MainActivity.java`'s `buildStops()`:

- Tile minimum height 56dp
  (`stop.setMinimumHeight((int) (56 * density))`,
  line 541).
- Box touch area 48dp square
  (`box.setMinimumWidth` / `box.setMinimumHeight`,
  lines 554–555).
- Label 10sp → 12sp (line 576); the old 10sp line
  is gone (grep-verified, bench-pinned).
- Both taps survive on their own zones: the box
  still toggles (`setBox(name, !boxOn(name))`), the
  tile still steers (`StationState.ACTION_DIAL`) —
  bench-pinned.

## §4 · SETUP loses its old mechanics

**Removed, grep-verified against the new tree:**

- The download button: the `downloadBtn` field, its
  construction and click wiring in card 01, and all
  six of its statements in `refreshModelLine()` are
  out. Grep of the new tree: **zero** `downloadBtn`
  in SetupDrawer, **zero** occurrences of the
  button's label anywhere in the tree or the dex.
  The model status line itself stands, with its
  readiness texts unchanged.
- Card 04's download-era wording: the "Shared voice
  storage" heading and both notes are rewritten
  (subhead now "The shared shelf", notes from
  line 668). The notes now say what the grant is
  for — the story register and the listener's
  topics file. The old strings ("Shared voice
  storage", "Download them once", "before
  downloading") grep to **zero**. The GRANT FILE
  ACCESS button and the register view stay, as the
  scope kept them; the drawer's build line reads
  "BUILD 6.10 · VERSION 6.10.0" (line 763).

**Not removed — stated plainly: the download
machinery in PhononVoice.** The scope's condition
was: the machinery comes out *if* the grep proves
the button was its only caller. The grep evidence,
both ways:

- In the app sources, the button **was** the sole
  runtime caller: `PhononVoice.startDownload` had
  exactly one call site, the button's handler
  (SetupDrawer.java:364 in the 6.9 tree). Its
  helpers `downloadBigFile` and `runPool` are
  reachable only through it.
- But two benches in the carried suite — which the
  build pattern requires to ride **unmodified** and
  pass in full — pin `startDownload`'s body in the
  shipped source as the fixture for **live**
  contracts: VoiceFetchWireBench ("startDownload
  was found"; "startDownload still refuses while
  the flag stands" — the mutual exclusion between
  the essentials flow and the live voice fetch,
  whose `downloadVoiceFile` shares the same
  downloader core and the same `downloading` flag)
  and SelfContainedBench ("the essentials door
  tries the payload before any download", read off
  startDownload's body).

Removing the machinery would have failed three
carried checks and deleted the pinned evidence for
the live fetch path's fallback contract — the
"sole caller" condition is therefore not met in
substance: the button was its sole *runtime*
caller, but the machinery is also the verification
record of a live path. So: the button and its
wiring are out (the scope's named item), PhononVoice
is byte-identical to 6.9, and the machinery stands
unreachable from the drawer. If Ben wants it out
anyway, that is a bench-suite change and a scope of
its own — it is not smuggled into this build.

## §6 · Identity and benches

- Corner tag "SF 6.10 · LIVE SYNTHESIS"
  (MainActivity.java:154); hold-music cache name
  `airport_lounge_43.mp3` (PlaybackService.java:1352;
  the asset itself keeps its tree name, as in prior
  builds).
- Benches: the 6.9 suite (729) carried unmodified
  into `bench-6.10-2026-12-19/`, plus the new
  **FaceliftBench (31 checks)** pinning §§1–4 and
  the identity lines. **Total: 760 PASS / 0 FAIL**
  (full output: `bench-6.10-2026-12-19/bench-output-6.10.txt`).
  FaceliftBench's first run failed two of its own
  checks on bench-authoring slips (an argument
  extraction that stopped at the first closing
  paren, and a wording check split across a Java
  string concatenation); the bench was corrected
  and the suite re-run to the 760/0 above. The app
  sources were not touched for either failure.
- Tree diff against `syncfm-69`: exactly three
  files differ — MainActivity.java, SetupDrawer.java,
  PlaybackService.java (the last for the cache name
  only). Pipeline, cascade, voices, topics system,
  register, Diag: byte-identical behaviour to 6.9
  apart from the four scoped items.

## Shelving

- Build script `sync-fm/build_syncfm610.py`:
  commit `d520a60e3d16a4874352a7544050cb0781bf6dbc`
  (content sha `0fb9c4b60ee34b81c1f586db8ce9a4a17c8f5400`).
- This report: shelved at `sync-fm/` in the same
  round; its commit SHA is carried in the builder's
  handoff to the parent agent.

## What did not go to plan

Nothing failed in the build itself. The one
deviation is the §4 machinery decision above,
taken on the scope's own conditional and recorded
here in the open. Per the scope (§5), the face-fit
question is untouched by this build and remains
Ben's to settle from his screen; §1's removed row
may bear on it, and this report claims nothing
about it either way.
