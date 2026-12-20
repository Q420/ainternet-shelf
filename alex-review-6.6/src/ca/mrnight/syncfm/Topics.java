package ca.mrnight.syncfm;

import android.content.Context;

import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.io.FileWriter;
import java.net.URI;
import java.util.ArrayList;
import java.util.List;

/**
 * The listener's own topics (3.2 — Ben's correction, standing
 * since 2026-12-17: a topics manager means the listener can
 * add their own topics, not the on/off toggles that shipped;
 * called up 2026-12-18 and shaped by his ruling, verbatim:
 * "No changes to mechanics. They act the same as current
 * tags." SYNC-FM-3.2-TOPICS-SCOPE-2026-12-18).
 *
 * A custom topic is a strand in the existing machinery,
 * nothing new invented for it: a name and a list of feeds,
 * exactly as a built-in tag carries its feeds. The topics
 * live in topics.txt — on the shared shelf, beside the
 * register and the programme file, when the all-files
 * grant stands, and in the app's private store when it
 * does not (6.4 — the two homes, at the foot of this
 * header), so they survive the fresh-install delivery
 * rule either way. One line per feed —
 *
 *   name &lt;TAB&gt; feed URL
 *
 * The same name on several lines is one topic with several
 * feeds. Malformed lines are ignored; a missing file means
 * no custom topics. The file is read when the engine starts
 * and when the drawer opens, so an edit lands without a
 * reinstall (the load below is cached on the file's stamp,
 * so the per-cycle read costs a stat, not a parse).
 *
 * A custom topic's identity is its NAME: a steer to it is
 * keyed by the name, the last steer persists by name
 * across restarts, and a name that no longer exists is
 * simply dropped (3.7 — there is no SYNC to fall back
 * to; SYNC is the radio). The pure seams (parse,
 * serialize, the list surgery, the registration's table
 * and filter) are package-visible statics so the bench
 * drives the shipped logic itself.
 *
 * 3.3 — name-only topics (Ben's ruling, 2026-12-18 14:12:
 * "Name only would be ideal lol — especially once we're
 * selling the app"; SYNC-FM-3.3-NAME-ONLY-SCOPE-2026-12-18).
 * A listener cannot be asked for RSS plumbing, so the add
 * form takes a name and nothing else. A topic added by
 * name alone carries a bare line in topics.txt — just the
 * name. (3.3 stood a constructed news-search feed in its
 * table; Ben killed that design the same day — "That's
 * not going to work" — and 3.5 replaces it, below.)
 *
 * 3.5 — the Topic Identity Plan
 * (SYNC-FM-TOPIC-IDENTITY-PLAN-2026-12-18; Ben's law:
 * "Every new topic needs to be treated exactly the same"
 * as the existing three, and the stock three will one
 * day be removed, leaving the station on user input
 * alone). This class is now the REGISTRATION surface and
 * the persistence: the shelf file stands as it always
 * has, and each topic in it registers as a strand in the
 * Scout's one registry — a topic with feeds of its own
 * registers those feeds as its table, unfiltered (his
 * chosen feeds are the topic); a bare name registers the
 * whole verified catalogue as its table, with its own
 * name as the filter. The constructed search feed is
 * deleted outright, and the catalogue stands in its
 * place. The separate species' seams (the prefixed
 * braid keys, lean resolution against this table) are
 * gone with it: the braid's order and the steer's
 * resolution are the registry's, by name.
 *
 * 5.0 — the default topics seed (Ben's correction,
 * 2026-12-19 06:09, amending the 5.0 scope's §2:
 * "Add my topics back — add custom, not hard coded").
 * Ben's ten topics ship INSIDE the app as a seed of
 * names, and reach the station through this class's own
 * door: at engine start, any seeded name not already in
 * topics.txt is added to it — persisted, as a bare line,
 * registering as an ordinary custom topic (FROM THE
 * CATALOGUE, removable, togglable, steerable like any
 * other). They are never hard-coded strands. Where all
 * ten already stand in the file — Ben's phone — the seed
 * changes nothing and duplicates nothing; on a fresh
 * install the ten appear as custom topics.
 *
 * 6.4 — TWO HOMES (the 6.4 scope paper §3: the owed
 * half of the 6.2 bundle). Through 6.3 this class was
 * shelf-or-nothing: load() returned EMPTY whenever the
 * all-files grant was absent, the seed loaded through
 * the same gate, and store() refused ungranted writes
 * — so every fresh package (the grant is per-package)
 * opened with "No topics configured" until the listener
 * worked the grant, and 6.2 shipped that diagnosis as
 * the delivery. Now Topics keeps the discipline
 * Prefs, the Producer and PhononVoice already have:
 * the shelf's topics.txt when the grant
 * stands, the app's private store when it does not —
 * the live home is the one in force, the seed applies
 * to it, and store() writes to it instead of refusing.
 * When the grant lands and a shelf file exists, the
 * shelf list governs and the private list folds in —
 * names the shelf does not carry, appended in private
 * order, nothing standing twice (the register-merge
 * discipline of 2.1); with no shelf file, the private
 * list carries forward whole. A store taken while the
 * grant stands writes the live table to BOTH homes, so
 * a removal cannot resurrect from the stale home and a
 * grant later lost loses nothing. Nothing is deleted
 * from either home, ever.
 */
