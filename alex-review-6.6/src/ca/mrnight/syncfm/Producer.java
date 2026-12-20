package ca.mrnight.syncfm;

import android.content.Context;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.io.FileWriter;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Date;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;

/**
 * The Producer (Ben, 2026-12-16): the chair between the Scout and
 * the Writer. "We have no one to validate if that story has been
 * told or not so as along with the scout and writer we need a
 * producer he summarizes what the scout finds compares it to
 * stories already told determines if it's new then it goes to
 * the writer."
 *
 * Every story carries an ID number, assigned here. A story is no
 * longer fresh as soon as it is told (Ben's governing sentence).
 * There is no expiry on the book.
 *
 * The told register is register v2: every told entry carries
 * its ID, title, source link, the moment it was told, and its
 * gist, in told-register.txt on the shelf (the app's private
 * folder when the shelf grant is absent). Register files
 * written before 2.3 (v1: ID + title lines) still load in
 * full: those entries carry no link, gist or timestamp. New
 * lines are always written in v2 form, so a live register
 * migrates forward line by line without ever losing an entry;
 * the private→shelf merge (2.1) carries the v2 fields across
 * with the story. The register's fields and file format are
 * unchanged by 2.9.
 *
 * 2.9 — the doorway stripped to certainty (Ben's tap,
 * 2026-12-17 17:50; SYNC-FM-2.9-SCOPE-2026-12-17; the case in
 * NVIDIA-LANE-CASE-2026-12-17). The 1.1 comparison named the
 * difference between the station that worked and the station
 * that gathers: 1.1's cycle had one gate — "have we aired
 * this exact title?" — and everything since was added in that
 * doorway. The resemblance machinery that grew there (the
 * book's title-similarity and gist-sameness refusals of 2.0,
 * the grey zone and the context judge of 2.3, whose unjudged
 * default was treated-as-told) is REMOVED, code and all. A
 * candidate is now refused only on proof: its normalised
 * title matches a told entry exactly, or its source link
 * matches a told entry. The link and gist still ride in the
 * register — the link is one of the two proofs — but
 * sameness of wording no longer refuses anything, and no lane
 * is ever consulted on the way to the pen. The named cost is
 * Ben's, accepted at the tap: a story re-headlined by another
 * outlet under a different link can air twice.
 *
 * 4.0 (SYNC-FM-4.0-TOLD-CHECK-SCOPE-2026-12-18): the book
 * gains a READ-ONLY told lookup, isTold — the same two proofs
 * as validate, asked as a question that changes nothing: it
 * mints no ID, adopts no entry, writes no line. The Scout's
 * gather asks it of every merged story BEFORE the pile cap,
 * so the cap shapes a pile of untold stories only — the fix
 * for the told window the 3.9 Cycle Trace convicted (pre-cap
 * 23, pile 11, allowed 0: the freshest twelve were all told
 * and the cap never let the book see below them). validate
 * itself is untouched: adoption and markTold still happen
 * only for stories actually taken, exactly as before.
 *
 * 6.5 (the bare pipeline): the valve is OUT — the two
 * reads it added here in 5.0 were removed whole
 * (RETELL_DEPTH, retellCandidate, retellTold). The book
 * is back to its one job: proof at the doorway
 * (validate, isTold) and the told marking of stories
 * actually taken.
 */
public class Producer {

    private static final Set<String> STOP = new HashSet<String>();
    static {
        String[] w = {"the", "and", "for", "with", "that", "this", "from",
                "says", "say", "new", "news", "after", "over", "under",
                "into", "will", "has", "have", "are", "was", "were", "its",
                "it", "in", "on", "of", "to", "a", "an", "as", "at", "by",
                "be", "or", "not", "but", "can", "could", "would", "how",
                "why", "what", "when", "who", "his", "her", "their", "our",
                "your", "than", "then", "more", "most", "first", "one",
                "two", "amid", "about", "just", "like", "get", "gets"};
        for (String s : w) {
            STOP.add(s);
        }
    }

    static class Entry {
        int id;
        String title;
        String key;
        Set<String> tokens;
        boolean told;
        /** True when this story was told in the current session
         *  (marked told since this Producer was constructed);
         *  entries loaded from the register file stay false. */
        boolean sessionTold;
        /** Register v2 fields; empty/zero for v1 back-catalogue
         *  entries, which are guarded by title alone. */
        String link = "";
        String gist = "";
        Set<String> gistTokens = new HashSet<String>();
        long toldAtMs = 0;
    }

    private final Context ctx;
    private final List<Entry> known = new ArrayList<Entry>();
    private final Map<String, Entry> byKey = new HashMap<String, Entry>();
    private int nextId = 1;

    public Producer(Context ctx) {
        this.ctx = ctx.getApplicationContext();
        load();
    }

    // ------------------------------------------------------------ register

