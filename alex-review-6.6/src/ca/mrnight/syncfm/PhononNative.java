package ca.mrnight.syncfm;

/**
 * The JNI bridge to Gradium's Phonon runtime
 * (libptts_ffi.so, xn-ptts 0.10.0 at the pinned
 * commit), through the station's own shim
 * (libsyncfm-ptts.so, one C file over ptts.h).
 *
 * Why not Gradium's supplied Kotlin/JNA wrapper:
 * evaluated first, per Ben's amendment — the build
 * report's P2/P3 record the evidence. In short: the
 * wrapper is a copy-in Kotlin file whose only
 * dependency is JNA; carrying it would drag the
 * Kotlin stdlib and JNA (plus its per-ABI native
 * dispatch library) into a framework-only,
 * single-dex, hand-built app, to make eleven C
 * calls. This bridge is those calls, directly.
 *
 * Loading is defensive: if either library is absent
 * or fails to link, AVAILABLE stands false and the
 * engine reports itself unavailable — the station
 * falls back to the device voice, never crashes.
 */
public class PhononNative {

    public static final boolean AVAILABLE;

    static {
        boolean ok = false;
        try {
            System.loadLibrary("ptts_ffi");
            System.loadLibrary("syncfm-ptts");
            ok = true;
        } catch (Throwable t) {
            ok = false;
        }
        AVAILABLE = ok;
    }

    /** Load a checkpoint folder on the CPU unit.
     *  Returns an opaque handle, or 0 on failure
     *  (lastError(0) then says why). */
    public static native long create(String dir, String lang);

    /** Register a voice file under a name. */
    public static native boolean addVoice(long handle, String name, String path);

    /** Select a registered voice. */
    public static native boolean setVoice(long handle, String name);

    /** Speak the whole text; returns the accumulated
     *  24 kHz mono float PCM, or null on failure. */
    public static native float[] speak(long handle, String text);

    /** The runtime's last error for a handle (0 for
     *  the calling thread's last create failure). */
    public static native String lastError(long handle);

    /** Release a handle from create(). */
    public static native void freeHandle(long handle);

    private PhononNative() {
    }
}