public class Topics {

    /** One custom topic: a name, its explicit feeds as
     *  {source label, URL} pairs in file order — the same
     *  shape the Scout's diet carries for a built-in tag —
     *  and a nameOnly flag: the topic carries a bare line
     *  in the file (3.3's name-only add). What the topic
     *  REGISTERS as is tableFor/filterFor's word, below. */
    public static class Topic {
        public final String name;
        public final List<String[]> feeds = new ArrayList<String[]>();
        public boolean nameOnly = false;

        Topic(String name) {
            this.name = name;
        }

        /** The topic's own feeds as the Scout's table
         *  shape: {source, url} rows, the explicit feeds in
         *  file order. A name-only topic's own table is
         *  empty — the catalogue stands in for it at
         *  registration, not here. */
        public String[][] feedTable() {
            List<String[]> rows =
                    new ArrayList<String[]>(feeds);
            return rows.toArray(new String[rows.size()][]);
        }
    }

    // ------------------------------------------------------------ registration

    /**
     * The feed table a topic registers with (3.5 — the
     * Identity Plan §2): its own feeds when it has any —
     * his chosen feeds are the topic — and the whole
     * verified catalogue when it has none.
     */
    static String[][] tableFor(Topic t) {
        if (t == null) {
            return new String[0][];
        }
        if (!t.feeds.isEmpty()) {
            return t.feedTable();
        }
        return Scout.CATALOGUE;
    }

    /**
     * The filter a topic registers with: none when it has
     * feeds of its own (they are its curation, as a
     * built-in's diet is its), and its own name when the
     * catalogue is its table — the name is what makes the
     * catalogue's stories ITS stories.
     */
    static String filterFor(Topic t) {
        if (t == null || !t.feeds.isEmpty()) {
            return null;
        }
        return t.name;
    }

    /** The names this class has stood in the registry —
     *  a sync takes exactly these back out before standing
     *  the current table in, so a removed or renamed topic
     *  leaves no ghost strand behind. */
    private static final List<String> syncedNames =
            new ArrayList<String>();

    /**
     * Stand a topics table in the Scout's registry (3.5):
     * the previously synced topics come out, and each
     * topic in the table registers in file order, after
     * the built-ins — the braid's standing order falls out
     * of the registration order itself. Called by the
     * service on every cycle, off the same fresh load it
     * has always read, so a drawer edit or a hand edit
     * lands on the next cycle. Package-visible so the
     * bench drives the shipped sync itself.
     */
    public static synchronized void syncRegistry(List<Topic> topics) {
        for (String n : syncedNames) {
            Scout.unregister(n);
        }
        syncedNames.clear();
        if (topics == null) {
            return;
        }
        for (Topic t : topics) {
            Scout.register(t.name, tableFor(t), filterFor(t));
            syncedNames.add(t.name);
        }
    }