    private File registerFile() {
        if (Shelf.shelfGranted()) {
            File dir = Shelf.shelfDir();
            dir.mkdirs();
            return new File(dir, "told-register.txt");
        }
        return new File(ctx.getFilesDir(), "told-register.txt");
    }

    private void load() {
        File f = registerFile();
        if (f.isFile()) {
            readRegister(f);
        }
        mergePrivateRegister(f);
        if (known.isEmpty()) {
            convertLegacy();
        }
    }

    /**
     * One register line, either format. v1: "id \t title".
     * v2: "id \t title \t link \t toldAtMs \t gist" — the gist
     * rides last because it is the least controlled field.
     * Returns null for a line that carries no story.
     */
    private static Entry parseLine(String line) {
        if (line == null) {
            return null;
        }
        String[] parts = line.split("\t", 5);
        if (parts.length < 2) {
            return null;
        }
        Entry e = new Entry();
        try {
            e.id = Integer.parseInt(parts[0].trim());
        } catch (NumberFormatException nfe) {
            return null;
        }
        e.title = parts[1].trim();
        if (e.title.isEmpty()) {
            return null;
        }
        if (parts.length >= 3) {
            e.link = parts[2].trim();
        }
        if (parts.length >= 4) {
            try {
                e.toldAtMs = Long.parseLong(parts[3].trim());
            } catch (NumberFormatException ignored) {
                e.toldAtMs = 0;
            }
        }
        if (parts.length >= 5) {
            e.gist = parts[4].trim();
        }
        e.key = titleKey(e.title);
        e.tokens = tokens(e.key);
        e.gistTokens = tokens(titleKey(e.gist));
        e.told = true;
        return e;
    }

    private void adopt(Entry e) {
        known.add(e);
        byKey.put(e.key, e);
        if (e.id >= nextId) {
            nextId = e.id + 1;
        }
    }

    /**
     * Register continuity, hardened (2.1, thing 4b): if the shelf
     * grant arrived after the station had already written a
     * register into its private folder, that history moves into
     * the shelf register on first shelf access — entries the
     * shelf already knows are skipped (dedupe by normalised
     * title), an ID already taken by a different story is
     * renumbered, and the private file is removed so the merge
     * happens exactly once. One register, on the shelf, from the
     * station's first breath after the grant. 2.3: the merge
     * parses full v2 lines, so a private history written by 2.3
     * carries its links, gists and timestamps onto the shelf
     * with it.
     */
    private void mergePrivateRegister(File active) {
        try {
            if (!Shelf.shelfGranted()) {
                return;
            }
            File priv = new File(ctx.getFilesDir(), "told-register.txt");
            if (!priv.isFile() || priv.equals(active)) {
                return;
            }
            List<Entry> lines = new ArrayList<Entry>();
            BufferedReader r = new BufferedReader(new FileReader(priv));
            String line;
            while ((line = r.readLine()) != null) {
                Entry e = parseLine(line);
                if (e != null) {
                    lines.add(e);
                }
            }
            r.close();
            for (Entry e : lines) {
                if (byKey.containsKey(e.key)) {
                    continue; // the shelf already knows this story
                }
                if (e.id <= 0 || idInUse(e.id)) {
                    e.id = nextId++;
                } else if (e.id >= nextId) {
                    nextId = e.id + 1;
                }
                adopt(e);
                appendLine(e);
            }
            priv.delete();
        } catch (Exception ignored) {}
    }

    private boolean idInUse(int id) {
        for (Entry e : known) {
            if (e.id == id) {
                return true;
            }
        }
        return false;
    }

    private void readRegister(File f) {
        try {
            BufferedReader r = new BufferedReader(new FileReader(f));
            String line;
            while ((line = r.readLine()) != null) {
                Entry e = parseLine(line);
                if (e != null) {
                    adopt(e);
                }
            }
            r.close();
        } catch (Exception ignored) {}
    }

    /** The 1.1 registry (link/headline lines) becomes ID + title entries. */
    private void convertLegacy() {
        try {
            File legacy = new File(ctx.getFilesDir(), "aired-registry.txt");
            if (!legacy.isFile()) {
                return;
            }
            BufferedReader r = new BufferedReader(new FileReader(legacy));
            String line;
            List<String> titles = new ArrayList<String>();
            while ((line = r.readLine()) != null) {
                String[] parts = line.split("\t", 3);
                if (parts.length == 3 && "T".equals(parts[0])) {
                    titles.add(parts[2]);
                }
            }
            r.close();
            for (String t : titles) {
                if (byKey.containsKey(t)) {
                    continue;
                }
                Entry e = new Entry();
                e.id = nextId++;
                e.title = t;
                e.key = t;
                e.tokens = tokens(t);
                e.told = true;
                known.add(e);
                byKey.put(e.key, e);
                appendLine(e);
            }
        } catch (Exception ignored) {}
    }

