"""Build for sync fm 6.13.1 — FIRST NOTES
(SYNC-FM-6.13.1-FIRST-NOTES-SCOPE-2026-12-20; Ben's
"Make it so" of 2026-12-20 02:50 MST), with the
DARK FORM amendment of 02:51 folded into the same
build at Ben's steer — superseding the scope
paper's line that the dark form is not in this
build. On the 6.13.0 tree, carried to syncfm-6131.
The three items are Ben's first-listen notes on
the 6.13.0 programme, plus the amendment:

- Item 1, the pause push (a convicted defect): the
  face's programme watch mirrored the speech
  engine's standing state into the player, and a
  programme video hard-paused a beat after it
  started. The service now carries a listener-pause
  signal, written only at the listener's own pause
  and resume (the toggle command, the media
  session's buttons, the headphones leaving), and
  the watch mirrors that alone.
- Item 2, the programme brief: every programme
  production task carries the brief — the
  broadcast's name (The Night Shift), the chunk's
  title, the chunk's theme in the Overnight
  Edition's own words (the hour's rundown lines,
  carried in ProgrammeSchedule), and the slot's
  place in the hour. Scout's news pile is steered
  by the theme, the video search takes the theme
  into its terms, and the Writer's prompts carry
  the brief at their head.
- Item 3, the breath: at every join between two
  spoken programme segments, a 1,200 ms item of
  true silence stands in the audio path ahead of
  the next segment — played by the voice's own
  player, so the hold-music bed stands down
  through it exactly as under the voice.
  Programme mode only.
- The amendment, the dark form: every VIDEO slot
  is produced in two forms on the one item. At
  production Scout fetches the chosen video's
  transcript (Captions — the caption track's text,
  keyless, YouTube's own caption machinery) and
  the Writer writes the dark form beside the
  standing links: an adapted intro, a narrated
  telling from the transcript (900–1,800 words,
  substance-governed — Writer.writeTelling carries
  no floor-retry), and a closing word. At the
  handover the director reads the screen: on and
  face-in-front, the video plays in the circle as
  6.13.0's did; otherwise the dark form airs as
  speech. No captions, no dark form — the slot
  stands unfilled in the dark and the hour carries
  no hole. A screen darkening mid-video is not
  converted (the amendment's named non-goal).

Benches: the 6.13.0 suite (1054) carried into
bench-6.13.1-2026-12-20, identity pins updated
under named headers (FaceliftBench §6:
"SF 6.13.1 · FIRST NOTES", the 6.13.1 pair,
airport_lounge_52; VideoLayerBench §2: the
syncfm52 origin), plus FirstNotesBench (Items
1–3: the watch's pause source, the brief composed
for every slot kind and reaching Scout and the
Writer, no brief on any free-stream path, the
breath's samples and join discipline) and
DarkFormBench (the caption route's parsers, the
two forms on the one item, the handover's form
reading, the telling's write path).

The 6.9 payload rides unchanged: Ben's lane keys
inside as assets/embedded-keys.txt, injected at
packaging below from the owner's upload path, never
copied into the tree and never printed (size only);
the Phonon essentials and all 32 roster voice files
inside too, staged under ../selfcontained-assets.
A FOR-BEN-ONLY build.

Identity: package ca.mrnight.syncfm52, versionCode
45, versionName 6.13.1, the drawer label
"SF 6.13.1 · FIRST NOTES" (the drawer's build line
carries it, with the build/version pair), and the
hold-music cache name (airport_lounge_52.mp3). The
launcher label follows the line's pattern
("sync fm 6.13.1").

Framework only, on the proven manual shape of
build_syncfm6130.py: aapt2 (resources + R) -> javac
(JDK 17, framework android.jar) -> d8 -> zipalign ->
apksigner (Slice 0 keystore). Sources and manifest
live in ../syncfm-6131; resources are the tree's own
res/ (Ben's dial adaptive icon). The tree's assets/
ride along (the hold-music track and the face) via
aapt2 link -A.

UI guard: MainActivity, FaceBridge and SetupDrawer
are Remmy's hands. If any is absent the script still
proves the tree — aapt2, javac and d8 all run — then
stops BEFORE packaging, so a UI-less APK can never be
shipped by accident.
"""

import os
import shutil
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
APK_DIR = os.path.dirname(HERE)
TREE = os.path.join(APK_DIR, "syncfm-6131")
WORK = os.path.join(HERE, "work-syncfm6131")
SDK = os.path.expanduser("~/workspace/android-sdk")
BT = os.path.join(SDK, "build-tools", "36.0.0")
ANDROID_JAR = os.path.join(SDK, "platforms", "android-36", "android.jar")
JDK_BIN = os.path.expanduser("~/workspace/toolchain/jdk-17/bin")
JAVAC = os.path.join(JDK_BIN, "javac")
KEYSTORE = os.path.join(APK_DIR, "keystore", "night-service.jks")
PW_FILE = os.path.join(APK_DIR, "keystore", "keystore-password.txt")
OUT_APK = os.path.join(APK_DIR, "builds", "sync-fm-6.13.1.apk")
PACKAGE = "ca.mrnight.syncfm52"
LABEL = "sync fm 6.13.1"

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
            "--version-code", "45", "--version-name", "6.13.1",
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
