# sync fm 6.10.2 — build report (2026-12-19)

Scope: SYNC-FM-6.10.2-SCOPE-2026-12-19.md (shelved
153990ea) — icon replacement, Ben's order of
2026-12-19 23:25 MST — plus the AMENDMENT,
SYNC-FM-6.10.2-AMENDMENT-FACE-FIT-2026-12-19.md
(shelved e9caf6af), Ben's order of 23:26 while the
build was in flight. Two items; everything else is
6.10.1 exactly.

**Rebuild note, plainly:** this build script's
first run produced the icon-only APK. The amendment
arrived before delivery, and per its brief the APK
was rebuilt with the amendment included. The shipped
APK below is that rebuild.

## The APK

- builds/sync-fm-6.10.2.apk — **71,274,355 bytes**,
  md5 **529f3865a7ec30383bd6751d3a26872c**.
- Package `ca.mrnight.syncfm45`, versionCode 38,
  versionName 6.10.2 (aapt2 badging verified).
- Signer SHA-256
  `497a1704232fe11a85c0963a85bbb2082e806d6f83ec0aa0d26fd1bf10cf97dd`
  — the standing Slice 0 keystore.
- Ben's keys aboard as `assets/embedded-keys.txt`,
  142 bytes inside the finished APK (size only,
  never opened).
- Tree diff vs syncfm-6101: exactly four files —
  MainActivity.java, SetupDrawer.java,
  PlaybackService.java (identity lines and, in
  MainActivity, the face-fit change), and
  res/drawable-nodpi/ic_launcher_fg.png.

## Item 1 · The icon (the scope's one item)

Ben's upload (~/workspace/user/files/1000006457_28_2n2x.png
— JPEG data under a .png name, 1234×1274, RGB)
becomes the launcher icon.

- Before: the foreground was the standing smiley
  icon, a 1024×1024 RGBA PNG.
- The artwork was measured first: corners pure
  black (0,0,0); the dial-plus-glow bounding box
  centred at (614, 621) in the 1234×1274 frame —
  the dial is centred, as the scope says. It was
  padded symmetrically to 1274×1274 on its own
  black ground (seamless — the ground is the pad
  colour), resized to 1024×1024, and written as a
  true PNG (1024×1024, 8-bit RGBA, 644,713 bytes)
  at the existing foreground's path and
  dimensions. Ben's composition is preserved
  exactly; nothing was cropped.
- After: `res/drawable-nodpi/ic_launcher_fg.png`
  carries Ben's dial. The adaptive-icon XML is
  unchanged — same structure, foreground
  `@drawable/ic_launcher_fg` over background
  `@color/ic_launcher_bg`, and the declared
  background stands at #040406
  (res/values/ic_launcher.xml). No XML change was
  needed: the existing foreground's dimensions
  and format were already 1024×1024 PNG. The
  foreground is opaque, so the art's black ground
  and the icon are one.
- The in-app face is NOT touched by this item:
  the living pause-face is drawn in code and
  stands exactly as 6.10.1 drew it.

**Receiving-end verification (required by the
scope):** the icon resources were extracted from
the FINISHED APK (the foreground rides at
res/drawable-nodpi-v4/ic_launcher_fg.png,
1024×1024 RGB, 556,452 bytes — aapt2's lossless
re-encode), composited over the declared
background #040406, and compared against an
independent derivation of Ben's upload (squared
on black, 1024×1024):

- Overall mean absolute difference: **0.000**.
  Worst 128px-block MAD: **0.000**. The rendered
  icon is pixel-identical to the derivation.
- Region samples (render vs reference, identical
  at every point): corners (0,0,0); left bar
  (240,244,254); right bar (241,245,254); smile
  (154,159,171); top tick (21,69,115); left arc
  (5,35,72); right arc (26,23,75); bottom arc
  (16,18,66).
- The render was also read with eyes: the
  blue-to-violet dial ring with its tick marks on
  black, the white pause-face — two bars and the
  smile — centred inside it. It is plainly Ben's
  artwork. The render stands at
  SYNC-FM-6.10.2-ICON-RENDER.png beside this
  report.

## Item 2 · The face fits (the amendment)

Ben's evidence: on 6.10.1 the NOW SPEAKING
headline clips at the screen's bottom edge and
the bottom corners stand off-screen. The fix is
the FIT, not a scroll: the dial becomes the
face's flexible element.