    /** Fields ride one-per-column; control characters never do. */
    private static String field(String s) {
        if (s == null) {
            return "";
        }
        return s.replace('\t', ' ').replace('\n', ' ').replace('\r', ' ')
                .replaceAll("\\s+", " ").trim();
    }

    private void appendLine(Entry e) {
        try {
            FileWriter w = new FileWriter(registerFile(), true);
            w.write(e.id + "\t" + field(e.title) + "\t" + field(e.link)
                    + "\t" + e.toldAtMs + "\t" + field(e.gist) + "\n");
            w.close();
        } catch (Exception ignored) {}
    }

    // ------------------------------------------------------------ title keys

    static String titleKey(String title) {
        if (title == null) {
            return "";
        }
        String t = title.toLowerCase()
                .replaceAll("[^a-z0-9 ]", " ")
                .replaceAll("\\s+", " ").trim();
        if (t.startsWith("the ")) {
            t = t.substring(4);
        }
        if (t.startsWith("a ")) {
            t = t.substring(2);
        }
        if (t.startsWith("an ")) {
            t = t.substring(3);
        }
        return t;
    }

    static Set<String> tokens(String key) {
        Set<String> out = new HashSet<String>();
        for (String w : key.split(" ")) {
            if (w.length() >= 2 && !STOP.contains(w)) {
                out.add(w);
            }
        }
        return out;
    }

    /**
     * Rule on one candidate. Returns its story ID when it is NEW
     * (assigning the next number on first sight, and returning the
     * same number when an accepted-but-untold story is presented
     * again), or -1 when it has already been told.
     *
     * The decision path is the 2.9 law — refusal on proof only,
     * in order: the book's exact title, the book's source link.
     * Past those two checks the candidate is accepted; no
     * resemblance is measured and no lane is consulted.
     */
    public synchronized int validate(Scout.Story st) {
        String key = titleKey(st.title);
        Entry exact = byKey.get(key);
        if (exact != null) {
            return exact.told ? -1 : exact.id;
        }
        // the book: the same item re-found by its source link,
        // however the feed re-headlines it today
        String link = st.link == null ? "" : st.link.trim();
        if (!link.isEmpty()) {
            for (Entry e : known) {
                if (e.told && !e.link.isEmpty() && e.link.equals(link)) {
                    return -1;
                }
            }
        }
        Entry e = new Entry();
        e.id = nextId++;
        e.title = st.title;
        e.key = key;
        e.tokens = tokens(key);
        e.link = link;
        e.gist = st.gist == null ? "" : st.gist;
        e.gistTokens = tokens(titleKey(e.gist));
        e.told = false;
        known.add(e);
        byKey.put(key, e);
        return e.id;
    }

    /**
     * The doorway asked as a question (4.0): has this story
     * been TOLD? The same two proofs as validate, in the same
     * order — the book's exact title, then the book's source
     * link — and nothing else is read into it. The difference
     * is what the asking does: nothing. No ID is minted, no
     * entry adopted, no line written; an untold story is
     * exactly as unknown after the question as before it.
     * The gather asks this of the merged pile before the cap
     * (Scout.dropTold); validate remains the only door a
     * story is ever taken through.
     */
    public synchronized boolean isTold(Scout.Story st) {
        String key = titleKey(st.title);
        Entry exact = byKey.get(key);
        if (exact != null) {
            return exact.told;
        }
        String link = st.link == null ? "" : st.link.trim();
        if (!link.isEmpty()) {
            for (Entry e : known) {
                if (e.told && !e.link.isEmpty() && e.link.equals(link)) {
                    return true;
                }
            }
        }
        return false;
    }

    /** The story has been written for air: its number enters the register. */
    public synchronized void markTold(int id) {
        for (Entry e : known) {
            if (e.id == id) {
                if (!e.told) {
                    e.told = true;
                    // told in this run: the session flag and
                    // the register timestamp ride along
                    e.sessionTold = true;
                    e.toldAtMs = System.currentTimeMillis();
                    appendLine(e);
                }
                return;
            }
        }
    }

    /**
     * ID + title + told-date triples, in the order told — the
     * data path of SETUP's told-register readout. The date is
     * formatted for the page ("17 Dec 13:02"); it is empty for
     * back-catalogue entries, which carry no timestamp.
     */
    public synchronized List<String[]> toldList() {
        List<String[]> out = new ArrayList<String[]>();
        SimpleDateFormat fmt =
                new SimpleDateFormat("d MMM HH:mm", Locale.US);
        for (Entry e : known) {
            if (e.told) {
                String when = e.toldAtMs > 0
                        ? fmt.format(new Date(e.toldAtMs)) : "";
                out.add(new String[]{String.valueOf(e.id), e.title, when});
            }
        }
        return out;
    }

    public synchronized int toldCount() {
        int n = 0;
        for (Entry e : known) {
            if (e.told) {
                n++;
            }
        }
        return n;
    }
}
