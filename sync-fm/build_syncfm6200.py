"""Build for sync fm 6.20.0 \u2014 THE DAYLIGHT HOURS
(Ben's tap of 2026-12-21, the sweep's second step:
the Phonon punctuation experiment, then this
build, then the presenters paper). The scope
paper carried whole:
SYNC-FM-DAYLIGHT-HOURS-ENCODING-SCOPE-2026-12-21
(as amended \u2014 Build A went first and has landed;
the encoding is clear to build), and the rundown
of record travels with it:
SYNC-FM-DAY-EDITION-PROGRAMME-DRAFT-2026-12-21.
On the 6.19.0 tree copied whole to syncfm-6200.

The governing sentence: "At any hour, the station
airs the programme written for that hour \u2014
introduced under its own edition's name, drawing
on strands that stand, with music that lasts as
long as its slot says." The paper's four legs:

LEG 1 \u2014 THE 24-HOUR CLOCK. The schedule stands
twenty-four chunks: the overnight twelve exactly
as encoded (hours 0\u201311, content untouched), the
daylight twelve added from the draft (High Noon
to Last Transmission, hours 12\u201323), and the
mapping is the hour itself \u2014 the % 12 wrap that
reran After Hours at 13:00 is retired. The
presenter's preview walks the twenty-four with
it.

LEG 2 \u2014 THE EDITION'S NAME IS DATA. The
hardcoded overnight identity ("The Night Shift"
as a schedule constant, and the same words in the
presenter's tasks and the bumper's carries) is
retired: every chunk carries its edition and its
broadcast name, and the briefs, the tasks and the
carries compose from the chunk they stand in.
High Noon is introduced as High Noon, on The
Daylight Hours; Midnight Transmission keeps its
own name on the overnight edition. An edition's
first hour (0 and 12) opens its edition.

LEG 3 \u2014 STRANDS THAT STAND. "true crime" and
"history" join Topics.DEFAULT_SEED by the
standing name-only door \u2014 name-only, removable,
his, as every seeded name arrives \u2014 so The Case
Files' slot stands on true crime and Forgotten
Histories' on history. The build carries the
paper's bench audit: every themed slot in both
editions names a strand that stands.

LEG 4 \u2014 MUSIC LASTS ITS SPAN. A programme music
slot airs for its span \u2014 the schedule's
musicSeconds: successive measures back-to-back
to the next slot's start or the hour's end, the
way a speech slot fills under the 6.16 law; a
span that does not exceed the standing 240-second
measure leaves the measure standing. The Neon
Hour's 19:05 selection runs its 1,500 seconds;
its 19:50 carry its 600. The free stream's bed is
untouched.

Changed files: ProgrammeSchedule.java (the
twenty-four chunks, the identity as data, the
clock, musicSeconds), PlaybackService.java (the
presenter's tasks and the bumper's carries
composed from the chunk, the preview's
twenty-four, the music branch's span, the cache
name), Topics.java (the seed's two names),
SetupDrawer.java (the build line),
VideoLayer.java (the ORIGIN).

TWO BEN-ORDERED ADDITIONS ride in this build,
outside the encoding paper (both named in the
build report): (1) THE ICON ZOOM (Ben's order,
2026-12-21 15:17) — res/drawable-nodpi/
ic_launcher_fg.png is the 6.19 foreground scaled
up centred x1.35 and cropped back to 1024x1024,
so the artwork's thin outer rim falls off the
canvas; zoom only, no redraw. (2) THE TOPIC
IMPORTER (Ben's tap, 2026-12-21 15:20) —
Topics.importTopics reads the live home's
topics.txt tolerantly (commas or lines, one
leading '#' stripped) and adds every name that
does not already stand, each landing PICKED,
through the drawer's IMPORT TOPICS entry in the
STATION TOPICS card; adds only, never un-vetoes.
Topics.java and SetupDrawer.java carry it.
Nothing else moves:
no feed, no Ask, no queue or mouth behaviour
from 6.19, no fill or front-wait law; presenters
and casting, Builds B/C, the editorial build,
Scout as judge, theme strictness, the
presenter-link fix, the lane cap and the
produceChunk catch all stand outside, as papered.

Benches: the 6.19.0 suite (1,408) carried into
bench-6.20.0-2026-12-21, with the amendments the
paper legitimately moves, each named in the suite
headers \u2014 FaceliftBench \u00a76 and VideoLayerBench
\u00a72 (the identity), ProgrammeBench \u00a7\u00a71\u20133 (the
twenty-four chunks, the clock, the strand set,
the video bands), FirstNotesBench \u00a72 (the name
as data), CustomTopicsBench (the seventeen-name
seed), FillBench \u00a75 (the presenter and bumper
producers composed, the music act) \u2014 plus
DaylightBench (NEW: the paper's four legs driven
on the shipped schedule) — plus, for the two
additions above, IconBench (AMENDED under its
header: the derivation carries the zoom) and
TopicImportBench (NEW: the parse, the picked
landing, the veto untouched, the missing file).
Final: see the build report.

The 6.9 payload rides unchanged: Ben's lane keys
inside as assets/embedded-keys.txt, injected at
packaging below from the owner's upload path,
never copied into the tree and never printed
(size only); the Phonon essentials and all 32
roster voice files inside too, staged under
../selfcontained-assets. A FOR-BEN-ONLY build.

Identity: package ca.mrnight.syncfm62, versionCode
55, versionName 6.20.0, the drawer label
"SF 6.20.0 \u00b7 THE DAYLIGHT HOURS \u00b7 BUILD 6.20.0 \u00b7
VERSION 6.20.0" (the drawer's build line carries
it), and the hold-music cache name
(airport_lounge_62.mp3). The launcher label
follows the line's pattern ("sync fm 6.20.0").

Framework only, on the proven manual shape of
build_syncfm6190.py: aapt2 (resources + R) ->
javac (JDK 17, framework android.jar) -> d8 ->
zipalign -> apksigner (Slice 0 keystore). Sources
and manifest live in ../syncfm-6200; resources
are the tree's own res/ (Ben's dial adaptive
icon). The tree's assets/ ride along (the
hold-music track and the face) via aapt2 link -A.

UI guard: MainActivity, FaceBridge and SetupDrawer
are Remmy's hands. If any is absent the script
still proves the tree \u2014 aapt2, javac and d8 all
run \u2014 then stops BEFORE packaging, so a UI-less
APK can never be shipped by accident.
"""

import os
import shutil
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
APK_DIR = os.path.dirname(HERE)
TREE = os.path.join(APK_DIR, "syncfm-6200")
WORK = os.path.join(HERE, "work-syncfm6200")
SDK = os.path.expanduser("~/workspace/android-sdk")
BT = os.path.join(SDK, "build-tools", "36.0.0")
ANDROID_JAR = os.path.join(SDK, "platforms", "android-36", "android.jar")
JDK_BIN = os.path.expanduser("~/workspace/toolchain/jdk-17/bin")
JAVAC = os.path.join(JDK_BIN, "javac")
KEYSTORE = os.path.join(APK_DIR, "keystore", "night-service.jks")
PW_FILE = os.path.join(APK_DIR, "keystore", "keystore-password.txt")
OUT_APK = os.path.join(APK_DIR, "builds", "sync-fm-6.20.0.apk")
PACKAGE = "ca.mrnight.syncfm62"
LABEL = "sync fm 6.20.0"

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
            "--version-code", "55", "--version-name", "6.20.0",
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
