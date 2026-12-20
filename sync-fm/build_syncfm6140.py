"""Build for sync fm 6.14.0 — THE REDUCTION
(SYNC-FM-6.14-REDUCTION-SCOPE-2026-12-20; Ben's
ruling of 2026-12-20 03:54, the two-build plan,
and his "Go" of 03:55 on the paper exactly as
written). Build 1 of two: the play road and the
controls are Build 2's scope and are untouched
here. On the 6.13.1 tree, carried to syncfm-6140.
This build removes and corrects; it adds nothing
but the one write path item 5 names. On air the
station behaves exactly as 6.13.1 does, except
the two named defects stop happening:

- Item 1, the dead core, out: Numbers.java and
  RingView.java whole; the PhononVoice essentials
  download machinery (startDownload and its pool,
  the four-chunk big-file download and its chunk
  bookkeeping — grep-verified no caller in the
  tree; downloadOne stands, as the live per-voice
  fetch's read loop, under the same downloading
  flag); the census dead tail (ProductionTrigger.
  awaitLeave, ProgrammeRegister.isLoaded, the
  ProgItem 3-arg video factory, Writer's unread
  lastLane field); the duplicated JSON parser pair
  unified to one copy (Writer's — LaneDiagnostic
  reads through it now).
- Item 2, HistoryWipe, out whole, with its
  MainActivity call site: the one-time wipe whose
  per-package flag re-armed it on every delivery.
- Item 3, the legacy Programme, out: Programme.
  java, the programmes.txt machinery, and
  writerLoop's 45-second consultation of it.
  ProgrammeSchedule is the only schedule now.
- Item 4, the steer apparatus, out: applySteer,
  persistSteer, the steerTarget field and its
  start-of-run re-land, the ACTION_DIAL command
  and its StationState string, Blocks.steerTo and
  the directed key with every branch that read
  it, and the drawer's card-03 promise of the tap.
  The render-stamp weave the steer once justified
  stands inert (it runs through the segment data
  contract; cutting it would be a refactor, not a
  subtraction — named in the build report).
- Item 5, the bumper floor, corrected (Auditor
  A's F1, verified first-hand): the bumper write
  is its own door (Writer.writeBumper), judged at
  the bumper's own band — the cascade walked with
  the standing band's floor, no floor-retry, never
  padded. Through 6.13.1 every conforming bumper
  (6–25 words) was rejected by writeTask's fixed
  40-word floor.
- Item 6, markTold, reordered (Alex's 6.6 finding
  1, confirmed by all three auditors): on every
  path a story/post/video is marked when its
  block/chunk accepts it — produceOne after the
  offer lands, the programme slots after the item
  stands. A refusal now leaves the story untold
  and eligible.
- Item 7, the programme register, shelved:
  ProgrammeRegister takes the stream book's home
  discipline whole (Producer's) — shelf copy when
  granted, private otherwise, the private book
  merged into the shelf book exactly once when
  the grant first stands.

Benches: the 6.13.1 suite (1114) carried into
bench-6.14-2026-12-20; NumbersBench and
SteerBench retire with their subjects; the pins
belonging to deleted machinery retire or re-aim
by name in the suite header; ReductionBench is
new (items 5 and 6 pinned, the retirements'
absences pinned, the register's home pinned).
Identity pins updated under named headers
(FaceliftBench §6: "SF 6.14 · THE REDUCTION",
the 6.14.0 pair, airport_lounge_53;
VideoLayerBench §2: the syncfm53 origin).

The 6.9 payload rides unchanged: Ben's lane keys
inside as assets/embedded-keys.txt, injected at
packaging below from the owner's upload path,
never copied into the tree and never printed
(size only); the Phonon essentials and all 32
roster voice files inside too, staged under
../selfcontained-assets. A FOR-BEN-ONLY build.

Identity: package ca.mrnight.syncfm53, versionCode
46, versionName 6.14.0, the drawer label
"SF 6.14 · THE REDUCTION" (the drawer's build
line carries it, with the build/version pair),
and the hold-music cache name
(airport_lounge_53.mp3). The launcher label
follows the line's pattern ("sync fm 6.14.0").

Framework only, on the proven manual shape of
build_syncfm6131.py: aapt2 (resources + R) ->
javac (JDK 17, framework android.jar) -> d8 ->
zipalign -> apksigner (Slice 0 keystore). Sources
and manifest live in ../syncfm-6140; resources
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
TREE = os.path.join(APK_DIR, "syncfm-6140")
WORK = os.path.join(HERE, "work-syncfm6140")
SDK = os.path.expanduser("~/workspace/android-sdk")
BT = os.path.join(SDK, "build-tools", "36.0.0")
ANDROID_JAR = os.path.join(SDK, "platforms", "android-36", "android.jar")
JDK_BIN = os.path.expanduser("~/workspace/toolchain/jdk-17/bin")
JAVAC = os.path.join(JDK_BIN, "javac")
KEYSTORE = os.path.join(APK_DIR, "keystore", "night-service.jks")
PW_FILE = os.path.join(APK_DIR, "keystore", "keystore-password.txt")
OUT_APK = os.path.join(APK_DIR, "builds", "sync-fm-6.14.0.apk")
PACKAGE = "ca.mrnight.syncfm53"
LABEL = "sync fm 6.14.0"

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
            "--version-code", "46", "--version-name", "6.14.0",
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
