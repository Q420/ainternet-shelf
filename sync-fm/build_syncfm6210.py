"""Build for sync fm 6.21.0 — THE SCOUT REWORK
(Ben's "Proceed", 2026-12-21 16:31 MST, on the
amended scope paper carried whole:
SYNC-FM-SCOUT-REWORK-SCOPE-2026-12-21). On the
6.20.0 tree copied whole to syncfm-6210; the
shipped 6200 tree is never edited.

The paper's governing sentences: "Scout chooses;
he does not accumulate" and "Production never
fetches." Ben's verdict on 6.20 ("Somehow we're
back at a news ticker") and his erasure ruling
("We have to make sure that we erase any
machinery that relied on live if we replacing it
with a backlog... This is where a band-aid can
ruin the station") are the build's law. Its
eight legs:

LEG 1 — THE POOLS. Everything production
consumes stands stocked in the pools (Pools.java)
before production runs, tiered by perishability:
the evergreen bank (weekly), the daily pool
(three gathers a day; an entry dies at its
second gather), the bulletin shelf (the local
conditions on a half-hour cycle; an entry dies
at the next cycle). Even bulletins enter only
through the gather. Production's loops await
the first gather at their heads; the front wait
covers the wait.

LEG 2 — THE ERASURE. Every production-path live
dependency is erased or moved to the gather,
and the erasure is proven by audit (PoolBench
§1 over the shipped tree): Scout's live gather
(gather/gatherFeeds/fetch/parse, the silence
budget, the in-gather Asks merge and CBC door)
is deleted — its machinery re-founded in
Gatherer.java; Mirror.java is deleted whole;
the production-time video search and caption
fetch are deleted from PlaybackService (the
search and the fetch stand in the gather; the
pure pick and parse stand in VideoFind/Captions
for the gather's and the pools' use). No live
path stands "just in case".

LEG 3 — SCOUT JUDGES AT INTAKE. Two gates on
the gather's side of the door: the mechanical
gate (administrative items never enter; a
batch's weaker duplicate of the same event
never enters) and the lane gate — ONE call on
the standing Writer cascade per shelf per
gather (Writer.callForJudge), the drops counted
per source in the gather record. Lanes silent:
the mechanical gate's word stands and the
record says so.

LEG 4 — THE REGISTER LEARNS EVENTS. Behind the
exact title and link doors, the Producer gains
the event door: the same happening under
another outlet's headline is told. The measure
is containment of significant title words (3+
shared, 60%), with a gist door behind it at
near-verbatim (90%) — the instruments' formulaic
gists sit at ~80% between different events, so
the bar stands above the formula. Conservative
by design; its known miss (a wire's own-words
headline on the same quake) is named in the
code and the report.

LEG 5 — INSTRUMENT MANNERS AT THE POOL DOOR.
Instrument items (USGS, NASA EONET, NOAA SWPC)
are capped at 2 per shelf per gather
(INSTRUMENT_CAP, the paper's adopted number,
Ben's to strike); administrative items
(prescribed burns) never enter as stories; raw
data labels never reach the Writer (the Asks'
shaped items are the stock, as they were).

LEG 6 — THE REDDIT BANK. The Mirror retires
whole. Story slots draw from the bank
(Bank.java): the weekly harvest's file, pulled
by the gather from the shelf's published
address when the local copy stands stale
(Bank.PULL_URL, seven days). The pick is the
mirror's discipline over the bank — the longest
untold entry clearing the floor, told by post
ID in the programme's book. A dry bank stands
the slot short with a diagnostics line; no live
fetch stands behind the draw.

LEG 7 — GATHERS REPORT. Every gather leaves its
record — stocked per shelf, judge drops per
source, every failed source named with its
failure — in the diagnostics (Diag) and in
gather-record.txt in the shelf home. A failed
gather leaves the standing pools in place. CBC
stays fallback-tier: consulted at the general
gather only when the shelf would stand dry,
through the same intake, its use recorded.

LEG 8 — SHELVES. A slot draws only from its own
shelf: the free stream and the news slots draw
Pools.drawPile(strand), story slots the bank,
video slots Pools.drawVideo(query) with the
transcript the gather stocked. The free-API
shortlist stands adopted per-source by its own
check only — none is built here.

Changed files vs syncfm-6200: Gatherer.java
(NEW), Pools.java (NEW), Bank.java (NEW),
Scout.java (the live gather erased; registry,
catalogue and pure helpers stand), Mirror.java
(DELETED), Producer.java (the event door),
PlaybackService.java (the four production call
sites rewired to the pools and the bank; the
gather thread; the loops' first-gather wait;
the cache name), Writer.java (callForJudge),
Diag.java (the gather record and pool events,
additive), SetupDrawer.java (the build line),
VideoLayer.java (the ORIGIN). Out of scope, as
papered: presenters, the editorial build, the
three standing hazards (the lane-call cap, the
produceChunk poison catch, the presenter-link
fix) — none is touched.

Benches: the 6.20.0 suite (1,448) carried into
bench-6.21.0-2026-12-21 with the amendments the
erasure legitimately moves, each named in the
suite headers — ProgrammeBench §6 (the bank for
the mirror) and §8 (the pool doors), AsksBench
§13 (the Gatherer's source), DarkFormBench §2
(the stocked transcript), FillBench §5 (the
video producer's new shape), PlayRoadBench (the
gather flag's new home), StallBudgetBench (the
budget's new home), WidenedPileBench (the live
gather's erasure asserted), ToldWindowBench
(the fixture's distinct events), DoorwayBench
§(c) (REVERSED by Leg 4: the same event under
another headline is refused), FaceliftBench §6
and VideoLayerBench §2 (the identity) — plus
PoolBench (NEW: the paper's benches — the
erasure audit, the event door, intake, expiry,
the bank draw, the dead door, shelf isolation).
Final: 1,485 PASS / 0 FAIL (see the build
report).

The 6.9 payload rides unchanged: Ben's lane keys
inside as assets/embedded-keys.txt, injected at
packaging below from the owner's upload path,
never copied into the tree and never printed
(size only); the Phonon essentials and all 32
roster voice files inside too, staged under
../selfcontained-assets. A FOR-BEN-ONLY build.

Identity: package ca.mrnight.syncfm63, versionCode
56, versionName 6.21.0, the drawer label
"SF 6.21.0 · THE SCOUT REWORK · BUILD 6.21.0 ·
VERSION 6.21.0" (the drawer's build line carries
it), and the hold-music cache name
(airport_lounge_63.mp3). The launcher label
follows the line's pattern ("sync fm 6.21.0").

Framework only, on the proven manual shape of
build_syncfm6200.py: aapt2 (resources + R) ->
javac (JDK 17, framework android.jar) -> d8 ->
zipalign -> apksigner (Slice 0 keystore). Sources
and manifest live in ../syncfm-6210; resources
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
TREE = os.path.join(APK_DIR, "syncfm-6210")
WORK = os.path.join(HERE, "work-syncfm6210")
SDK = os.path.expanduser("~/workspace/android-sdk")
BT = os.path.join(SDK, "build-tools", "36.0.0")
ANDROID_JAR = os.path.join(SDK, "platforms", "android-36", "android.jar")
JDK_BIN = os.path.expanduser("~/workspace/toolchain/jdk-17/bin")
JAVAC = os.path.join(JDK_BIN, "javac")
KEYSTORE = os.path.join(APK_DIR, "keystore", "night-service.jks")
PW_FILE = os.path.join(APK_DIR, "keystore", "keystore-password.txt")
OUT_APK = os.path.join(APK_DIR, "builds", "sync-fm-6.21.0.apk")
PACKAGE = "ca.mrnight.syncfm63"
LABEL = "sync fm 6.21.0"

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
            "--version-code", "56", "--version-name", "6.21.0",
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
