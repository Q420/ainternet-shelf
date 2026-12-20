# sync fm 6.10 — scope (2026-12-19, Ben's words 22:58–22:59)

Ben's name for this build: **the facelift** — "the
cleanup on the front page that we just discussed"
(23:01). No visual redesign is in this scope; the four
items below are the whole of it.

Ben, on the steady 6.9 model, in his own words: "remove
anything from the setup page that was old mechanics you
know what I mean. Uh let's get rid of the uh diagnostics
on the home page. I want to make stop an actual button
and I want to make the categories mobile friendly.
Because right now they're tiny little boxes it's
impossible to click with my giant thumb." And his
refinement, one minute later: "Diagnostics can be
somewhere in the setup page."

Four items. Nothing else moves: the pipeline, the
cascade, the voices, the topics system, the register —
all exactly as 6.9, the steady working model.

## 1 · The diagnostics leave the face, and live in SETUP

The diagnostic line under the pill (the C<n> X:… TOLD …
SPK … readout, aboard since 6.7) comes off the home face
whole. The readout itself moves into the SETUP drawer:
card 04 gains a "Diagnostics" block carrying the same
mono text, refreshed while the drawer is open. The Diag
counters keep counting (they cost nothing); only the
display moves, from the face to the drawer. Removing the
line also frees a row of face height — see §5.

## 2 · STOP becomes an actual button

Read from the 6.9 code: SETUP and SKIP are bordered
buttons; STOP is a bare text label — no border, no
background, no height. That is why it doesn't feel like
a button: it isn't one. In 6.10 STOP is built exactly
as the other two are built — the same button chrome,
the same size, one of three identical controls in the
row (Ben's correction, 23:00: "Make the button
identical to skip and stop I mean whatever the other
two buttons are" — the other two being SETUP and SKIP;
no special emphasis, no different treatment). Its
action does not change: STOP is still the full stop,
the power law, all processes down.

## 3 · The categories become thumb-sized

Read from the 6.9 code: a topic's on/off switch is a
13sp glyph with 4dp of padding — a target of roughly
20dp — and the label under it is 10sp. Ben: "tiny little
boxes it's impossible to click with my giant thumb."
In 6.10 each topic stop becomes a proper touch tile:
the tile stands at least 56dp tall; the on/off box gets
a touch area of at least 48dp; the label grows to 12sp.
Both existing actions survive, on their own zones: the
box toggles the topic in or out of the stream; the tile
steers. Nothing about what the taps DO changes — only
that a thumb can land them.

## 4 · SETUP loses its old mechanics

The drawer audited card by card against the 6.9 code.
What is old, and goes:

- **The DOWNLOAD ESSENTIALS · 65 MB button (card 01).**
  A leftover of the download era. Since 6.4 the
  essentials and all 32 voices ride inside the app and
  are adopted from the build itself at first start;
  6.9 made that the only path onto the air. The button
  and its wiring come out; if the download machinery's
  only caller was that button, the machinery comes out
  with it (the builder proves the orphaning by grep
  before removing, and a bench pins the absence).
- **The download-era wording in card 04.** The two
  "Shared voice storage" notes describe downloading
  voices onto the shelf — the old mechanic in prose.
  They are rewritten to say what the file-access grant
  is actually for now: the story register and the
  listener's topics file. The GRANT FILE ACCESS button
  and the register view stay — both are live mechanics.

Considered and KEPT, by name, so the audit is visible:
the guest-voice section (the bulletin is a live
mechanic — every third block carries one, in the guest
voice); the keys file and pasted keys (the live key
routes); TEST NVIDIA LANE (a diagnostic, and diagnostics
live in SETUP now, per Ben's refinement); the model
status line (current readiness, not a mechanic).

## 5 · What this build does not settle

The face-fit question from 22:42 (the bottom of the
face off Ben's screen) is NOT in this scope. §1 removes
a full row from the face's height, which may cure it;
the honest check is Ben's screen after this build. If
the bottom still falls off, the fit-versus-scroll
choice comes back to Ben with that evidence.

## 6 · Identity, benches, delivery

- Tree copied from syncfm-69; package
  `ca.mrnight.syncfm43`, versionCode 36, versionName
  6.10.0; drawer/header line "SF 6.10 · LIVE
  SYNTHESIS"; hold music asset renamed
  airport_lounge_43.mp3 by the standing pattern; APK
  `sync-fm-6.10.apk`; Ben's keys aboard as
  assets/embedded-keys.txt (142 B, presence/size only).
- Benches: the 6.9 suite carried; new benches pin §1
  (no diag readout in MainActivity's face; the readout
  present in the drawer), §2 (STOP built with the
  button chrome at the row height), §3 (the stop tile
  and box minimum sizes), §4 (no download button, no
  download-era wording). Every removal grep-verified.
- Delivery: straight to Ben's phone in chat on the
  build's landing, attachment labelled exactly
  `sync-fm-6.10.apk` — this build is face work; its
  proof is his thumb and his eyes, and the WasmDroid
  guest cannot judge it (and cannot run Phonon at all,
  per the 6.9 room finding). The pipeline it rides on
  is the phone-proven 6.9.

## The trade (§1.6)

This build displaces nothing scheduled. The Technical
Breakdown update (owed since 17:54) remains owed after
it. Alex's three findings remain open and untouched.
