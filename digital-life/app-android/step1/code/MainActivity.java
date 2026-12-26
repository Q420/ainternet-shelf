package ca.mrnight.myguy.step1test;

import android.app.Activity;
import android.os.Bundle;
import android.widget.ScrollView;
import android.widget.TextView;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;

public class MainActivity extends Activity {

    private TextView text;
    private final StringBuilder log = new StringBuilder();

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        text = new TextView(this);
        text.setText("My Guy — Step 1 Test\n\nPreparing Python…");
        text.setTextSize(15f);
        text.setPadding(40, 60, 40, 40);
        ScrollView scroll = new ScrollView(this);
        scroll.addView(text);
        setContentView(scroll);
        new Thread(this::runTest).start();
    }

    private void show(String s) {
        runOnUiThread(() -> text.setText(s));
    }

    private void extractPayload() throws Exception {
        File root = new File(getFilesDir(), "python");
        File ready = new File(root, ".ready-v3");
        if (ready.exists()) return;
        InputStream raw = getAssets().open("payload.zip");
        ZipInputStream zip = new ZipInputStream(raw);
        ZipEntry entry;
        byte[] buf = new byte[65536];
        while ((entry = zip.getNextEntry()) != null) {
            File out = new File(root, entry.getName());
            if (entry.isDirectory()) {
                out.mkdirs();
                continue;
            }
            out.getParentFile().mkdirs();
            FileOutputStream fos = new FileOutputStream(out);
            int n;
            while ((n = zip.read(buf)) > 0) fos.write(buf, 0, n);
            fos.close();
        }
        zip.close();
        new File(root, "bin/python3").setExecutable(true, false);
        FileOutputStream fos = new FileOutputStream(ready);
        fos.write(1);
        fos.close();
    }

    private void runTest() {
        try {
            extractPayload();
            File root = new File(getFilesDir(), "python");
            File work = new File(getFilesDir(), "step1work");
            work.mkdirs();
            // Android (targetSdk 29+) forbids exec from the writable
            // data dir, so the interpreter binary ships as a native
            // library and runs from the read-only native lib dir.
            String pythonBin = getApplicationInfo().nativeLibraryDir
                    + "/libpython3.so";
            ProcessBuilder pb = new ProcessBuilder(
                    pythonBin,
                    new File(root, "app/step1_main.py").getAbsolutePath(),
                    work.getAbsolutePath());
            pb.environment().put("PYTHONHOME", root.getAbsolutePath());
            pb.environment().put("LD_LIBRARY_PATH",
                    new File(root, "lib").getAbsolutePath() + ":"
                            + getApplicationInfo().nativeLibraryDir);
            pb.environment().put("PYTHONPATH",
                    new File(root, "app").getAbsolutePath());
            pb.environment().put("TMPDIR", getCacheDir().getAbsolutePath());
            // The embedded Python has no system tz database and no
            // CA bundle in its compiled-in paths (both live in the
            // Termux app's own prefix, which does not exist here).
            // The payload carries both; point the interpreter at
            // them before it starts.
            pb.environment().put("PYTHONTZPATH",
                    new File(root, "tzdata").getAbsolutePath());
            pb.environment().put("TZDIR",
                    new File(root, "tzdata").getAbsolutePath());
            pb.environment().put("SSL_CERT_FILE",
                    new File(root, "cacert.pem").getAbsolutePath());
            pb.redirectErrorStream(true);
            Process proc = pb.start();
            BufferedReader reader = new BufferedReader(
                    new InputStreamReader(proc.getInputStream()));
            String line;
            while ((line = reader.readLine()) != null) {
                log.append(line).append("\n");
                show(log.toString());
            }
            int code = proc.waitFor();
            log.append("\n(exit ").append(code).append(")");
            show(log.toString());
        } catch (Exception e) {
            show("My Guy — Step 1 Test FAILED TO RUN\n"
                    + e.getClass().getSimpleName() + ": " + e.getMessage());
        }
    }
}