    /**
     * Two tables carry the same topics (5.1 — the power
     * audit §7 item 6): same names in the same order, the
     * same name-only flags, the same feed URLs in the
     * same order. The service's rotation-refresh gate
     * reads this: the registry surgery above runs only
     * when the shelf's table actually moved against the
     * table the service last stood in — through 5.0 the
     * sync ran on every writer cycle, 2-second cadence
     * included, although the load itself was already
     * stamp-cached and nothing could have changed that
     * this comparison would not catch. A feed's source
     * label is derived from its URL at parse (sourceLabel),
     * so the URLs carry the comparison whole. Package-
     * visible so the bench drives the shipped comparison.
     */
    static boolean sameTable(List<Topic> a, List<Topic> b) {
        if (a == b) {
            return true;
        }
        if (a == null || b == null || a.size() != b.size()) {
            return false;
        }
        for (int i = 0; i < a.size(); i++) {
            Topic x = a.get(i);
            Topic y = b.get(i);
            if (!x.name.equals(y.name) || x.nameOnly != y.nameOnly
                    || x.feeds.size() != y.feeds.size()) {
                return false;
            }
            for (int j = 0; j < x.feeds.size(); j++) {
                if (!x.feeds.get(j)[1].equals(y.feeds.get(j)[1])) {
                    return false;
                }
            }
        }
        return true;
    }

    // ------------------------------------------------------------ the file

    /** The shelf home's file — the fuller record when
     *  the grant stands (6.4). */
    static File shelfTopicsFile() {
        return new File(Shelf.shelfDir(), "topics.txt");
    }

    /** The private home's file (6.4): the app's own
     *  store, the live home whenever the grant does not
     *  stand — the address the register has always
     *  fallen back to. */
    static File privateTopicsFile(Context ctx) {
        return new File(ctx.getFilesDir(), "topics.txt");
    }

    /** The live home's file (6.4): the shelf when the
     *  grant stands, the private store when it does
     *  not. A store taken in a state writes here first. */
    static File liveTopicsFile(Context ctx) {
        return Shelf.shelfGranted()
                ? shelfTopicsFile() : privateTopicsFile(ctx);
    }

    private static List<Topic> cache;
    private static String cacheKey;

    /** A file's cache stamp: path, modification time
     *  and length — or a dash when the file is absent.
     *  The per-cycle load costs stats, not parses, as
     *  it always has. */
    private static String stampOf(File f) {
        return f.getAbsolutePath() + ":"
                + (f.isFile() ? f.lastModified() + ":" + f.length() : "-");
    }

    /** One home's table, parsed; an absent or unreadable
     *  file is an empty table, as a missing topics.txt
     *  has always meant no custom topics from that home. */
    private static List<Topic> readTopics(File f) {
        if (!f.isFile()) {
            return new ArrayList<Topic>();
        }
        try {
            BufferedReader r = new BufferedReader(new FileReader(f));
            StringBuilder sb = new StringBuilder();
            String line;
            while ((line = r.readLine()) != null) {
                sb.append(line).append('\n');
            }
            r.close();
            return parse(sb.toString());
        } catch (Exception ignored) {
            return new ArrayList<Topic>();
        }
    }

