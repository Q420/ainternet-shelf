package ca.mrnight.syncfm;

import android.content.Context;

import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.RandomAccessFile;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.ArrayList;
import java.util.List;

/**
 * The Phonon voice (Gradium's xn-ptts 0.10.0 at the
 * pinned commit, through PhononNative and the
 * station's JNI shim). She replaced Kokoro outright
 * at 6.0 — Ben's ear test verdict and his ruling,
 * 2026-12-19: "Phonon is the clear winner" / "Yes
 * Kokoro retires outright."
 *
 * The essentials are the checkpoint folder the
 * runtime loads from a local path (it never
 * downloads itself): config, tokenizer, the q8 GGUF
 * weights, the default voice, and Harper's catalogue
 * file — 65 MB against Kokoro's 338, fetched once
 * onto the shelf (Shelf) and found there by every
 * later build, the shelf law unchanged. The runtime
 * normalizes numbers and amounts itself and reads
 * raw text: the Writer's words reach her exactly as
 * written, no expander in between.
 *
 * The download machinery is the shape Kokoro's was —
 * the big file in four range-chunks at once, the
 * small files in a parallel pool, every file resumed
 * from its .part — carried over deliberately: it is
 * proven machinery, and this class is its only home
 * now.
 *
 * 6.2: she is one voice of thirty-two. The engine
 * registers every picked voice whose file stands in
 * the model folder (PhononVoices carries the
 * roster), selects the standing host pick with
 * Harper as the floor, and selectVoice moves
 * between registered voices — registering on demand
 * a voice fetched after the engine was built. The
 * per-voice fetch (downloadVoiceFile) rides the
 * same downloader as the essentials.
 *
 * 6.4 — SHE RIDES IN (Amendment 2 to the 6.4 scope
 * paper; Ben's ruling, 2026-12-19 17:51: "Same with
 * the voices they can all be in there... Then I can
 * literally just open up the app and press play").
 * The essentials and all 32 roster voice files ride
 * inside this build as embedded assets, at the same
 * relative paths they stand at in the model folder.
 * At first start the set is adopted from the payload
 * (ensureFromAssets) — copy replaces download, and
 * no download is attempted while the assets stand.
 * The download machinery above stays whole as the
 * fallback for a build or a file the payload does
 * not cover; it simply never triggers while the
 * assets stand.
 */
public class PhononVoice {

    public static final int SAMPLE_RATE = 24000;

    /** The model folder's name, on the shelf and in
     *  private storage alike. */
    public static final String MODEL_FOLDER = "phonon-31m-en";

    // ------------------------------------------------------------ model state

    public static File modelDir(Context ctx) {
        if (Shelf.shelfGranted()) {
            return new File(Shelf.shelfDir(), MODEL_FOLDER);
        }
        return new File(ctx.getFilesDir(), MODEL_FOLDER);
    }

    private static boolean fileOk(File dir, String rel, long size) {
        File f = new File(dir, rel);
        return f.isFile() && f.length() == size;
    }

    private static long sizeOf(String rel) {
        for (String[] f : PhononFiles.FILES) {
            if (f[0].equals(rel)) {
                return Long.parseLong(f[1]);
            }
        }
        return -1;
    }

    private static String repoOf(String rel) {
        for (String[] f : PhononFiles.FILES) {
            if (f[0].equals(rel)) {
                return "voices".equals(f[2])
                        ? PhononFiles.VOICES_REPO : PhononFiles.MODEL_REPO;
            }
        }
        // a catalogue voice beyond the essentials' own
        // table (6.2 — the other 31 of the picked 32)
        // lives in the voices repo like Harper does
        return rel.startsWith("voices/")
                ? PhononFiles.VOICES_REPO : PhononFiles.MODEL_REPO;
    }

