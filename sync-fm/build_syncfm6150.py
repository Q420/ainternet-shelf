"""Build for sync fm 6.15.0 — THE PLAY ROAD
(SYNC-FM-6.15-PLAY-ROAD-SCOPE-2026-12-20; Ben's
approval of the paper, 2026-12-20 04:32; his Stage 0
drawing verdict "It's beautiful," 11:37; his setup
amendment — his own edited setup file, settled
11:47 — and his build tap "Build 6.15 — face and
setup, exactly as drawn," 11:48). Build 2 of the
two-build plan ruled 2026-12-20 03:54: Build 1
(6.14.0, THE REDUCTION) is built and phone-proven;
this is the play road and the controls. On the
6.14.0 tree, carried to syncfm-6150.

Governing sentence: "Wait at the beginning; never
wait in the middle again." (Ben, 2026-12-20 04:25.)

- Item 1, the front wait: pressing play starts
  production, not speech. The voice path's take is
  gated (PlaybackService.nextSpeechText) on a full
  chunk standing produced (programme) or a full
  block standing in the machine (free stream —
  Blocks.hasFullBlock, new); the gate latches for
  the broadcast and is published to the face
  (StationState.speechReady). The programme's
  director feeds no chunk before its head stands
  complete, at the first chunk and every chunk —
  the lead is structural, not a head start. The
  bridge line stands behind the gate (a dry spell's
  filler, never the front's). The initiation road's
  ceremony is attacked where it is ceremony: the
  engine build's poll backstop tightens 1,000 →
  250 ms, the front-wait park carries a one-second
  backstop (a completed chunk announces no signal),
  and the hold music's asset copy moves off the
  service's main thread onto a start worker
  (ensureMusicAsset). Kept under the doubt rule,
  named in the build report: startEngine's bounded
  joins (audit B's own verdict — the fix is
  re-ordering, not deleting) and produceOne's
  ten-second lane-protection sleep.
- Item 2, the bed stands down: a new permission
  (bedPermitted) is consulted beside the bed's
  contract — musicWanted itself is byte-untouched
  (FirstNotesBench §3 pins its body). The bed may
  cover the front wait, a genuine dry spell (the
  render loop parked, the slot empty), and a
  programme music slot's measure (its own standing
  segment); never under a programme video; never
  between segments of a ready chunk. The fade is
  quick: in at 0.10 a tick, out at 0.25.
- Item 3, a real pause: MainActivity.togglePlay
  routes the tap to ACTION_TOGGLE in every state
  (the service's standing pause/resume); stopping
  whole is stopStation — the face's separate STOP
  button (FaceBridge.stopStation). Through 6.14
  the tap was the stop.
- Item 4, skip tells the truth: the pure decision
  PlaybackService.decideSkip (driven whole by
  PlayRoadBench §5) — a standing video cut, a
  sounding segment cut, a sounding music measure
  cut, paused eats nothing ever, and otherwise the
  skip marks the next segment, the mark consumed
  at the take, at the render's far side, and at
  the player's door (AudioItem.real distinguishes
  taken segments from the made bridge line and
  the breath's silence).
- Item 5, the programme is the default, and the
  toggle is on the face: ProgrammeSwitch defaults
  ON; the face's big toggle (FaceBridge.setMode →
  MainActivity.applyMode) writes the standing
  choice at the tap and commands a running station
  (StationState.ACTION_MODE) to land it at the
  next take — the sounding segment finishes first;
  the landing sentences the old mode's rendered and
  queued speech (controlSeq, steerStamp, the slot),
  re-arms the front wait, and hands production to
  the new mode's branch under writer/director
  generations. SETUP card 06 is removed whole.
- Item 6, the dial in programme hours: the face
  stands the dial down in programme mode with its
  note ("BLEND STEERS THE FREE STREAM") — the
  drawing's own conversion; no pretend influence
  was built.
- Stage 0, converted mechanically: the shipped
  face.html is the standalone template byte for
  byte outside BridgeBench §1's masked regions
  (the template's 6.15 additions — mode toggle,
  stood-down dial, stop button, the CSS block —
  ported in whole), and the script carries the
  drawing's behaviours wired to the real bridge
  (stationState push: phase + mode; the gate's
  loading/off renderings in the drawing's words;
  the tap refused while loading). The drawing's
  mock story save/restore does NOT stand in the
  shipped face — the story area is the engine's
  (nowSpeaking pushes), named here and in the
  report.
- The setup amendment: SetupDrawer is converted
  to Ben's settled setup file (five cards, his
  intro verbatim, his tokens, his header and DONE
  pill, lavender subheads uppercased at the
  render, his diag block, chevron disclosure with
  the state in the header's content description).
  Carried equivalents, each named in the report:
  the section headers keep their live status line
  (a folded card must say its state), the voice
  grid keeps all 32 cells with state captions,
  the keys card keeps its labels / SAVE KEYS /
  connection check, and the footer keeps the full
  CC-BY credit.

Benches: the 6.14.0 suite (1083) carried into
bench-6.15-2026-12-20; FaceliftBench §2 reworked
(the tap is a pause; stop is its own method) and
§6 (identity); VideoLayerBench §2 (origin) and
§7 (retired by name — BridgeBench §1 carries the
face's shape against the template now);
ProgrammeBench §8 (the card-06 pin reads the
retirement) and §9 (the default turns on);
BridgeBench §4 extended (stopStation, setMode,
stationState); PlayRoadBench new (58 checks: the
front wait, the bed, skip's truth table driven
whole, the toggle's road, the face's wiring).
Total 1148 PASS, 0 FAIL.

The 6.9 payload rides unchanged: Ben's lane keys
inside as assets/embedded-keys.txt, injected at
packaging below from the owner's upload path,
never copied into the tree and never printed
(size only); the Phonon essentials and all 32
roster voice files inside too, staged under
../selfcontained-assets. A FOR-BEN-ONLY build.

Identity: package ca.mrnight.syncfm54, versionCode
47, versionName 6.15.0, the drawer label
"SF 6.15 · THE PLAY ROAD · BUILD 6.15.0 ·
VERSION 6.15.0" (the drawer's build line), the
hold-music cache name (airport_lounge_54.mp3),
VideoLayer.ORIGIN https://ca.mrnight.syncfm54/.
The launcher label follows the line's pattern
("sync fm 6.15.0").

Framework only, on the proven manual shape of
build_syncfm6140.py: aapt2 (resources + R) ->
javac (JDK 17, framework android.jar) -> d8 ->
zipalign -> apksigner (Slice 0 keystore). Sources
and manifest live in ../syncfm-6150; resources
are the tree's own res/ (Ben's dial adaptive
icon). The tree's assets/ ride along (the
hold-music track and the face) via aapt2 link -A.

UI guard: MainActivity, FaceBridge and SetupDrawer
are Remmy's hands. If any is absent the script
still proves the tree — aapt2, javac and d8 all
run — then stops BEFORE packaging, so a UI-less
APK can never be shipped by accident.
"""

