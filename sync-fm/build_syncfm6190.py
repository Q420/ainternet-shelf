"""Build for sync fm 6.19.0 \u2014 THE QUEUE KEEPS
(Ben's approval, 2026-12-21: "Build it \u2014 queue
retention + mouth-sync, one build, as papered" \u2014
of the two scope papers carried whole:
SYNC-FM-QUEUE-RETENTION-SCOPE-2026-12-21 and
SYNC-FM-MOUTH-SYNC-SCOPE-2026-12-21, the second
folded into this build at his word). On the
6.18.0 tree copied whole to syncfm-6190.

PART 1 \u2014 QUEUE RETENTION. The governing sentence:
"Nothing the station has written is ever thrown
away by a stop. Written work leaves the queue by
being told, or by Ben's own hand \u2014 never by the
off switch." Produced chunks lived only in the
service's memory; a stop killed them, and since
6.14 the register marks at writing, so the loss
was permanent. Now the standing queue persists
(new QueueStore.java \u2014 the register's home
discipline: the shared shelf folder when the
all-files grant stands, app-private otherwise, a
length-prefixed frame that carries every field of
every item): written at the stop inside the
shutdown, before the slate clears, and at the
standing points of a run (a chunk completed, a
fold taken, a director handover, a voice take);
read back at a programme start and at the
to-programme landing, before any new production
is commissioned. A retained chunk whose hour
stands resumes standing \u2014 its unaired items in
their order, its minutes account opening at the
retained ready count, its produced slots on
record so the Writer is never called for work
that already stands; production fills behind the
speaker as it always did. A retained chunk whose
hour has passed folds its unaired items into the
fold pool: produceSlot offers them by kind and
strand before new writing is commissioned for a
matching slot, a take removes, nothing folds
twice. The told register is untouched \u2014 no
un-marking, no re-marking, no second marking
path; the custody's code carries no marking call.
Raw piles are not retained; pause is unchanged;
the free stream is untouched.

PART 2 \u2014 MOUTH-SYNC. The governing sentence:
"The mouth moves when the voice sounds, by as
much as the voice sounds \u2014 and at no other time,
for no other sound." The service's published
voice level (StationState.voiceLevel, the
playback head's RMS, voice-only) already existed
and is untouched. The host's standing ticker now
pushes it to the face on every pass while the
station runs (nothing while off), and the face's
mouth takes it as its target through the standing
lerp, the gain one named constant (MOUTH_GAIN
3.2, the drawing's standing gain). The
Math.random syllabic generator is removed whole
\u2014 not disabled, not a fallback; the speaking
push, which read the playing flag (the bed and
the music stand under it as the voice does), is
retired with it \u2014 the flag had no other consumer
on the face. The drawing is otherwise untouched:
the blink and the glance keep their randomness.

Changed files: PlaybackService.java (the custody,
the fold, the resume, the cache name),
QueueStore.java (new), MainActivity.java (the
level push), assets/face.html (the mouth),
SetupDrawer.java (the build line),
VideoLayer.java (the ORIGIN). Nothing else moves:
no feed, no Ask, no slot, no strand seed, no
Writer, Producer, fill or front-wait behaviour;
the Daylight Hours encoding, Builds B/C, Scout
as judge, theme strictness, the presenter-link
fix, the lane cap and the produceChunk catch all
stand outside, as papered.

Benches: the 6.18.0 suite (1,353) carried into
bench-6.19.0-2026-12-21 \u2014 final 1408 PASS / 0
FAIL. Deltas, each named in the suite headers:
FaceliftBench \u00a76 (the 6.19.0 identity;
airport_lounge_61); VideoLayerBench \u00a72 (the
syncfm61 origin); BridgeBench \u00a7\u00a73, 4 (the
speaking push retired, the level push in its
place); FillBench \u00a74/\u00a75 (the chunk-pass pin
re-pinned to the pass's shape and the music pin
to its act \u2014 the retention paper amends
produceChunk and re-frames produceSlot; the
fill's substance stands); QueueBench (NEW, 55
pins: the encoding round-trip, Ben's case of 20
of 60 standing through the store, the consumption
point, process-death read-back, the fold driven
on its own pool, register integrity across a
save/load cycle, the wiring pins, and the mouth's
source pins).

The 6.9 payload rides unchanged: Ben's lane keys
inside as assets/embedded-keys.txt, injected at
packaging below from the owner's upload path,
never copied into the tree and never printed
(size only); the Phonon essentials and all 32
roster voice files inside too, staged under
../selfcontained-assets. A FOR-BEN-ONLY build.

Identity: package ca.mrnight.syncfm61, versionCode
54, versionName 6.19.0, the drawer label
"SF 6.19.0 \u00b7 THE QUEUE KEEPS \u00b7 BUILD 6.19.0 \u00b7
VERSION 6.19.0" (the drawer's build line carries
it), and the hold-music cache name
(airport_lounge_61.mp3). The launcher label
follows the line's pattern ("sync fm 6.19.0").

Framework only, on the proven manual shape of
build_syncfm6180.py: aapt2 (resources + R) ->
javac (JDK 17, framework android.jar) -> d8 ->
zipalign -> apksigner (Slice 0 keystore). Sources
and manifest live in ../syncfm-6190; resources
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
TREE = os.path.join(APK_DIR, "syncfm-6190")
WORK = os.path.join(HERE, "work-syncfm6190")
SDK = os.path.expanduser("~/workspace/android-sdk")
BT = os.path.join(SDK, "build-tools", "36.0.0")
ANDROID_JAR = os.path.join(SDK, "platforms", "android-36", "android.jar")
JDK_BIN = os.path.expanduser("~/workspace/toolchain/jdk-17/bin")
JAVAC = os.path.join(JDK_BIN, "javac")
KEYSTORE = os.path.join(APK_DIR, "keystore", "night-service.jks")
PW_FILE = os.path.join(APK_DIR, "keystore", "keystore-password.txt")
OUT_APK = os.path.join(APK_DIR, "builds", "sync-fm-6.19.0.apk")
PACKAGE = "ca.mrnight.syncfm61"
LABEL = "sync fm 6.19.0"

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
            "--version-code", "54", "--version-name", "6.19.0",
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