    /**
     * Fetch ONE voice file into the model folder —
     * the fetch-on-pick door (6.2), riding the
     * essentials' own downloader: resume from .part,
     * exact-size finish. Blocking — worker thread
     * only. True when the file stands complete.
     *
     * The wire is held for the fetch's own download
     * (6.3): downloadOne's read loop reads the
     * `downloading` flag as its abort signal, and
     * outside the essentials flow nothing raised it —
     * so a catalogue fetch strangled itself on the
     * first chunk, every time. If the flag already
     * stands, the essentials own the wire: refuse at
     * once and let the caller's retry land later. The
     * flag is restored in a finally, whatever happens.
     * The two flows are mutually exclusive, which is
     * what the flag always meant.
     */
    public static boolean downloadVoiceFile(Context ctx, String rel,
                                            long size) {
        if (downloading) {
            return false;
        }
        downloading = true;
        try {
            File dir = modelDir(ctx);
            dir.mkdirs();
            downloadOne(dir, rel, size);
            return fileOk(dir, rel, size);
        } catch (Exception e) {
            return false;
        } finally {
            downloading = false;
        }
    }

    // ------------------------------------------------------------ the payload (6.4)

    /** Where embedded asset bytes come from (6.4,
     *  Amendment 2): the APK's own assets in the app,
     *  a staging folder on the bench. */
    interface AssetSource {
        InputStream open(String rel) throws Exception;
    }

    /** The APK's assets as an AssetSource. */
    static AssetSource apkAssets(final Context ctx) {
        return new AssetSource() {
            @Override
            public InputStream open(String rel) throws Exception {
                return ctx.getAssets().open(rel);
            }
        };
    }

    /**
     * Copy ONE embedded asset into the model folder
     * (6.4): the download's own discipline without the
     * network — the bytes land in the .part and rename
     * over the destination only at the exact size, so
     * a copy cut short leaves no half-file standing as
     * a model or a voice. True when the file stands
     * complete.
     */
    static boolean adoptAsset(Context ctx, String rel, long size,
                              AssetSource src) {
        try {
            File dir = modelDir(ctx);
            if (fileOk(dir, rel, size)) {
                return true;
            }
            File dest = new File(dir, rel);
            File parent = dest.getParentFile();
            if (parent != null) {
                parent.mkdirs();
            }
            InputStream in = src.open(rel);
            if (in == null) {
                return false;
            }
            File part = new File(dir, rel + ".part");
            FileOutputStream out = new FileOutputStream(part, false);
            try {
                byte[] buf = new byte[65536];
                int n;
                while ((n = in.read(buf)) != -1) {
                    out.write(buf, 0, n);
                }
            } finally {
                out.close();
                try { in.close(); } catch (Exception ignored) {}
            }
            if (part.length() != size) {
                return false;
            }
            if (dest.exists()) {
                dest.delete();
            }
            if (!part.renameTo(dest)) {
                return false;
            }
            return fileOk(dir, rel, size);
        } catch (Exception e) {
            return false;
        }
    }

    /** Adopt ONE voice file from the build's payload
     *  (6.4) — downloadVoiceFile's asset twin: same
     *  destination, same exact-size verdict, no wire. */
    public static boolean adoptVoiceFile(Context ctx, String rel,
                                         long size) {
        return adoptAsset(ctx, rel, size, apkAssets(ctx));
    }

    /** One payload file stands among the build's
     *  assets (6.4): the drawer's standing words and
     *  the model line read this — what rides in the
     *  build is a fact of the build, checked by name. */
    public static boolean assetStands(Context ctx, String rel) {
        try {
            InputStream in = ctx.getAssets().open(rel);
            if (in == null) {
                return false;
            }
            in.close();
            return true;
        } catch (Throwable t) {
            return false;
        }
    }

