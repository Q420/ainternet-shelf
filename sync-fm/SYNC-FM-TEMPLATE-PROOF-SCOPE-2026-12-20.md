# sync fm — TEMPLATE PROOF scope (2026-12-20, ~00:05)

Ben's order, his words: "Alright see if you can build
it." — following his gate of 00:03: "Let's prove that
this can work before we get it too excited." This is
a PROOF build, not a port and not a release. Its one
question: **can the template's face drive the real
station, on Ben's phone?**

## The face

The face is the standalone template file itself —
`mockups/sync-fm-template-standalone.html`, Ben's
elements with his two graft rulings (our pause guy in
the centre; no duplicate ON AIR) — carried into the
app UNCHANGED as an asset and shown in a WebView.
No re-drawing, no re-derivation: the file that
rendered "Yeses!" on his screen is the file the app
displays. (WebView is a proof vehicle only; whether
the production face is native or stays web is a later
ruling, made with the proof's evidence in hand.)

## The bridge (the only new machinery)

A thin JavaScript↔native bridge connects the
template's existing controls to the existing station
engine. The pipeline (Scout → Producer → Writer →
Phonon) is NOT touched.

- Centre dude tap, playing → STOP (full teardown, per
  the power law; the face returns to the play-triangle
  state and the header pill reads PAUSED — the
  template's own stopped face).
- Centre dude tap, stopped → PLAY (the station starts;
  header pill LIVE).
- SKIP button → the engine's skip.
- CHANNELS sheet toggles → the real topics store
  (same two-homes discipline as 6.4: shared store when
  granted, private otherwise; the sheet opens showing
  the real topics with their real on/off state; the
  button count is the real count of topics on).
- Blend slider → the real rotation: at 0% the stream
  draws only from toggled-on topics; as the blend
  rises, stories from beyond the picks enter in
  proportion; at 100% the full catalogue is in play.
  PROOF-GRADE DISCOVER: "beyond the picks" means
  catalogue topics not toggled on — Scout's
  trend-understanding (Ben's leaning, 23:43) is NOT
  built here; the proof establishes that the slider
  can steer the mix at all.
- NOW SPEAKING → the real current headline, its real
  topic, and the source tag (MY PICK when the story's
  topic is toggled on, DISCOVER when it came from
  beyond the picks).

## One open item, with Remmy's recommendation

The template's dock has CHANNELS and SKIP only — no
SETUP, and the app's SETUP drawer is where keys and
voice live. Recommendation: the proof edits the
template first (drawing-board rule, §9 of the design
notes) — the sheet footer's left meta line ("SF
6.10.2 · LIVE SYNTHESIS") becomes a SETUP button that
opens the existing native SETUP drawer over the face.
The right meta line (voice) stays. If Ben prefers
another door, his word replaces this.

## Identity and delivery

New package `ca.mrnight.syncfm46`, versionName
6.11.0, versionCode 39, drawer label "SF 6.11 ·
TEMPLATE PROOF". Face header inside the template
unchanged. Fresh full app, attachment labelled
exactly `sync-fm-6.11.0.apk`. Keys aboard as usual
(Ben-only build). Benches: the 6.10.2 suite carried,
plus bridge pins (each control above exercised
against the engine's seams in the bench harness).

## Acceptance (Ben's phone, Ben's eyes)

1. Install; the face that opens is the template —
   the same face as the standalone file.
2. Tap the dude: she gathers, writes, and SPEAKS;
   NOW SPEAKING shows the real headline.
3. Drag the blend to 100: over the next stories, the
   mix visibly leaves the picks (DISCOVER tags
   appear). Drag to 0: picks only.
4. Open CHANNELS: the real topics stand there; turn
   one off — it leaves the rotation; the button
   count follows.
5. Tap the dude again: full stop. Tap once more:
   she starts again.

## The trade (§1.6)

This displaces, again: the Technical Breakdown new
edition. Alex's findings 1–2 stay parked under Ben's
23:20 ruling (accepted as-is; fix-if-needed). The
6.10.2 app remains the steady working model on his
phone throughout — the proof is a separate package
and replaces nothing.

## Governing record

Design notes: PROGRAMME-DESIGN-NOTES-2026-12-19.md
§§1–9 (channels window, blend slider, trend leaning,
subreddit channels as future scope — NOT in this
proof, fixed-dial ruling, template-first route, the
two graft rulings, proof-before-excitement gate,
template-as-drawing-board). Template:
mockups/sync-fm-template-standalone.html (Ben's HTML,
Tailwind compiled in, graft applied, standalone
verified on his screen 00:03 — "Yeses!").