    /**
     * The custom topics, in the live table's order
     * (6.4 — the two homes). Ungranted, the table is the
     * private home's. Granted, the shelf list governs:
     * its order and its shape of every name it carries,
     * with the private home's names the shelf does not
     * carry folded in behind, in private order — nothing
     * standing twice (the register-merge discipline of
     * 2.1). Granted with no shelf file yet, the private
     * list carries forward whole. Cached on both files'
     * stamps; the drawer's own writes invalidate the
     * cache, and an outside edit (Ben editing topics.txt
     * in his file manager) lands at the next read whose
     * stamp has moved.
     */
    public static synchronized List<Topic> load(Context ctx) {
        File shelfF = shelfTopicsFile();
        File privF = privateTopicsFile(ctx);
        boolean granted = Shelf.shelfGranted();
        String key = (granted ? "S|" : "P|")
                + stampOf(shelfF) + "|" + stampOf(privF);
        if (cache != null && key.equals(cacheKey)) {
            return cache;
        }
        List<Topic> out;
        if (!granted) {
            out = readTopics(privF);
        } else if (shelfF.isFile()) {
            out = readTopics(shelfF);
            for (Topic t : readTopics(privF)) {
                if (findIn(out, t.name) == null) {
                    out.add(t);
                }
            }
        } else {
            out = readTopics(privF);
        }
        cache = out;
        cacheKey = key;
        return cache;
    }

    /** Write a table to one home's file, in serialize's
     *  shape. False when the write fails. */
    private static boolean writeTopics(File f, String text) {
        try {
            File dir = f.getParentFile();
            if (dir != null) {
                dir.mkdirs();
            }
            FileWriter w = new FileWriter(f, false);
            w.write(text);
            w.close();
            return true;
        } catch (Exception e) {
            return false;
        }
    }

    /** Write the whole table back to the live home, in
     *  serialize's shape (6.4): the shelf when the grant
     *  stands, the private store when it does not —
     *  never a refusal for want of the grant. A store
     *  taken while the grant stands writes the private
     *  home's mirror too, with the same table: a name
     *  removed cannot fold back in from a stale private
     *  file at the next load, and a grant later lost
     *  loses nothing. False when the live write fails —
     *  the caller says so rather than pretending. */
    private static synchronized boolean store(Context ctx,
            List<Topic> topics) {
        String text = serialize(topics);
        if (!writeTopics(liveTopicsFile(ctx), text)) {
            return false;
        }
        if (Shelf.shelfGranted()) {
            writeTopics(privateTopicsFile(ctx), text);
        }
        cache = null;
        cacheKey = null;
        return true;
    }

    /** Add one feed under a name (a new topic when the name is
     *  new). True when the live home took the write. */
    public static boolean addFeed(Context ctx, String name, String url) {
        List<Topic> topics = loadFresh(ctx);
        if (!addFeedTo(topics, name, url)) {
            return false;
        }
        return store(ctx, topics);
    }

    /** Add a topic by name alone (3.3): one bare line in
     *  topics.txt; at registration the catalogue stands in
     *  for its table, its name the filter (3.5).
     *  True when the live home took the write. The drawer's
     *  no-op law — a name that already exists adds nothing —
     *  is the drawer's to state; this seam is idempotent:
     *  a topic that already carries a bare line gains
     *  nothing twice. */
    public static boolean addNameOnly(Context ctx, String name) {
        List<Topic> topics = loadFresh(ctx);
        if (!addNameOnlyTo(topics, name)) {
            return false;
        }
        return store(ctx, topics);
    }

    /** Ben's ten topics, shipped as a default seed (5.0 —
     *  his correction, 2026-12-19: "Add my topics back —
     *  add custom, not hard coded"). Names only, in his
     *  order; they enter topics.txt through the name-only
     *  door and live there as ordinary custom topics. */
    public static final String[] DEFAULT_SEED = {
            "music", "sicamous", "technology", "conspiracy",
            "gaming", "movies", "artificial intelligence",
            "openai", "anthropic", "trump",
    };

    /**
     * Stand the default seed in a topics table (5.0): each
     * seeded name not already present — in any shape, bare
     * or carrying feeds of its own — is added by name
     * alone; a name already present is left exactly as it
     * stands. True when the table changed. The pure seam
     * behind seedDefaults; the bench drives it directly.
     */
    static boolean applySeed(List<Topic> topics) {
        boolean changed = false;
        for (String name : DEFAULT_SEED) {
            if (findIn(topics, name) == null
                    && addNameOnlyTo(topics, name)) {
                changed = true;
            }
        }
        return changed;
    }