    /** Stand the whole essentials set from a payload
     *  (6.4): every file the folder lacks, copied from
     *  the source; a file already standing is left
     *  exactly as it stands. True when the set stands
     *  complete at the end. */
    static boolean adoptEssentials(Context ctx, AssetSource src) {
        File dir = modelDir(ctx);
        for (String[] f : PhononFiles.FILES) {
            long size = Long.parseLong(f[1]);
            if (!fileOk(dir, f[0], size)) {
                adoptAsset(ctx, f[0], size, src);
            }
        }
        return essentialsPresent(ctx);
    }

    /** adoptEssentials from the APK's own assets. */
    public static boolean adoptEssentialsFromAssets(Context ctx) {
        return adoptEssentials(ctx, apkAssets(ctx));
    }

    private static volatile boolean adopting = false;

    /**
     * First start's door (6.4): when the essentials are
     * not standing, adopt them from the payload in the
     * background — while the assets stand, no download
     * is attempted anywhere. Idempotent and quiet: a
     * set already standing, or an adoption already in
     * flight, makes this a no-op, and a payload that
     * cannot complete the set leaves the standing
     * download door exactly as it was.
     */
    public static void ensureFromAssets(final Context ctx) {
        if (adopting || essentialsPresent(ctx)) {
            return;
        }
        adopting = true;
        final Context app = ctx.getApplicationContext();
        new Thread(new Runnable() {
            @Override
            public void run() {
                try {
                    adoptEssentialsFromAssets(app);
                } catch (Throwable ignored) {
                } finally {
                    adopting = false;
                }
            }
        }, "phonon-adopt").start();
    }

    /** Every essential on disk at its exact size —
     *  Harper among them; she is part of the set. */
    public static boolean essentialsPresent(Context ctx) {
        File dir = modelDir(ctx);
        for (String[] f : PhononFiles.FILES) {
            if (!fileOk(dir, f[0], Long.parseLong(f[1]))) {
                return false;
            }
        }
        return true;
    }

    /** Ready to speak: the whole set is on disk and
     *  the native runtime linked. */
    public static boolean isModelReady(Context ctx) {
        return PhononNative.AVAILABLE && essentialsPresent(ctx);
    }

    /** Bytes of the essentials on disk, counting
     *  in-flight chunk progress on the big file. */
    public static long essentialsPresentBytes(Context ctx) {
        File dir = modelDir(ctx);
        long total = 0;
        for (String[] f : PhononFiles.FILES) {
            long size = Long.parseLong(f[1]);
            if (fileOk(dir, f[0], size)) {
                total += size;
            } else if (f[0].equals("model.q8.gguf")) {
                total += chunkProgress(dir, f[0], size);
            } else {
                File part = new File(dir, f[0] + ".part");
                if (part.isFile()) {
                    total += Math.min(part.length(), size);
                }
            }
        }
        return total;
    }

    // ------------------------------------------------------------ download

    public static volatile boolean downloading = false;
    /** idle | essentials | done */
    public static volatile String dlPhase = "idle";
    public static volatile String dlError = "";

    public static void startDownload(final Context ctx) {
        if (downloading) {
            return;
        }
        downloading = true;
        dlError = "";
        final Context app = ctx.getApplicationContext();
        new Thread(new Runnable() {
            @Override
            public void run() {
                try {
                    File dir = modelDir(app);
                    dir.mkdirs();
                    dlPhase = "essentials";
                    // 6.4 (Amendment 2): the payload
                    // first — while the assets stand,
                    // the set is adopted from inside the
                    // build and no download is attempted
                    adoptEssentialsFromAssets(app);
                    if (essentialsPresent(app)) {
                        dlPhase = "done";
                        return;
                    }
                    // the big weights first, in four chunks at once
                    downloadBigFile(dir, "model.q8.gguf", sizeOf("model.q8.gguf"));
                    // then the small files, in parallel
                    List<String> small = new ArrayList<String>();
                    for (String[] f : PhononFiles.FILES) {
                        if (!f[0].equals("model.q8.gguf")) {
                            small.add(f[0]);
                        }
                    }
                    runPool(dir, small);
                    if (!essentialsPresent(app)) {
                        dlError = "The essentials did not complete — tap to resume.";
                        return;
                    }
                    dlPhase = "done";
                } catch (Exception e) {
                    dlError = e.getMessage() == null ? "download failed" : e.getMessage();
                } finally {
                    downloading = false;
                }
            }
        }, "phonon-download").start();
    }

