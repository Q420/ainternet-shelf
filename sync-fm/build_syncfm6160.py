"""Build for sync fm 6.16.0 — FILL THE CHUNK
(Ben's ruling of 2026-12-21: "the program should
be doing is filling up a block not just one story
and one Reddit thing and one news story it needs
to fill up enough to fill up that chunk" — tapped
as "fill every slot to its minutes," papered in
SYNC-FM-6.16-FILL-THE-CHUNK-SCOPE-2026-12-21.md,
and tapped again: "Build 6.16 — fill the chunk,
exactly as papered"). On the 6.15.2 tree copied
whole to syncfm-6160.

The governing sentence: a slot is done when its
minutes are full, not when its first item lands.
The paper's five items, as built:

1. The fill loop (NEWS and STORY): a slot's span
   — its minute to the next slot's, the last
   slot's to 60 — becomes a word target at the
   schedule's own 140 words per minute
   (ProgrammeSchedule.spanMinutes / targetWords,
   new). produceSlot computes the target and the
   two speech producers fill to it: segment after
   segment from the one pile, same producers, same
   word bands, same told-marking at acceptance,
   until the words reach the target or the pile
   runs dry. The last segment overshoots whole.
   The schedule's counts stop being the limit for
   speech slots carrying a target (PlaybackService
   .fillWantsMore carries the one question); a
   speech slot whose span computes to nothing
   (the Midday Exchange's news at 45, its music
   beside it at the same minute) carries no target
   and is produced by its count, exactly as
   before.
2. A dry pile stands short; production moves on.
   No invention, no borrowing across slots.
3. PRESENTER, MUSIC, VIDEO are not filled —
   their producers (and the bumper, and
   produceChunk's two passes and retry sweep)
   are byte-for-byte the 6.15.2 tree's, proven by
   extraction in FillBench §5.
4. The indicator counts minutes: ProgChunk keeps
   a minutes account (speech words at the pace,
   music and video at their seconds, bumpers
   counting nothing) and the front wait's reading
   and the director's note publish minutes ready
   of minutes needed; workWords' programme
   wording reads "minutes ready". The free
   stream's count is untouched.
5. The front wait stands: the gate is the chunk
   complete, as it was — now a full chunk.

Not in this build, by the paper's own fence: no
lane-call duration cap, no produceChunk catch,
no presenter-link or retry-order change, no new
feeds, no editorial items, no face/setup change
beyond the indicator's counting. The free stream
is untouched.

Benches: the 6.15.2 suite (1,183) carried into
bench-6.16.0-2026-12-21 — final 1227 PASS / 0
FAIL. Deltas, each named in the suite headers:
FaceliftBench §6 (the 6.16.0 identity;
airport_lounge_57); VideoLayerBench §2 (the
syncfm57 origin); PlayRoadBench §3, §9 (the
wait's programme count is minutes now — the
gate pin reads the minutes account, and the two
programme wordings read "minutes ready");
FillBench (NEW, 44 pins: the spans and targets
driven on the shipped schedule, the fill's
question driven whole, the producers' wiring,
the dry pile standing short, the unfilled kinds
byte-for-byte, the indicator's minutes driven
on the chunk's own account).

The 6.9 payload rides unchanged: Ben's lane keys
inside as assets/embedded-keys.txt, injected at
packaging below from the owner's upload path,
never copied into the tree and never printed
(size only); the Phonon essentials and all 32
roster voice files inside too, staged under
../selfcontained-assets. A FOR-BEN-ONLY build.

Identity: package ca.mrnight.syncfm57, versionCode
50, versionName 6.16.0, the drawer label
"SF 6.16.0 · FILL THE CHUNK · BUILD 6.16.0 ·
VERSION 6.16.0" (the drawer's build line carries
it), and the hold-music cache name
(airport_lounge_57.mp3). The launcher label
follows the line's pattern ("sync fm 6.16.0").

Framework only, on the proven manual shape of
build_syncfm6152.py: aapt2 (resources + R) ->
javac (JDK 17, framework android.jar) -> d8 ->
zipalign -> apksigner (Slice 0 keystore). Sources
and manifest live in ../syncfm-6160; resources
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
TREE = os.path.join(APK_DIR, "syncfm-6160")
WORK = os.path.join(HERE, "work-syncfm6160")
SDK = os.path.expanduser("~/workspace/android-sdk")
BT = os.path.join(SDK, "build-tools", "36.0.0")
ANDROID_JAR = os.path.join(SDK, "platforms", "android-36", "android.jar")
JDK_BIN = os.path.expanduser("~/workspace/toolchain/jdk-17/bin")
JAVAC = os.path.join(JDK_BIN, "javac")
KEYSTORE = os.path.join(APK_DIR, "keystore", "night-service.jks")
PW_FILE = os.path.join(APK_DIR, "keystore", "keystore-password.txt")
OUT_APK = os.path.join(APK_DIR, "builds", "sync-fm-6.16.0.apk")
PACKAGE = "ca.mrnight.syncfm57"
LABEL = "sync fm 6.16.0"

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
            "--version-code", "50", "--version-name", "6.16.0",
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
