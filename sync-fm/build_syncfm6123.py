"""Build for sync fm 6.12.3 \u2014 OWN ORIGIN
(SYNC-FM-6.12.3-OWN-ORIGIN-SCOPE-2026-12-20; Ben's
word of 2026-12-20 01:55 MST, "Tap. and see if it
works."). On the 6.12.2 tree, carried to
syncfm-6123. One change rides: the player stops
claiming to be YouTube and identifies as the app
itself. Nothing else rides.

- Why (the evidence, in order): 6.12's embed
  inside the face page carried no identity at all
  and met YouTube's configuration-error card
  (error 153's family). 6.12.1's youtube.com base
  origin and 6.12.2's native layer \u2014 top-level
  embed load carrying Referer:
  https://www.youtube.com/ \u2014 both answered
  "This video is unavailable \u2014 Error code:
  152 - 4" on every video, embeddable ones
  included (Ben's screenshots, 2026-12-20 01:21
  and 01:50). Researched the same night, three
  independent sources in agreement (Start
  Debugging's 152/153 analysis; Cap-go's
  capacitor-youtube-player documentation;
  screentinker's Android PR #65, reproduced on a
  Pixel 10 / Android 16 and verified fixed): since
  ~August 2025 YouTube requires an embed to
  identify its embedder by origin/referer \u2014 no
  identity is 153, and an identity claiming to BE
  youtube.com is 152-4.

- The change (confined to VideoLayer.java and
  MainActivity.playVideoInCircle's load call,
  plus the two identity lines): the native layer
  (6.12.2 \u2014 seating and clip proven on Ben's
  phone) now loads a minimal player page via
  loadDataWithBaseURL with base origin
  https://ca.mrnight.syncfm50/ \u2014 this build's
  own package name as an https origin. The page's
  whole body is the standard embed iframe at
  https://www.youtube.com/embed/<id> with
  autoplay/playsinline/rel as before,
  allowfullscreen set, and the standard allow
  list. The iframe's referer is therefore the
  app's own origin: the player identifies as the
  app itself.

- The removals (fix by removing):
  VideoLayer.REFERER and loadHeaders() \u2014 the
  youtube.com header \u2014 are removed whole; the
  top-level loadUrl(embedUrl, headers) load is
  replaced by the player-page load; the nocookie
  host goes with it (the iframe uses the plain
  youtube.com embed address, the shape the
  sources verify). No cookies changes, no
  user-agent changes, no other WebView settings
  touched. Everything else \u2014 seating, clip,
  stop, the fullscreen chrome client, card 05,
  VideoLink, the face asset \u2014 is byte-identical
  to 6.12.2; the face asset's md5 matches the
  6122 tree's exactly.

Benches: the 6.12.2 suite (999) carried into
bench-6.12.3-2026-12-20, identity pins updated
under named headers (FaceliftBench \u00a76:
"SF 6.12.3 \u00b7 OWN ORIGIN", the 6.12.3 pair,
airport_lounge_50), VideoLayerBench reworked
(\u00a71's embed-address pins and \u00a72's referer pins
retired by name; new pins for the origin constant,
the player page, the loadDataWithBaseURL load and
the header map's removal; \u00a76's base-origin-out
pin retired by name), FixesBench \u00a75 reworked
(the 6.12.2 removal pin retired by name, re-aimed
at the host's one base-origin load), VideoBench
\u00a73's stop-precedes-the-load pin re-aimed at the
player-page load. TOTAL: 1002 PASS, 0 FAIL.

The 6.9 payload rides unchanged: Ben's lane keys
inside as assets/embedded-keys.txt, injected at
packaging below from the owner's upload path, never
copied into the tree and never printed (size only);
the Phonon essentials and all 32 roster voice files
inside too, staged under ../selfcontained-assets.
A FOR-BEN-ONLY build.

Identity: package ca.mrnight.syncfm50, versionCode
43, versionName 6.12.3, the drawer label "SF 6.12.3
\u00b7 OWN ORIGIN" (the drawer's build line carries
it, with the build/version pair), and the hold-music
cache name (airport_lounge_50.mp3). The launcher
label follows the line's pattern ("sync fm 6.12.3").

Framework only, on the proven manual shape of
build_syncfm6122.py: aapt2 (resources + R) -> javac
(JDK 17, framework android.jar) -> d8 -> zipalign ->
apksigner (Slice 0 keystore). Sources and manifest
live in ../syncfm-6123; resources are the tree's own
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
TREE = os.path.join(APK_DIR, "syncfm-6123")
WORK = os.path.join(HERE, "work-syncfm6123")
SDK = os.path.expanduser("~/workspace/android-sdk")
BT = os.path.join(SDK, "build-tools", "36.0.0")
ANDROID_JAR = os.path.join(SDK, "platforms", "android-36", "android.jar")
JDK_BIN = os.path.expanduser("~/workspace/toolchain/jdk-17/bin")
JAVAC = os.path.join(JDK_BIN, "javac")
KEYSTORE = os.path.join(APK_DIR, "keystore", "night-service.jks")
PW_FILE = os.path.join(APK_DIR, "keystore", "keystore-password.txt")
OUT_APK = os.path.join(APK_DIR, "builds", "sync-fm-6.12.3.apk")
PACKAGE = "ca.mrnight.syncfm50"
LABEL = "sync fm 6.12.3"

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
            "--version-code", "43", "--version-name", "6.12.3",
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