    private static void runPool(final File dir, List<String> rels)
            throws InterruptedException {
        final List<String> todo = new ArrayList<String>();
        for (String rel : rels) {
            if (!fileOk(dir, rel, sizeOf(rel))) {
                todo.add(rel);
            }
        }
        if (todo.isEmpty()) {
            return;
        }
        final java.util.concurrent.atomic.AtomicInteger next =
                new java.util.concurrent.atomic.AtomicInteger(0);
        Thread[] workers = new Thread[4];
        for (int i = 0; i < workers.length; i++) {
            workers[i] = new Thread(new Runnable() {
                @Override
                public void run() {
                    while (downloading) {
                        int idx = next.getAndIncrement();
                        if (idx >= todo.size()) {
                            return;
                        }
                        String rel = todo.get(idx);
                        try {
                            downloadOne(dir, rel, sizeOf(rel));
                        } catch (Exception ignored) {
                            // left incomplete; a later run resumes it
                        }
                    }
                }
            }, "phonon-dl-" + i);
            workers[i].start();
        }
        for (Thread w : workers) {
            w.join();
        }
    }

    private static void downloadOne(File dir, String rel, long size) throws Exception {
        File dest = new File(dir, rel);
        if (dest.isFile() && dest.length() == size) {
            return;
        }
        File parent = dest.getParentFile();
        if (parent != null) {
            parent.mkdirs();
        }
        File part = new File(dir, rel + ".part");
        long have = part.isFile() ? part.length() : 0;
        if (have > size) {
            part.delete();
            have = 0;
        }
        HttpURLConnection c = (HttpURLConnection)
                new URL(repoOf(rel) + rel).openConnection();
        c.setConnectTimeout(20000);
        c.setReadTimeout(60000);
        if (have > 0) {
            c.setRequestProperty("Range", "bytes=" + have + "-");
        }
        int code = c.getResponseCode();
        boolean append;
        if (code == 206) {
            append = true;
        } else if (code == 200) {
            append = false;
            have = 0;
        } else {
            throw new Exception("HTTP " + code + " for " + rel);
        }
        InputStream in = c.getInputStream();
        FileOutputStream out = new FileOutputStream(part, append);
        try {
            byte[] buf = new byte[65536];
            int n;
            while ((n = in.read(buf)) != -1) {
                if (!downloading) {
                    return;
                }
                out.write(buf, 0, n);
                have += n;
            }
        } finally {
            out.close();
            try { in.close(); } catch (Exception ignored) {}
        }
        if (part.length() == size) {
            if (dest.exists()) {
                dest.delete();
            }
            if (!part.renameTo(dest)) {
                throw new Exception("could not finish " + rel);
            }
        }
    }

    // ---- the big weights file, in four range-chunks at once

    private static final int CHUNKS = 4;

    private static File chunksFile(File dir, String rel) {
        return new File(dir, rel + ".chunks");
    }

    private static long[] readChunks(File dir, String rel) {
        long[] lens = new long[CHUNKS];
        try {
            File f = chunksFile(dir, rel);
            if (!f.isFile()) {
                return lens;
            }
            java.io.BufferedReader r = new java.io.BufferedReader(
                    new java.io.FileReader(f));
            for (int i = 0; i < CHUNKS; i++) {
                String line = r.readLine();
                if (line == null) {
                    return new long[CHUNKS];
                }
                lens[i] = Long.parseLong(line.trim());
            }
            r.close();
        } catch (Exception e) {
            return new long[CHUNKS];
        }
        return lens;
    }

