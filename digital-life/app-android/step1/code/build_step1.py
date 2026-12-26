#!/usr/bin/env python3
"""Step 1 test APK — manual build (the sync fm method; no Gradle).

Payload: the spike's proven CPython tree with app/ swapped for the
dl engine + the Step 1 runner + an app/.env carrying only the
NVIDIA key (read from the project .env at build time, never
printed). Signed with the spike's THROWAWAY keystore — this is a
test package (ca.mrnight.myguy.step1test), never the real app.
Output: ~/workspace/your_files/myguy-step1-test.apk
"""
import os
import shutil
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
STEP1 = os.path.dirname(HERE)
SPIKE = os.path.join(os.path.dirname(STEP1), "spike")
WORK = os.path.join(HERE, "work")
OUT_APK = os.path.expanduser("~/workspace/your_files/myguy-step1-test.apk")
SDK = os.path.expanduser("~/workspace/android-sdk")
BT = os.path.join(SDK, "build-tools", "36.0.0")
ANDROID_JAR = os.path.join(SDK, "platforms", "android-36", "android.jar")
JDK_BIN = os.path.expanduser("~/workspace/toolchain/jdk-17/bin")
KEYSTORE = os.path.join(SPIKE, "manual", "spike.jks")
PW_FILE = os.path.join(SPIKE, "manual", "spike-password.txt")

AAPT2 = os.path.join(BT, "aapt2")
D8 = os.path.join(BT, "d8")
ZIPALIGN = os.path.join(BT, "zipalign")
APKSIGNER = os.path.join(BT, "apksigner")
JAVAC = os.path.join(JDK_BIN, "javac")

ENV = {**os.environ,
       "JAVA_HOME": os.path.expanduser("~/workspace/toolchain/jdk-17"),
       "PATH": JDK_BIN + ":" + os.environ["PATH"]}


def run(cmd, **kw):
    print("+", cmd[0])
    r = subprocess.run(cmd, capture_output=True, text=True, env=ENV, **kw)
    if r.returncode != 0:
        print(r.stdout[-3000:])
        print(r.stderr[-3000:], file=sys.stderr)
        raise SystemExit("FAILED (%d): %s" % (r.returncode, cmd[0]))
    return r


def build_payload():
    staging = os.path.join(STEP1, "staging")
    assert os.path.isdir(os.path.join(staging, "app", "dl")), \
        "staging tree missing — prep it first"
    payload = os.path.join(STEP1, "payload.zip")
    with zipfile.ZipFile(payload, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _dirs, files in os.walk(staging):
            for f in files:
                full = os.path.join(root, f)
                # Fixed timestamp (some zoneinfo files predate the
                # zip epoch, 1980) and content read through symlinks
                # (zone files are often links; the phone needs the
                # bytes under every name).
                info = zipfile.ZipInfo(os.path.relpath(full, staging),
                                       date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                with open(full, "rb") as fh:
                    z.writestr(info, fh.read())
    print("payload:", payload, os.path.getsize(payload), "bytes")
    return payload


def main():
    payload = build_payload()
    if os.path.exists(WORK):
        shutil.rmtree(WORK)
    for d in ["classes", "dex"]:
        os.makedirs(os.path.join(WORK, d), exist_ok=True)

    base_apk = os.path.join(WORK, "base.apk")
    run([AAPT2, "link", "-o", base_apk, "-I", ANDROID_JAR,
         "--manifest", os.path.join(HERE, "AndroidManifest.xml"),
         "--min-sdk-version", "26", "--target-sdk-version", "36"])

    classes = os.path.join(WORK, "classes")
    run([JAVAC, "-cp", ANDROID_JAR, "-d", classes,
         os.path.join(HERE, "src", "MainActivity.java")])
    class_files = []
    for root, _dirs, files in os.walk(classes):
        for f in files:
            if f.endswith(".class"):
                class_files.append(os.path.join(root, f))
    dex_dir = os.path.join(WORK, "dex")
    run([D8, "--min-api", "26", "--output", dex_dir] + class_files)

    unsigned = os.path.join(WORK, "unsigned.apk")
    shutil.copy(base_apk, unsigned)
    with zipfile.ZipFile(unsigned, "a", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(dex_dir, "classes.dex"), "classes.dex")
        z.write(payload, "assets/payload.zip", zipfile.ZIP_STORED)
        z.write(os.path.join(SPIKE, "staging", "bin", "python3"),
                "lib/arm64-v8a/libpython3.so", zipfile.ZIP_STORED)

    aligned = os.path.join(WORK, "aligned.apk")
    run([ZIPALIGN, "-f", "4", unsigned, aligned])
    pw = open(PW_FILE).read().strip()
    run([APKSIGNER, "sign", "--ks", KEYSTORE, "--ks-key-alias", "spike",
         "--ks-pass", "pass:" + pw, "--key-pass", "pass:" + pw,
         "--out", OUT_APK, aligned])
    run([APKSIGNER, "verify", "--print-certs", OUT_APK])
    print("BUILT:", OUT_APK, os.path.getsize(OUT_APK), "bytes")


if __name__ == "__main__":
    main()
