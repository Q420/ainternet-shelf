"""Build for sync fm 6.11.0 — the TEMPLATE PROOF
(SYNC-FM-TEMPLATE-PROOF-SCOPE-2026-12-20; Ben's order
of 2026-12-20 00:04 MST, "Alright see if you can build
it", tapped as scoped 00:06, under his gate of 00:03:
"Let's prove that this can work before we get it too
excited"). On the 6.10.2 tree, carried to syncfm-611.
The proof's one question: can the template's face
drive the real station, on Ben's phone?

- The face: Ben's standalone template
  (mockups/sync-fm-template-standalone.html — his
  elements, the two graft rulings, Tailwind compiled
  in, standalone-verified on his screen) carried as
  assets/face.html in a WebView. The asset is the
  template byte for byte outside four regions: the
  script layer (the mock data source replaced by the
  bridge), the dude's CSS block (the animation hooks),
  the dude SVG (the animator's group structure around
  the unchanged geometry), and the sheet footer's
  left cell (the SETUP door — the paper's one visual
  edit). The masked diff that proves it is pinned in
  BridgeBench and was re-run against the asset pulled
  back out of the finished APK (see the build report).
  The asset is generated from the template by
  make_face_611.py, never hand-edited.

- The bridge (the only new machinery): FaceBridge
  (window.SyncFmBridge: playToggle, skip, getChannels,
  setChannelEnabled, setBlend, openSetup) and the
  host's pushes (window.SyncFmNative: nowSpeaking,
  playState, speakingState, channelsState, blendState).
  MainActivity is the WebView host: the frame, the
  ticker, the channels JSON, the dude-tap routing
  (playing → the service's full STOP; stopped → start;
  paused → resume). The SETUP drawer stands over the
  face exactly as it stood over the native one, all
  four cards, opened from the sheet footer's SETUP
  button. The pipeline (Scout → Producer → Writer →
  Phonon) is untouched except the blend seams:
  StationState.blendPercent (the one new standing
  value), Blocks' discover pool (offerDiscover /
  productionDiscoverTarget / the feed's blend draw),
  and the writer loop's target draw + refreshRotation's
  pool computation. PROOF-GRADE discover: catalogue
  topics not toggled on; Scout's trend-understanding
  is NOT built.

- The dude (Ben's additional requirement, 00:07:
  "Make sure the dude behaves the same and still has
  the same animated eyes and mouth"): the asset's
  animator ports RingView's repertoire on RingView's
  own timings — blink (eyes only), glance (the whole
  face), talk (the mouth opens under the fading smile
  while the station speaks, driven by the bridge's
  speaking state), happy (the story-start grin), wake
  (the pop). The geometry is the template's, unchanged:
  the same pause-bar eyes, the same smile path. One
  port note: RingView's talk rides the host voice's
  measured level; the page has no such feed, so the
  animator synthesises a syllabic level at the same
  cadence and smooths it with RingView's own lerp —
  the motion is the app's, the level is a stand-in
  (named in the build report).

Benches: the 6.10.2 suite (814) carried, the four
face-source benches reworked under named headers for
the face's new seat, plus BridgeBench (NEW): the
masked template diff, the bridge's two-sided method
surface, the SETUP door, the blend seams, the graft
state, and the dude's animation hooks.

The 6.9 payload rides unchanged: Ben's lane keys
inside as assets/embedded-keys.txt, injected at
packaging below from the owner's upload path, never
copied into the tree and never printed (size only);
the Phonon essentials and all 32 roster voice files
inside too, staged under ../selfcontained-assets.
A FOR-BEN-ONLY build.

Identity: package ca.mrnight.syncfm46, versionCode
39, versionName 6.11.0, the drawer label "SF 6.11 ·
TEMPLATE PROOF" (the drawer's build line carries it,
with the build/version pair), and the hold-music
cache name (airport_lounge_46.mp3). The launcher
label follows the line's pattern ("sync fm 6.11.0").

Framework only, on the proven manual shape of
build_syncfm6102.py: aapt2 (resources + R) -> javac
(JDK 17, framework android.jar) -> d8 -> zipalign ->
apksigner (Slice 0 keystore). Sources and manifest
live in ../syncfm-611; resources are the tree's own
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
TREE = os.path.join(APK_DIR, "syncfm-611")
WORK = os.path.join(HERE, "work-syncfm611")
SDK = os.path.expanduser("~/workspace/android-sdk")
BT = os.path.join(SDK, "build-tools", "36.0.0")
ANDROID_JAR = os.path.join(SDK, "platforms", "android-36", "android.jar")
JDK_BIN = os.path.expanduser("~/workspace/toolchain/jdk-17/bin")
JAVAC = os.path.join(JDK_BIN, "javac")
KEYSTORE = os.path.join(APK_DIR, "keystore", "night-service.jks")
PW_FILE = os.path.join(APK_DIR, "keystore", "keystore-password.txt")
OUT_APK = os.path.join(APK_DIR, "builds", "sync-fm-6.11.0.apk")
PACKAGE = "ca.mrnight.syncfm46"
LABEL = "sync fm 6.11.0"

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
            "--version-code", "39", "--version-name", "6.11.0",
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