    private static synchronized void writeChunks(File dir, String rel, long[] lens) {
        try {
            FileOutputStream out = new FileOutputStream(chunksFile(dir, rel));
            StringBuilder sb = new StringBuilder();
            for (long l : lens) {
                sb.append(l).append('\n');
            }
            out.write(sb.toString().getBytes("UTF-8"));
            out.close();
        } catch (Exception ignored) {}
    }

    private static long chunkProgress(File dir, String rel, long size) {
        File part = new File(dir, rel + ".part");
        if (!part.isFile()) {
            return 0;
        }
        long sum = 0;
        for (long l : readChunks(dir, rel)) {
            sum += l;
        }
        return Math.min(sum, size);
    }

    private static void downloadBigFile(final File dir, final String rel,
                                        final long size) throws Exception {
        File dest = new File(dir, rel);
        if (dest.isFile() && dest.length() == size) {
            return;
        }
        final File part = new File(dir, rel + ".part");
        final long chunkSize = (size + CHUNKS - 1) / CHUNKS;
        final long[] lens = readChunks(dir, rel);
        if (!part.isFile()) {
            for (int i = 0; i < CHUNKS; i++) {
                lens[i] = 0;
            }
            writeChunks(dir, rel, lens);
        }
        RandomAccessFile alloc = new RandomAccessFile(part, "rw");
        alloc.setLength(size);
        alloc.close();

        Thread[] threads = new Thread[CHUNKS];
        for (int ci = 0; ci < CHUNKS; ci++) {
            final int chunk = ci;
            final long start = chunk * chunkSize;
            final long end = Math.min(size, start + chunkSize); // exclusive
            threads[ci] = new Thread(new Runnable() {
                @Override
                public void run() {
                    try {
                        long have = lens[chunk];
                        if (have >= end - start) {
                            return;
                        }
                        HttpURLConnection c = (HttpURLConnection)
                                new URL(repoOf(rel) + rel).openConnection();
                        c.setConnectTimeout(20000);
                        c.setReadTimeout(60000);
                        c.setRequestProperty("Range",
                                "bytes=" + (start + have) + "-" + (end - 1));
                        int code = c.getResponseCode();
                        if (code == 200) {
                            have = 0; // range ignored: rewrite this chunk
                            c = (HttpURLConnection)
                                    new URL(repoOf(rel) + rel).openConnection();
                            c.setConnectTimeout(20000);
                            c.setReadTimeout(60000);
                            c.setRequestProperty("Range",
                                    "bytes=" + start + "-" + (end - 1));
                            code = c.getResponseCode();
                        }
                        if (code != 206) {
                            return;
                        }
                        InputStream in = c.getInputStream();
                        RandomAccessFile raf = new RandomAccessFile(part, "rw");
                        raf.seek(start + have);
                        long sinceMark = 0;
                        try {
                            byte[] buf = new byte[65536];
                            int n;
                            while ((n = in.read(buf)) != -1) {
                                if (!downloading) {
                                    return;
                                }
                                raf.write(buf, 0, n);
                                have += n;
                                sinceMark += n;
                                if (sinceMark >= 262144) {
                                    lens[chunk] = have;
                                    writeChunks(dir, rel, lens);
                                    sinceMark = 0;
                                }
                            }
                        } finally {
                            lens[chunk] = have;
                            writeChunks(dir, rel, lens);
                            raf.close();
                            try { in.close(); } catch (Exception ignored) {}
                        }
                    } catch (Exception ignored) {
                        // incomplete chunk; a later run resumes it
                    }
                }
            }, "phonon-chunk-" + ci);
            threads[ci].start();
        }
        for (Thread t : threads) {
            t.join();
        }
        long sum = 0;
        for (long l : readChunks(dir, rel)) {
            sum += l;
        }
        if (sum == size && part.length() == size) {
            if (dest.exists()) {
                dest.delete();
            }
            if (part.renameTo(dest)) {
                chunksFile(dir, rel).delete();
            }
        }
    }

