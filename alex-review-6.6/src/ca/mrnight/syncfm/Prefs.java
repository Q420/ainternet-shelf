package ca.mrnight.syncfm;

import android.content.Context;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.io.FileWriter;

/**
 * The listener file (list item 8, first cut). Userpreference.md
 * ships with the radio as a template; each listener's copy fills
 * out for them personally (Ben's framing, 2026-12-16: "this is a
 * custom personalized radio so that document ships with it and
 * each person that uses it has that document filled out for them
 * personally"). It lives on the shelf when the all-files grant is
 * present, in the app's private folder when it is not.
 *
 * The station reads the file — nothing more. No scoring engine,
 * no learning-into: that layer is out of this scope.
 */
public class Prefs {

    static final String FILE_NAME = "Userpreference.md";

    static final String TEMPLATE =
            "# My sync fm listener file\n"
            + "\n"
            + "## About me\n"
            + "\n"
            + "## I care about\n"
            + "\n"
            + "## Less of\n"
            + "\n"
            + "## How I like it told\n";

    public static File prefsFile(Context ctx) {
        if (Shelf.shelfGranted()) {
            File dir = Shelf.shelfDir();
            dir.mkdirs();
            return new File(dir, FILE_NAME);
        }
        return new File(ctx.getFilesDir(), FILE_NAME);
    }

    /** Write the template where the listener can find it, once. */
    public static void ensureTemplate(Context ctx) {
        try {
            File f = prefsFile(ctx);
            if (!f.isFile()) {
                FileWriter w = new FileWriter(f);
                w.write(TEMPLATE);
                w.close();
            }
        } catch (Exception ignored) {}
    }

    /**
     * The listener's own words, capped at ~1200 chars — or null
     * when the file is still the untouched template (headings
     * only, nothing written under them).
     */
    public static String readPreferences(Context ctx) {
        try {
            File f = prefsFile(ctx);
            if (!f.isFile()) {
                return null;
            }
            StringBuilder sb = new StringBuilder();
            BufferedReader r = new BufferedReader(new FileReader(f));
            String line;
            while ((line = r.readLine()) != null) {
                sb.append(line).append('\n');
            }
            r.close();
            String content = sb.toString().trim();
            if (content.length() == 0 || content.equals(TEMPLATE.trim())) {
                return null;
            }
            StringBuilder body = new StringBuilder();
            for (String l : content.split("\n")) {
                String t = l.trim();
                if (t.length() > 0 && !t.startsWith("#")) {
                    body.append(t).append(' ');
                }
            }
            if (body.toString().trim().length() == 0) {
                return null;
            }
            return content.length() > 1200 ? content.substring(0, 1200) : content;
        } catch (Exception e) {
            return null;
        }
    }
}
