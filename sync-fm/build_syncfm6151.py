"""Build for sync fm 6.15.1 — THE PLAY ROAD, RE-BASED
(SYNC-FM-6.15.1-REBASE-SCOPE-2026-12-20; Ben's revert
ruling of 2026-12-20 12:40 and his tap of 12:41 —
"Re-base on 6.14, and add the loading indicator
too"). The 6.15.0 build failed on Ben's phone (the
pause tap swallowed during the front wait; the
setup drawer's scaffolding conversion crushed card
04's diagnostics), and Ben ruled: do not patch that
tree. This build is the 6.14.0 tree (phone-proven)
copied whole to syncfm-6151, with every play-road
change re-derived on it — the base's working
machinery never replaced, only added to, or styled:

- Item 1, the front wait: the speaker's door opens
  on a full chunk (programme) or a full block (free
  stream); the director stands at the chunk's head
  until production completes it.
- Item 2, the bed stands down: the bed covers the
  front wait and genuine dry spells only, under a
  new permission beside the untouched musicWanted
  contract; quick fade (in 0.10, out 0.25 a tick);
  the track's cache copy is warmed off the main
  thread at engine start.
- Item 3, a real pause: the dude tap routes to the
  engine's TOGGLE in every state — the face carries
  no state swallow (the 6.15.0 fault designed out);
  stopping whole is the separate STOP button
  (MainActivity.stopStation behind FaceBridge).
- Item 4, skip tells the truth: decideSkip's table
  driven whole by the bench; pending marks spend
  themselves on real segments only, at the take, at
  the render's far side, at the player's door.
- Item 5, the programme is the default and the
  toggle is live: ProgrammeSwitch defaults ON; the
  face toggle writes the standing choice and
  commands a running station (ACTION_MODE), which
  lands the switch at the speaker's next take —
  the sounding segment finishes first.
- Item 6, the dial stands down in programme mode,
  labelled a free-stream control (the drawing's
  conversion, mechanically, as before).
- Item 7, the face: Ben's approved Stage 0 drawing
  converted mechanically (BridgeBench §1's masked
  diff against the template passes byte for byte
  outside the masks).
- Item 8, the setup drawer as styling: Ben's
  settled five-card design applied to the 6140
  drawer's existing section machinery — tokens,
  type, radii, header and intro in his words, card
  06 removed whole; card 04's register and
  diagnostics keep their 6140 construction exactly,
  wearing his diagnostics tokens. The full CC-BY
  credit for "Airport Lounge" is kept in the
  footer over his file's shortened line (the
  licence outranks the drawing — the same named
  decision as 6.15.0's report).
- Item 9, the loading indicator (Ben's addition):
  while the station works without speaking, the
  face's standing status line says what it is
  doing — looking for stories, writing, rendering
  a voice, waiting on a lane, with the front
  wait's count (slots of the chunk, stories of the
  block) — composed by the service from its own
  named state (PlaybackService.workWords, driven
  whole by the bench) and pushed as workState.

Benches: the 6.14 suite (1,083) carried into
bench-6.15.1-2026-12-20 and run first on the
untouched copy — baseline 1082 PASS / 1 FAIL, the
one FAIL being BridgeBench §1's masked diff (the
template on disk became the Stage 0 drawing after
6.14 shipped, while the 6140 face predates it; the
conversion restores it). Final: 1182 PASS / 0
FAIL. Deltas, each named in the suite headers:
BridgeBench §4 +8 (stopStation, setMode,
stationState, workState); FaceliftBench §2 +1
(the tap is a pause; stop its own method) and §6
(the 6.15.1 identity); ProgrammeBench §8 (card 06
retired) and §9 (the switch defaults ON);
VideoLayerBench §2 (the syncfm55 origin) and §7
(the 6.12.1 equality retired by name); PlayRoad-
Bench new, 90 checks (§§1–9, with §7's tap pin
reading the opposite of the 6.15 suite's — no
state swallow).

The 6.9 payload rides unchanged: Ben's lane keys
inside as assets/embedded-keys.txt, injected at
packaging below from the owner's upload path,
never copied into the tree and never printed
(size only); the Phonon essentials and all 32
roster voice files inside too, staged under
../selfcontained-assets. A FOR-BEN-ONLY build.

Identity: package ca.mrnight.syncfm55, versionCode
48, versionName 6.15.1, the drawer label
"SF 6.15.1 · THE PLAY ROAD · BUILD 6.15.1 ·
VERSION 6.15.1" (the drawer's build line carries
it), and the hold-music cache name
(airport_lounge_55.mp3). The launcher label
follows the line's pattern ("sync fm 6.15.1").

Framework only, on the proven manual shape of
build_syncfm6140.py: aapt2 (resources + R) ->
javac (JDK 17, framework android.jar) -> d8 ->
zipalign -> apksigner (Slice 0 keystore). Sources
and manifest live in ../syncfm-6151; resources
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
TREE = os.path.join(APK_DIR, "syncfm-6151")
WORK = os.path.join(HERE, "work-syncfm6151")
SDK = os.path.expanduser("~/workspace/android-sdk")
BT = os.path.join(SDK, "build-tools", "36.0.0")
ANDROID_JAR = os.path.join(SDK, "platforms", "android-36", "android.jar")
JDK_BIN = os.path.expanduser("~/workspace/toolchain/jdk-17/bin")
JAVAC = os.path.join(JDK_BIN, "javac")
KEYSTORE = os.path.join(APK_DIR, "keystore", "night-service.jks")
PW_FILE = os.path.join(APK_DIR, "keystore", "keystore-password.txt")
OUT_APK = os.path.join(APK_DIR, "builds", "sync-fm-6.15.1.apk")
PACKAGE = "ca.mrnight.syncfm55"
LABEL = "sync fm 6.15.1"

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
            "--version-code", "48", "--version-name", "6.15.1",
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
