# sync fm 6.10.2 — scope (2026-12-19, Ben's order 23:25)

Ben uploaded a new icon — the dial ring in blue and
violet, the pause-face smiling inside it — with the
words: "Icon replacement ❤️"

One item. This build is 6.10.1 with its launcher icon
replaced by Ben's artwork, and nothing else changed.

## 1 · The icon

Ben's image (uploaded 2026-12-19 23:25, held at
~/workspace/user/files/1000006457_28_2n2x.png — JPEG
data under a .png name, 1234×1274) becomes the app's
launcher icon. The current wiring is an adaptive icon:
@mipmap/ic_launcher with a foreground at
res/drawable-nodpi/ic_launcher_fg.png. The artwork is
squared on its own black ground (the dial is centred;
the ground is black, so the squaring is seamless),
set as the foreground at the existing foreground's
dimensions, over the black background the adaptive
icon already declares. The in-app face is NOT touched
— the living pause-face on the station's face is drawn
in code and stays exactly as it is; this is the
launcher icon only.

Verification: the icon is pulled back out of the
finished APK and compared against Ben's upload — the
receiving-end check this build line has used since
1.2.

## 2 · Identity, benches, delivery

- Tree copied from syncfm-6101; package
  `ca.mrnight.syncfm45`, versionCode 38, versionName
  6.10.2; face line "SF 6.10.2 · LIVE SYNTHESIS";
  drawer build line "BUILD 6.10.2 · VERSION 6.10.2";
  hold music asset renamed airport_lounge_45.mp3;
  APK `sync-fm-6.10.2.apk`; Ben's keys aboard as
  assets/embedded-keys.txt (142 B, presence/size only).
- Benches: the 6.10.1 suite (777) carried; identity
  pins move to the new build; a bench pins that the
  shipped foreground is derived from Ben's upload
  (dimensions and a pixel-sample comparison), and the
  extracted-APK icon check is reported in the build
  report.
- Delivery: straight to Ben's phone in chat on the
  build's landing, attachment labelled exactly
  `sync-fm-6.10.2.apk`. His home screen is the proof.

## Not in this build

The register findings (Alex's 1–3) stay as Ben ruled
at 23:20: present behaviour accepted, one and two
fix-if-needed, after 6.10.1's verification. The
grant-time shelf-wipe idea is not folded in. Nothing
about 6.10.1's verification changes — this build
inherits it, plus an icon.
