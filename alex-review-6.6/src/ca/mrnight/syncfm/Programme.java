package ca.mrnight.syncfm;

import android.content.Context;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.util.Calendar;

/**
 * Programme schedule machinery (list item 4). The schedule lives
 * in programmes.txt on the shelf, one line per block:
 *
 *   HH-HH&lt;TAB&gt;name&lt;TAB&gt;strand&lt;TAB&gt;minWords&lt;TAB&gt;maxWords
 *
 * with strand one of ai, science, space, home. No file, or no
 * block covering the current hour, means no programme: the
 * station runs exactly as it did before this machinery existed.
 * The programmes themselves — names, hours, mixes — are Ben's
 * design sitting, still owed; nothing is invented here.
 *
 * 5.1 (the power audit §7 item 7): strandIndex() is removed —
 * it indexed the strand vocabulary (ai / science / space) the
 * 3.6 block machine made readerless and 5.0 deleted from the
 * registry, and nothing has called it since. The strand FIELD
 * stays: it is a column of Ben's programmes.txt format, read
 * at parse exactly as before.
 */
public class Programme {

    public final String name;
    public final String strand;
    public final int minWords;
    public final int maxWords;

    private Programme(String name, String strand, int minWords, int maxWords) {
        this.name = name;
        this.strand = strand;
        this.minWords = minWords;
        this.maxWords = maxWords;
    }

    /** The block covering the current hour, or null when there is none. */
    public static Programme current(Context ctx) {
        if (!Shelf.shelfGranted()) {
            return null;
        }
        File f = new File(Shelf.shelfDir(), "programmes.txt");
        if (!f.isFile()) {
            return null;
        }
        int hour = Calendar.getInstance().get(Calendar.HOUR_OF_DAY);
        try {
            BufferedReader r = new BufferedReader(new FileReader(f));
            String line;
            Programme found = null;
            while ((line = r.readLine()) != null) {
                line = line.trim();
                if (line.isEmpty() || line.startsWith("#")) {
                    continue;
                }
                String[] parts = line.split("\t");
                if (parts.length != 5) {
                    continue;
                }
                String[] span = parts[0].split("-");
                if (span.length != 2) {
                    continue;
                }
                int start = Integer.parseInt(span[0].trim());
                int end = Integer.parseInt(span[1].trim());
                int min = Integer.parseInt(parts[3].trim());
                int max = Integer.parseInt(parts[4].trim());
                if (covers(hour, start, end)) {
                    found = new Programme(parts[1].trim(), parts[2].trim(), min, max);
                    break;
                }
            }
            r.close();
            return found;
        } catch (Exception e) {
            return null;
        }
    }

    private static boolean covers(int hour, int start, int end) {
        if (start == end) {
            return true; // a whole-day block
        }
        if (start < end) {
            return hour >= start && hour < end;
        }
        return hour >= start || hour < end; // wraps past midnight
    }
}
