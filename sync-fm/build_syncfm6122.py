"""Build for sync fm 6.12.2 \u2014 THE VIDEO LAYER
(SYNC-FM-6.12.2-VIDEO-LAYER-SCOPE-2026-12-20; Ben's
word of 2026-12-20 01:32 MST, "That's fine
proceed", tapped as scoped 01:36). On the 6.12.1
tree, carried to syncfm-6122. One fix rides: the
video leaves the page and gets its own native
layer. Nothing else rides.

- Why (the evidence, in order): the 6.12 phone
  proof met YouTube's configuration-error card for
  an embed inside the locally-loaded face page;
  6.12.1's https base origin killed the 153 and
  every video \u2014 Ben's picks and Big Buck Bunny,
  embedding allowed by its owner \u2014 returned "Video
  unavailable" (phone verdict, 2026-12-20 01:26).
  An embed seated inside a locally-loaded page is
  not a player YouTube will serve, base address or
  not; the player needs to BE a page at a real
  address.

- The layer: a second WebView owned by
  MainActivity, created GONE (before the SETUP
  drawer, whose overlay must stand over it), seated
  over the dial's inner disc on the measure the
  page reports over the bridge (FaceBridge.discRect
  \u2014 the disc's standing 216px seat centred in the
  dial container, CSS px, viewport-relative,
  reported at settle and on resize), clipped round
  by an oval outline, and loaded straight from the
  real embed address \u2014 youtube-nocookie /embed/<id>,
  autoplay/playsinline/rel \u2014 as a top-level
  navigation carrying an explicit Referer header
  (VideoLayer, a new pure class, carries the
  address, the header and the seating math). The
  seam is 6.12's: card 05 and VideoLink stand, a
  running station stops whole before the load, a
  disc measure not yet arrived refuses plainly in
  the card, and STOP VIDEO stops the load, blanks
  the layer and hides it \u2014 nothing of the video
  outlives the stop. The layer's taps are the
  player's own (pause, seek, fullscreen \u2014 a small
  WebChromeClient stands the player's fullscreen
  view over the root); stopping is the card's
  button.

- The removals (fix by removing): the in-page
  video state (6.12) is out of the face asset
  whole \u2014 its style block, its markup block, and
  its script wiring (the videoState handler,
  showVideo/hideVideo, the tap sheet's call, the
  video refs) \u2014 and the face gains exactly one
  thing, the disc-measure report in its script.
  Fix 2's base-origin face load
  (loadDataWithBaseURL, with its fallback) is out
  of MainActivity whole: the face loads plain
  again. FaceBridge.stopVideo is out with the
  page's video tap; discRect stands in its place.
  The masked diff against the 6.12.1 asset (script
  masked whole; the 6.12 video regions stripped
  from the 6.12.1 side, gone from this side) shows
  nothing else moved \u2014 VideoLayerBench \u00a77.

Benches: the 6.12.1 suite (979) carried into
bench-6.12.2-2026-12-20, identity pins updated
under named headers (FaceliftBench \u00a76: "SF 6.12.2
\u00b7 VIDEO LAYER", the 6.12.2 pair, airport_lounge_49;
header notes on FreshStartBench and BridgeBench),
FixesBench \u00a75 reworked (Fix 2's load pins retired
by name, the removal pinned), VideoBench reworked
(the link cases and the card stand; the in-page
mechanism's pins retired by name in its header),
plus VideoLayerBench (NEW, 41): the embed address,
the Referer on the load, the disc report, the
seating/clip math, the lifecycle, the removals,
the masked diff. TOTAL: 999 PASS, 0 FAIL.

The 6.9 payload rides unchanged: Ben's lane keys
inside as assets/embedded-keys.txt, injected at
packaging below from the owner's upload path, never
copied into the tree and never printed (size only);
the Phonon essentials and all 32 roster voice files
inside too, staged under ../selfcontained-assets.
A FOR-BEN-ONLY build.

Identity: package ca.mrnight.syncfm49, versionCode
42, versionName 6.12.2, the drawer label "SF 6.12.2
\u00b7 VIDEO LAYER" (the drawer's build line carries
it, with the build/version pair), and the hold-music
cache name (airport_lounge_49.mp3). The launcher
label follows the line's pattern ("sync fm 6.12.2").

Framework only, on the proven manual shape of
build_syncfm6121.py: aapt2 (resources + R) -> javac
(JDK 17, framework android.jar) -> d8 -> zipalign ->
apksigner (Slice 0 keystore). Sources and manifest
live in ../syncfm-6122; resources are the tree's own
res/ (Ben's dial adaptive icon). The tree's assets/
ride along (the hold-music track and the face) via
aapt2 link -A.

UI guard: MainActivity, FaceBridge and SetupDrawer
are Remmy's hands. If any is absent the script still
proves the tree \u2014 aapt2, javac and d8 all run \u2014 then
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
TREE = os.path.join(APK_DIR, "syncfm-6122")
WORK = os.path.join(HERE, "work-syncfm6122")
SDK = os.path.expanduser("~/workspace/android-sdk")
BT = os.path.join(SDK, "build-tools", "36.0.0")
ANDROID_JAR = os.path.join(SDK, "platforms", "android-36", "android.jar")
JDK_BIN = os.path.expanduser("~/workspace/toolchain/jdk-17/bin")
JAVAC = os.path.join(JDK_BIN, "javac")
KEYSTORE = os.path.join(APK_DIR, "keystore", "night-service.jks")
PW_FILE = os.path.join(APK_DIR, "keystore", "keystore-password.txt")
OUT_APK = os.path.join(APK_DIR, "builds", "sync-fm-6.12.2.apk")
PACKAGE = "ca.mrnight.syncfm49"
LABEL = "sync fm 6.12.2"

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
            "--version-code", "42", "--version-name", "6.12.2",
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