In MainActivity (syncfm-6102, the ring's
construction, ~lines 208–228):

- The ring's LayoutParams change from the fixed
  square (ringSize, ringSize) to
  (ringSize, 0, weight 1f): a weighted height
  taking the vertical space the other rows do
  not use. The width keeps the designed 250dp,
  so the drawn dial never exceeds its size; the
  wrapper's gravity (CENTER_HORIZONTAL) and top
  margin (26dp) stand as they were.
- The floor: `ring.setMinimumHeight(180dp)` —
  the dial never falls below ~180dp.
- RingView is unchanged, and it already draws
  the centred min-square the fit relies on:
  `S = min(getWidth(), getHeight())`, centred on
  the view — so the pause-face scales with the
  ring, proportions intact, at whatever size the
  screen affords.

**One deviation, stated plainly:** the face
already carried a weighted spacer below the
stops row (an empty View, height 0, weight 1f),
which the amendment paper's code reading did not
list among the rows. Left standing, it would
have split the leftover space with the dial —
on Ben's phone the dial would have landed near
half the afforded height, below the amendment's
own ~180dp floor, and the face would still not
have fit as designed. The spacer is removed:
the dial replaces it as the flexible element,
which is the amendment's mechanism in its own
words ("Its wrapper takes the vertical space
the other rows do not use"). No content row was
removed, resized, reordered, or re-spaced. The
shipped-source diff against syncfm-6101's
MainActivity is confined to three places: the
identity line (166), the ring's construction
block, and the spacer's removal — verified by
diff and pinned in FaceFitBench.

Everything below the face is 6.10.1 untouched:
the pipeline, the cascade, the fifteen topics,
the one-time history wipe (its flag key carried
unchanged — the wipe is per-package and this is
a new package, as in every build of this line).

## Benches

**814 PASS / 0 FAIL** — the 6.10.1 suite (777)
carried, with the identity pins in FaceliftBench
§6 moved under a named rework header (SF 6.10.2,
VERSION 6.10.2, airport_lounge_45; its check
count unchanged at 31), plus two new benches:

- **FaceFitBench (15 checks):** the weighted
  wrapper params read off the shipped source;
  the fixed square gone; the weighted claim
  standing exactly once; the 180dp floor; the
  designed 250dp width; the wrapper's gravity
  and margin standing; the old spacer absent;
  the title's, pill's, stops row's and bottom
  corners' spacing pinned at their standing
  values; RingView's centred min-square drawing.
- **IconBench (22 checks):** the shipped
  foreground is a true PNG at 1024×1024; the
  adaptive wiring and the #040406 background
  stand; the foreground matches an in-bench
  derivation of Ben's upload (overall MAD 0.16
  ≤ 10; worst block MAD 0.49 ≤ 25 — the small
  residue is Java's bicubic against the build's
  Lanczos resample, two roads to the same
  picture); and the picture's identity sampled
  on the shipped image itself — black corners,
  white bars, the smile, the blue top tick, the
  blue-to-violet arcs.

One bench-authoring slip, disclosed: FaceFitBench's
first run failed its own weighted-height check on
a phantom space in the bench's needle (the source
normalises to "1f);" with no space before the
paren). The bench was corrected and the suite
re-run whole; app sources were untouched for it.
First run: 813 PASS / 1 FAIL (the bench's own).
Final: **814 PASS / 0 FAIL**, output at
bench-6.10.2-2026-12-19/bench-output-6.10.2.txt.

## Identity lines, as shipped

Face corner "SF 6.10.2 · LIVE SYNTHESIS"
(MainActivity.java:166); drawer build line
"BUILD 6.10.2 · VERSION 6.10.2"
(SetupDrawer.java:763); hold-music cache name
airport_lounge_45.mp3 (PlaybackService.java:1352).

## Shelved

- sync-fm/build_syncfm6102.py — commit
  35512ee5b57685136ab82859926044e7e495386a.
- This report — sync-fm/SYNC-FM-6.10.2-BUILD-REPORT-2026-12-19.md
  (its commit SHA rides in the delivery note, as
  a file cannot contain its own).

Nothing was sent to Ben by the builder; the
syncfm-6101, syncfm-610 and syncfm-69 trees,
MEMORY.md and SYNC-FM-LISTS.md are untouched.
Phone proof is Ben's, per the scope and the
amendment: the icon on his home screen, and the
whole face — bottom corners and all — standing
on one screen.