    // ------------------------------------------------------------ engine

    private long handle = 0;
    private final java.util.Set<String> registered =
            new java.util.HashSet<String>();
    private String currentName = null;
    private File voiceDir;

    /** Blocking — call from a worker thread. Throws on any failure. */
    public PhononVoice(Context ctx) {
        if (!PhononNative.AVAILABLE) {
            throw new IllegalStateException("the Phonon runtime did not link");
        }
        File dir = modelDir(ctx);
        voiceDir = dir;
        handle = PhononNative.create(dir.getAbsolutePath(), "en");
        if (handle == 0) {
            throw new IllegalStateException(
                    "Phonon load failed: " + PhononNative.lastError(0));
        }
        // register every picked voice whose file stands
        // here (6.2): Harper among them — she rides in
        // the essentials — and any of the 32 Ben has
        // already fetched to this folder. A voice whose
        // registration fails is simply not selectable
        // until it registers clean (selectVoice retries
        // on demand); Harper is the floor and is held
        // to the old standard: if she cannot be
        // registered and selected, the engine fails.
        for (String[] row : PhononVoices.ROSTER) {
            if (PhononVoices.present(ctx, row[1])) {
                register(row[0], new File(dir, PhononVoices.relFor(row[1])));
            }
        }
        String pick = PhononVoices.nameOf(PhononVoices.hostPick(ctx));
        if (pick == null || !selectVoice(pick)) {
            if (!selectVoice(PhononFiles.HARPER_NAME)) {
                String err = PhononNative.lastError(handle);
                release();
                throw new IllegalStateException("Harper not selected: " + err);
            }
        }
    }

    /** Register a voice file under its catalogue
     *  name. Quiet on failure — the caller decides
     *  whether the voice is a floor or an option. */
    private boolean register(String name, File file) {
        if (registered.contains(name)) {
            return true;
        }
        if (file.isFile()
                && PhononNative.addVoice(handle, name,
                        file.getAbsolutePath())) {
            registered.add(name);
            return true;
        }
        return false;
    }

    /** The voice the engine currently speaks in —
     *  a catalogue name. */
    public String currentVoiceName() {
        return currentName;
    }

    /**
     * Speak in another of the picked voices (6.2):
     * a voice fetched after this engine was built
     * registers on demand from its file, then the
     * runtime selects it. False when the voice is
     * not one of the 32, its file is not here, or
     * the runtime refuses — the engine keeps the
     * voice it had, and the caller falls back.
     */
    public boolean selectVoice(String name) {
        if (handle == 0 || name == null) {
            return false;
        }
        if (name.equals(currentName)) {
            return true;
        }
        if (!registered.contains(name)) {
            String id = null;
            for (String[] row : PhononVoices.ROSTER) {
                if (row[0].equals(name)) {
                    id = row[1];
                    break;
                }
            }
            if (id == null || voiceDir == null
                    || !register(name,
                            new File(voiceDir, PhononVoices.relFor(id)))) {
                return false;
            }
        }
        if (!PhononNative.setVoice(handle, name)) {
            return false;
        }
        currentName = name;
        return true;
    }

    /** Blocking synthesis — worker thread only. The
     *  text is spoken exactly as written; the runtime
     *  normalizes numbers and amounts itself. */
    public float[] generate(String text) {
        if (handle == 0) {
            throw new IllegalStateException("the Phonon engine is released");
        }
        float[] pcm = PhononNative.speak(handle, text);
        if (pcm == null) {
            throw new IllegalStateException(
                    "Phonon speak failed: " + PhononNative.lastError(handle));
        }
        return pcm;
    }

    public void release() {
        if (handle != 0) {
            try {
                PhononNative.freeHandle(handle);
            } catch (Throwable ignored) {}
            handle = 0;
        }
    }
}