import os
import shutil
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
APK_DIR = os.path.dirname(HERE)
TREE = os.path.join(APK_DIR, "syncfm-6150")
WORK = os.path.join(HERE, "work-syncfm6150")
SDK = os.path.expanduser("~/workspace/android-sdk")
BT = os.path.join(SDK, "build-tools", "36.0.0")
ANDROID_JAR = os.path.join(SDK, "platforms", "android-36", "android.jar")
JDK_BIN = os.path.expanduser("~/workspace/toolchain/jdk-17/bin")
JAVAC = os.path.join(JDK_BIN, "javac")
KEYSTORE = os.path.join(APK_DIR, "keystore", "night-service.jks")
PW_FILE = os.path.join(APK_DIR, "keystore", "keystore-password.txt")
OUT_APK = os.path.join(APK_DIR, "builds", "sync-fm-6.15.0.apk")
PACKAGE = "ca.mrnight.syncfm54"
LABEL = "sync fm 6.15.0"

AAPT2 = os.path.join(BT, "aapt2")
D8 = os.path.join(BT, "d8")
ZIPALIGN = os.path.join(BT, "zipalign")
APKSIGNER = os.path.join(BT, "apksigner")

ENV = {**os.environ,
       "JAVA_HOME": os.path.expanduser("~/workspace/toolchain/jdk-17"),
       "PATH": JDK_BIN + ":" + os.environ["PATH"]}

UI_FILES = ["MainActivity.java", "FaceBridge.java", "SetupDrawer.java"]
UI_DIR = os.path.join(TREE, "java", "ca", "mrnight", "syncfm")


def run(cmd, **kw):
    print("+", cmd[0], "...")
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        print(r.stdout[-3000:])
        print(r.stderr[-3000:], file=sys.stderr)
        raise SystemExit(f"FAILED ({r.returncode}): {cmd[0]}")
    return r