    /**
     * Seed the default topics into the live home (5.0;
     * 6.4 — the home is whichever is in force): the
     * engine calls this once at start, before the first
     * registry sync reads the table. A seeded name
     * already standing — in either home's contribution
     * to the live table — is untouched: no duplicate,
     * no rewrite; the table is stored only when the
     * seed actually added a name. True when the seed
     * changed the table and the live home took the
     * write.
     */
    public static boolean seedDefaults(Context ctx) {
        List<Topic> topics = loadFresh(ctx);
        if (!applySeed(topics)) {
            return false;
        }
        return store(ctx, topics);
    }

    /** Remove a topic and all its feeds. True when the live
     *  home took the write. */
    public static boolean removeTopic(Context ctx, String name) {
        List<Topic> topics = loadFresh(ctx);
        if (removeFrom(topics, name) == null) {
            return false;
        }
        return store(ctx, topics);
    }

    /** A read that bypasses the cache: the table a write is
     *  about to mutate must be the files' current truth. */
    private static List<Topic> loadFresh(Context ctx) {
        cache = null;
        cacheKey = null;
        return load(ctx);
    }

    // ------------------------------------------------------------ pure seams

    /** Field hygiene, the register's rule: control characters
     *  never ride in a field. */
    static String cleanName(String s) {
        if (s == null) {
            return "";
        }
        return s.replace('\t', ' ').replace('\n', ' ').replace('\r', ' ')
                .replaceAll("\\s+", " ").trim();
    }

    /** A feed link the Scout can fetch: an http(s) URL with
     *  something after the scheme. Anything else is a
     *  malformed line and is ignored, at parse and at add. */
    static boolean isFeedUrl(String url) {
        if (url == null) {
            return false;
        }
        String u = url.trim();
        return (u.startsWith("http://") && u.length() > 10)
                || (u.startsWith("https://") && u.length() > 11);
    }

    /** A feed's source label — the per-source pile cap counts
     *  by it, as it counts a built-in feed by its publisher.
     *  For a listener's feed the label is the host, minus
     *  "www."; an unparseable URL labels itself. */
    static String sourceLabel(String url) {
        try {
            String host = new URI(url.trim()).getHost();
            if (host != null && host.length() > 0) {
                return host.startsWith("www.") ? host.substring(4) : host;
            }
        } catch (Exception ignored) {}
        return url == null ? "" : url.trim();
    }

    /**
     * A name is refused when it would impersonate a built-in:
     * equal (case aside) to a strand key, a topic stop label,
     * or SYNC. The drawer says why; a hand-edited file line
     * carrying such a name is ignored at parse, like any
     * malformed line.
     */
    static boolean nameClashes(String name) {
        String n = cleanName(name);
        if (n.isEmpty()) {
            return true;
        }
        for (String s : Scout.STRANDS) {
            if (s.equalsIgnoreCase(n)) {
                return true;
            }
        }
        for (String s : StationState.TOPIC_STOPS) {
            if (s.equalsIgnoreCase(n)) {
                return true;
            }
        }
        // SYNC itself (3.7): it has no stop anymore — it
        // is the radio — but the name is still the
        // station's own and still refused. Through 3.6
        // this refusal rode on the dial stops' fourth
        // entry; when the stops shrank to topics only,
        // the refusal had to be said outright, or a
        // topic could be named SYNC (caught by
        // CustomTopicsBench on the 3.7 bench run).
        if ("SYNC".equalsIgnoreCase(n)) {
            return true;
        }
        return false;
    }

