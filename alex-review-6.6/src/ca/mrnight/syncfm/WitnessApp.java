package ca.mrnight.syncfm;

import android.app.Application;
import android.content.ContentResolver;
import android.content.ContentValues;
import android.content.Context;
import android.net.Uri;
import android.os.Environment;
import android.provider.MediaStore;

import java.io.File;
import java.io.FileWriter;
import java.io.OutputStream;
import java.io.PrintWriter;
import java.io.StringWriter;
import java.nio.charset.StandardCharsets;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

/**
 * The witness, rebuild edition (THE REBUILD PLAN R4). Its whole
 * job at startup: write one boot marker line to private storage
 * and arm the crash handler — nothing else. Application.onCreate
 * is not overridden; startup does nothing beyond this.
 *
 * The handler is the bare line's proven shape: the trace goes to
 * crash-bare-latest.txt in the app's external and private files,
 * and also drops syncfm-crash.txt into Downloads via MediaStore,
 * which the file manager is allowed to open. There are no
 * version-gated framework references anywhere in this class:
 * the MediaStore attempt is unconditional inside its try/catch,
 * so a phone where that route does not exist simply lands in
 * the catch, and nothing here can fail to resolve at load.
 * The witness never throws.
 */
public class WitnessApp extends Application {

    @Override
    protected void attachBaseContext(Context base) {
        super.attachBaseContext(base);
        bootMarker(base);
        final Thread.UncaughtExceptionHandler previous =
                Thread.getDefaultUncaughtExceptionHandler();
        Thread.setDefaultUncaughtExceptionHandler(new Thread.UncaughtExceptionHandler() {
            @Override
            public void uncaughtException(Thread thread, Throwable error) {
                try {
                    StringWriter sw = new StringWriter();
                    error.printStackTrace(new PrintWriter(sw));
                    String stamp = new SimpleDateFormat(
                            "yyyy-MM-dd HH:mm:ss", Locale.CANADA).format(new Date());
                    String text = "sync fm witness trace\n"
                            + "time: " + stamp + "\n"
                            + "thread: " + thread.getName() + "\n"
                            + "error: " + error + "\n\n"
                            + sw.toString();
                    try {
                        File ext = getExternalFilesDir(null);
                        if (ext != null) {
                            write(new File(ext, "crash-bare-latest.txt"), text);
                        }
                    } catch (Throwable ignored) {}
                    try {
                        write(new File(getFilesDir(), "crash-bare-latest.txt"), text);
                    } catch (Throwable ignored) {}
                    // Downloads, via MediaStore, attempted
                    // unconditionally inside its guard: this class
                    // carries no version checks at all (R4), so
                    // nothing in it can fail to resolve on an
                    // older phone — a route that does not exist
                    // lands in the catch.
                    try {
                        ContentResolver cr = getContentResolver();
                        ContentValues cv = new ContentValues();
                        cv.put(MediaStore.Downloads.DISPLAY_NAME, "syncfm-crash.txt");
                        cv.put(MediaStore.Downloads.MIME_TYPE, "text/plain");
                        cv.put(MediaStore.Downloads.RELATIVE_PATH,
                                Environment.DIRECTORY_DOWNLOADS);
                        Uri uri = cr.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, cv);
                        if (uri != null) {
                            OutputStream os = cr.openOutputStream(uri);
                            if (os != null) {
                                try {
                                    os.write(text.getBytes(StandardCharsets.UTF_8));
                                } finally {
                                    os.close();
                                }
                            }
                        }
                    } catch (Throwable ignored) {}
                } catch (Throwable ignored) {
                    // The witness never throws.
                } finally {
                    if (previous != null) {
                        previous.uncaughtException(thread, error);
                    }
                }
            }
        });
    }

    /** One line in private storage: this process started. */
    private static void bootMarker(Context ctx) {
        try {
            String stamp = new SimpleDateFormat(
                    "yyyy-MM-dd HH:mm:ss", Locale.CANADA).format(new Date());
            FileWriter w = new FileWriter(
                    new File(ctx.getFilesDir(), "witness-boot.txt"), true);
            w.write("BOOT " + stamp + "\n");
            w.close();
        } catch (Throwable ignored) {
            // The witness never throws.
        }
    }

    private static void write(File f, String text) {
        FileWriter w = null;
        try {
            w = new FileWriter(f, false);
            w.write(text);
        } catch (Throwable ignored) {
        } finally {
            if (w != null) {
                try { w.close(); } catch (Throwable ignored) {}
            }
        }
    }
}