def main():
    if os.path.exists(WORK):
        shutil.rmtree(WORK)
    for d in ["gen", "classes", "dex"]:
        os.makedirs(os.path.join(WORK, d), exist_ok=True)

    # resources from the tree itself (Ben's dial icon)
    res_zip = os.path.join(WORK, "app-res.zip")
    run([AAPT2, "compile", "--dir", os.path.join(TREE, "res"), "-o", res_zip])

    # manifest: patch in the package attribute and the drawer
    # label, as the manual route does
    with open(os.path.join(TREE, "AndroidManifest.xml"), encoding="utf-8") as fh:
        man = fh.read()
    man = man.replace("<manifest ", f'<manifest package="{PACKAGE}" ', 1)
    man = man.replace('android:label="sync fm 2.1"',
                      f'android:label="{LABEL}"', 1)
    man_copy = os.path.join(WORK, "AndroidManifest.xml")
    with open(man_copy, "w", encoding="utf-8") as fh:
        fh.write(man)

    base_apk = os.path.join(WORK, "base.apk")
    link = [AAPT2, "link", "-o", base_apk,
            "--manifest", man_copy,
            "-I", ANDROID_JAR,
            "--java", os.path.join(WORK, "gen"),
            "--min-sdk-version", "26", "--target-sdk-version", "36",
            "--version-code", "47", "--version-name", "6.15.0",
            "--auto-add-overlay", res_zip]
    assets_dir = os.path.join(TREE, "assets")
    if os.path.isdir(assets_dir):
        link += ["-A", assets_dir]
    run(link)

    # compile: generated R + the whole tree, framework only
    sources = []
    for root, _dirs, files in os.walk(os.path.join(WORK, "gen")):
        sources += [os.path.join(root, f) for f in files if f.endswith(".java")]
    for root, _dirs, files in os.walk(os.path.join(TREE, "java")):
        sources += [os.path.join(root, f) for f in files if f.endswith(".java")]
    classes = os.path.join(WORK, "classes")
    run([JAVAC, "-encoding", "UTF-8", "-cp", ANDROID_JAR, "-d", classes] + sources, env=ENV)
    app_jar = os.path.join(WORK, "app.jar")
    run(["jar", "cf", app_jar, "-C", classes, "."], env=ENV)

    # dex the single jar
    dexdir = os.path.join(WORK, "dex")
    run([D8, "--min-api", "26", "--lib", ANDROID_JAR,
         "--output", dexdir, app_jar], env=ENV)

    # UI guard: compile and dex are proven above; packaging waits
    # for the face (Remmy's hands) so no UI-less APK can ship.
    missing = [f for f in UI_FILES if not os.path.exists(os.path.join(UI_DIR, f))]
    if missing:
        print("\nUI files not yet in the tree:", ", ".join(missing))
        print("Compile + dex proven. Stopping before packaging.")
        return

    # package, align, sign
    unsigned = os.path.join(WORK, "unsigned.apk")
    shutil.copy(base_apk, unsigned)
    with zipfile.ZipFile(unsigned, "a", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(os.listdir(dexdir)):
            if f.endswith(".dex"):
                z.write(os.path.join(dexdir, f), f)
        # exactly two native libs, compressed so the installer
        # extracts them (the files' own 16 KB ELF alignment was
        # measured in the scope paper)
        for so in ["libptts_ffi.so", "libsyncfm-ptts.so"]:
            z.write(os.path.join(APK_DIR, "phonon-libs", "arm64-v8a", so),
                    "lib/arm64-v8a/" + so)
        # the self-contained payload (6.4, Amendments 1 and
        # 2, carried unchanged into 6.9): the Phonon essentials and all 32 roster voice
        # files, staged under selfcontained-assets at their
        # model-folder paths, and Ben's keys file as the
        # embedded-keys asset — injected here, at packaging,
        # from their staging and upload paths. Neither is
        # copied into the tree, and the keys' content is
        # never printed (presence and size only).
        stage = os.path.join(APK_DIR, "selfcontained-assets")
        n_assets = 0
        total_assets = 0
        for root, _dirs, files in os.walk(stage):
            for f in sorted(files):
                full = os.path.join(root, f)
                rel = os.path.relpath(full, stage).replace(os.sep, "/")
                z.write(full, "assets/" + rel)
                n_assets += 1
                total_assets += os.path.getsize(full)
        print(f"payload: {n_assets} self-contained assets, "
              f"{total_assets} bytes")
        keys_src = os.path.expanduser(
            "~/workspace/user/files/Keys_261217_163029_18_sl3o.txt")
        if os.path.isfile(keys_src):
            z.write(keys_src, "assets/embedded-keys.txt")
            print("payload: embedded keys ride ("
                  + str(os.path.getsize(keys_src))
                  + " bytes, content not printed)")
        else:
            print("payload: WARNING - keys file absent; building "
                  "without it (the app then behaves as keyless)")
    aligned = os.path.join(WORK, "aligned.apk")
    run([ZIPALIGN, "-f", "-p", "4", unsigned, aligned])
    pw = open(PW_FILE).read().strip()
    run([APKSIGNER, "sign", "--ks", KEYSTORE, "--ks-key-alias", "night-service",
         "--ks-pass", "pass:" + pw, "--key-pass", "pass:" + pw,
         "--out", OUT_APK, aligned], env=ENV)
    print("\nBUILT:", OUT_APK, os.path.getsize(OUT_APK), "bytes")


if __name__ == "__main__":
    main()