    /**
     * Parse topics.txt. Two kinds of line: name TAB url —
     * an explicit feed, as 3.2 built it — and, since 3.3, a
     * bare line holding just a name: a name-only topic,
     * which registers the catalogue at sync time (3.5).
     * Blank lines
     * are ignored; an explicit-feed line carrying an empty
     * or clashing name or no fetchable URL is ignored; a
     * bare line carrying an empty or clashing name is
     * ignored. The same name (exact, after cleaning) on
     * several lines is one topic, in first-appearance
     * order; a repeated identical feed line is kept once,
     * and a repeated bare line is kept once.
     */
    static List<Topic> parse(String text) {
        List<Topic> out = new ArrayList<Topic>();
        if (text == null) {
            return out;
        }
        for (String raw : text.split("\n")) {
            String line = raw.replace("\r", "");
            int tab = line.indexOf('\t');
            if (tab < 0) {
                // a bare line: just a name (3.3)
                String name = cleanName(line);
                if (name.isEmpty() || nameClashes(name)) {
                    continue;
                }
                Topic t = findIn(out, name);
                if (t == null) {
                    t = new Topic(name);
                    out.add(t);
                }
                t.nameOnly = true;
                continue;
            }
            String name = cleanName(line.substring(0, tab));
            String url = line.substring(tab + 1).trim();
            if (name.isEmpty() || nameClashes(name) || !isFeedUrl(url)) {
                continue;
            }
            Topic t = findIn(out, name);
            if (t == null) {
                t = new Topic(name);
                out.add(t);
            }
            boolean dup = false;
            for (String[] f : t.feeds) {
                if (f[1].equals(url)) {
                    dup = true;
                    break;
                }
            }
            if (!dup) {
                t.feeds.add(new String[]{sourceLabel(url), url});
            }
        }
        return out;
    }

    /** The file's text for a table: for each topic, its
     *  bare line first when it is name-only, then one line
     *  per explicit feed. */
    static String serialize(List<Topic> topics) {
        StringBuilder sb = new StringBuilder();
        for (Topic t : topics) {
            if (t.nameOnly) {
                sb.append(t.name).append('\n');
            }
            for (String[] f : t.feeds) {
                sb.append(t.name).append('\t').append(f[1]).append('\n');
            }
        }
        return sb.toString();
    }

    /** The topic carrying this exact name, or null. */
    static Topic findIn(List<Topic> topics, String name) {
        if (topics == null || name == null) {
            return null;
        }
        for (Topic t : topics) {
            if (t.name.equals(name)) {
                return t;
            }
        }
        return null;
    }

    /** Add a feed under a name in a table (new topic when the
     *  name is new). False when the name or URL is not one
     *  the file could carry. A feed the topic already has is
     *  a no-op success — it is already there. */
    static boolean addFeedTo(List<Topic> topics, String name, String url) {
        String n = cleanName(name);
        String u = url == null ? "" : url.trim();
        if (n.isEmpty() || nameClashes(n) || !isFeedUrl(u)) {
            return false;
        }
        Topic t = findIn(topics, n);
        if (t == null) {
            t = new Topic(n);
            topics.add(t);
        }
        for (String[] f : t.feeds) {
            if (f[1].equals(u)) {
                return true;
            }
        }
        t.feeds.add(new String[]{sourceLabel(u), u});
        return true;
    }

    /** Stand a bare line under a name in a table (3.3): a
     *  new topic when the name is new; an explicit topic
     *  carrying both kinds of line is a mixed topic (it
     *  registers its feeds — tableFor's word); a topic
     *  already carrying a bare line gains nothing twice.
     *  False when the name is not one the file could
     *  carry. */
    static boolean addNameOnlyTo(List<Topic> topics, String name) {
        String n = cleanName(name);
        if (n.isEmpty() || nameClashes(n)) {
            return false;
        }
        Topic t = findIn(topics, n);
        if (t == null) {
            t = new Topic(n);
            topics.add(t);
        }
        t.nameOnly = true;
        return true;
    }

    /** Remove a topic from a table; the removed topic, or
     *  null when it was not there. */
    static Topic removeFrom(List<Topic> topics, String name) {
        for (int i = 0; i < topics.size(); i++) {
            if (topics.get(i).name.equals(name)) {
                return topics.remove(i);
            }
        }
        return null;
    }
}
