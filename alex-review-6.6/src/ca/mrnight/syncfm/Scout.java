package ca.mrnight.syncfm;

import org.xmlpull.v1.XmlPullParser;
import org.xmlpull.v1.XmlPullParserFactory;

import java.io.FilterInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.Date;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Set;
import java.util.concurrent.atomic.AtomicLong;

/**
 * The Scout (framework only). Gathers the ranked diet from
 * SCOUT-SOURCES.md: every feed of a strand contributes, and the
 * pile is ordered freshest-first across all of them (2.1, thing
 * 4a). Items carry gist (the richest text field), never a script;
 * dates are checked at ingest.
 *
 * 2.2: the diet is widened from the audit's bench (Ben's call,
 * 2026-12-17: three sources per strand get exhausted; more
 * sources shrink the repetition problem) — five AI feeds, four
 * science, five space, all from the SCOUT-SOURCES.md audit. The
 * feeds of a strand are fetched in PARALLEL, and the pile's cap
 * of 12 carries a per-source limit of 4, so no one prolific
 * source can fill the head of the pile with a same-theme
 * cluster.
 *
 * 2.3 (Item C — Ben's stall budget, the Scout's half): the
 * gather is bounded by the same silence rule as the lanes.
 * Every byte a feed delivers and every feed's completion
 * stamps a shared progress clock; the pile closes when every
 * feed has arrived or failed, or when fetching has made no
 * progress for GATHER_SILENCE_MS. A feed actively downloading
 * is work happening and is not cut — the per-feed 15 s / 20 s
 * timeouts stand as its backstop. A straggler past the
 * deadline contributes nothing to this gather; its thread
 * writes into a pile list nobody reads any more and dies by
 * its own timeouts.
 *
 * 3.5 (the Topic Identity Plan,
 * SYNC-FM-TOPIC-IDENTITY-PLAN-2026-12-18 — Ben's law:
 * "Every new topic needs to be treated exactly the same"
 * as the existing three): the strand tables are a REGISTRY.
 * A strand is a name, a feed table, an optional filter
 * word, and the label it signs in under. The three built-ins
 * register at startup with their curated diets and no
 * filter — their curation is the diet itself. A listener's
 * topic registers the same way (Topics owns the shelf file
 * and the registration): the whole verified catalogue
 * (CATALOGUE, the ranked feeds of SCOUT-SOURCES.md §§1–4,
 * carried as data from the set-aside 3.4 tree and verified
 * against the survey) as its table, its own name as its
 * filter — or, when the listener's file gives it feeds of
 * its own, those feeds and no filter. There is one gather,
 * gather(String), over the registry; the filter is a step
 * inside it, and a strand with no filter walks the path
 * exactly as 3.3's built-ins did.
 *
 * 3.6 (the Combined Plan,
 * SYNC-FM-COMBINED-PLAN-2026-12-18 — Ben's ruling:
 * "We need a bigger search pool"): the catalogue grows by
 * the survey's 2026-12-18 extension — music, entertainment
 * and film, sports, Canadian and local news, business and
 * history (SCOUT-SOURCES.md §§5–10: 49 feeds, each fetched
 * and measured in the survey's own way before it entered;
 * 82 feeds in all), held against the survey URL for URL
 * by the same bench. A name-only topic's sweep is wider
 * by exactly those benches — the registry, the gather and
 * the filter do not change.
 *
 * 4.0 (SYNC-FM-4.0-TOLD-CHECK-SCOPE-2026-12-18): the told
 * check moves BEFORE the pile cap. The 3.9 Cycle Trace
 * convicted the old order on Ben's phone (pre-cap 23, pile
 * 11, allowed 0): the cap took the freshest twelve first
 * and the book was consulted only inside that window, so a
 * strand whose freshest twelve were all told validated zero
 * forever, with untold stories sitting below the window
 * unseen. The gather now drops the told from the merged,
 * sorted pile — through the Producer's read-only lookup,
 * which mints nothing, adopts nothing, writes nothing —
 * and the cap (12, at most 4 per source; the numbers stand)
 * shapes the untold survivors. A gather with no book in
 * hand runs register-less, exactly as before.
 *
 * 5.0 (SYNC-FM-5.0-BUFFER-FIRST-SCOPE-2026-12-19): the
 * hard-coded topics are removed. The registry seed keeps
 * ONE built-in strand — GENERAL NEWS: the catalogue's
 * general/world section (the nine §4 rows of
 * SCOUT-SOURCES.md) as its feed table, no name filter;
 * togglable and steerable like any topic, not removable
 * (it never stands in topics.txt, and Topics refuses its
 * name to a listener's topic). The built-in ai / science
 * / space strands and their diets are deleted; every
 * other topic reaches the registry through Topics, as a
 * custom topic — including Ben's ten, which ship as a
 * default topics seed through the custom-topic path
 * (Topics.DEFAULT_SEED; Ben's correction, 2026-12-19:
 * "Add my topics back — add custom, not hard coded").
 * The catalogue stands untouched as the sweep table,
 * and general's table is its §4 section, held against
 * the survey by the same bench as the catalogue itself.
 */
public class Scout {

    public static class Story {
        public String title;
        public String source;
        public String date;
        public String gist;
        public String link;
        public String strand;
        /** The story's number, assigned by the Producer; -1 until ruled new. */
        public int id = -1;
    }

    /** The one built-in strand's name (5.0). */
    public static final String GENERAL = "general";

    /** General news' feed table (5.0): the catalogue's
     *  general/world section — the nine §4 rows of
     *  SCOUT-SOURCES.md, the same rows the CATALOGUE
     *  carries as its §4 block. No name filter: the
     *  section is the curation, as the built-in diets
     *  were before it. */
    private static final String[][] GENERAL_FEEDS = {
            {"The Guardian World", "https://www.theguardian.com/world/rss"},
            {"CBC World", "https://www.cbc.ca/webfeed/rss/rss-world"},
            {"DW English", "https://rss.dw.com/rdf/rss-en-all"},
            {"NPR News", "https://feeds.npr.org/1001/rss.xml"},
            {"BBC Top Stories", "http://feeds.bbci.co.uk/news/rss.xml"},
            {"BBC World", "http://feeds.bbci.co.uk/news/world/rss.xml"},
            {"Al Jazeera", "https://www.aljazeera.com/xml/rss/all.xml"},
            {"CBC Top Stories", "https://www.cbc.ca/webfeed/rss/rss-topstories"},
            {"CBC Technology & Science", "https://www.cbc.ca/webfeed/rss/rss-technology"},
    };

    /** Pile shape (2.2): at most this many stories, and at most
     *  this many of them from any one source. */
    private static final int PILE_MAX = 12;
    private static final int PILE_PER_SOURCE = 4;

    /** The built-in strands, by name — since 5.0, the one
     *  strand: general. Every other name on the registry
     *  arrived through Topics, as a listener's topic. */
    public static final String[] STRANDS = {"general"};
    private static final long MAX_AGE_MS = 48L * 3600L * 1000L;

    /**
     * The verified catalogue (the §§1–4 rows carried as DATA
     * from the set-aside 3.4 tree; the §§5–10 rows from the
     * survey's 2026-12-18 extension, each fetched and
     * measured before it entered; verified URL for URL
     * against SCOUT-SOURCES.md §§1–10, the ranked lists —
     * 82 feeds). A listener's name-only topic registers
     * this whole table as its feed table, with its own
     * name as the filter: the catalogue is its diet, the
     * way each built-in's curated list is its diet.
     */
    public static final String[][] CATALOGUE = {
            // §1 · AI news
            {"MIT Technology Review", "https://www.technologyreview.com/topic/artificial-intelligence/feed/"},
            {"MarkTechPost", "https://www.marktechpost.com/feed/"},
            {"Ars Technica", "https://feeds.arstechnica.com/arstechnica/index"},
            {"The Verge", "https://www.theverge.com/rss/index.xml"},
            {"ScienceDaily AI", "https://www.sciencedaily.com/rss/computers_math/artificial_intelligence.xml"},
            {"Google AI Blog", "https://blog.google/technology/ai/rss/"},
            {"OpenAI Blog", "https://openai.com/blog/rss.xml"},
            {"TechCrunch AI", "https://techcrunch.com/category/artificial-intelligence/feed/"},
            {"Hacker News", "https://news.ycombinator.com/rss"},
            {"Ars Technica Technology Lab", "https://feeds.arstechnica.com/arstechnica/technology-lab"},
            // §2 · Science
            {"Live Science", "https://www.livescience.com/feeds/all"},
            {"ScienceDaily", "https://www.sciencedaily.com/rss/top/science.xml"},
            {"The Guardian", "https://www.theguardian.com/science/rss"},
            {"Quanta Magazine", "https://www.quantamagazine.org/feed/"},
            {"New Scientist", "https://www.newscientist.com/feed/home/"},
            {"Nature", "http://feeds.nature.com/nature/rss/current"},
            {"ScienceDaily All", "https://www.sciencedaily.com/rss/all.xml"},
            // §3 · Space
            {"Space.com", "https://www.space.com/feeds/all"},
            {"NASA", "https://www.nasa.gov/news-release/feed/"},
            {"Spaceflight Now", "https://spaceflightnow.com/feed/"},
            {"Universe Today", "https://www.universetoday.com/feed/"},
            {"SpaceNews", "https://spacenews.com/feed/"},
            {"ESA", "https://www.esa.int/rssfeed/TopNews"},
            {"NASA Breaking News", "https://www.nasa.gov/rss/dyn/breaking_news.rss"},
            // §4 · General / world
            {"The Guardian World", "https://www.theguardian.com/world/rss"},
            {"CBC World", "https://www.cbc.ca/webfeed/rss/rss-world"},
            {"DW English", "https://rss.dw.com/rdf/rss-en-all"},
            {"NPR News", "https://feeds.npr.org/1001/rss.xml"},
            {"BBC Top Stories", "http://feeds.bbci.co.uk/news/rss.xml"},
            {"BBC World", "http://feeds.bbci.co.uk/news/world/rss.xml"},
            {"Al Jazeera", "https://www.aljazeera.com/xml/rss/all.xml"},
            {"CBC Top Stories", "https://www.cbc.ca/webfeed/rss/rss-topstories"},
            {"CBC Technology & Science", "https://www.cbc.ca/webfeed/rss/rss-technology"},
            // §5 · Music (the 2026-12-18 extension)
            {"Billboard", "https://www.billboard.com/feed/"},
            {"NME", "https://www.nme.com/feed"},
            {"Spin", "https://www.spin.com/feed/"},
            {"MusicRadar", "https://www.musicradar.com/rss"},
            {"BrooklynVegan", "https://www.brooklynvegan.com/feed/"},
            {"The Guardian Music", "https://www.theguardian.com/music/rss"},
            {"The Quietus", "https://thequietus.com/feed"},
            {"Consequence", "https://consequence.net/feed/"},
            {"Pitchfork", "https://pitchfork.com/rss/news/"},
            {"Rolling Stone", "https://www.rollingstone.com/feed/"},
            // §6 · Entertainment & film (the 2026-12-18 extension)
            {"RogerEbert.com", "https://www.rogerebert.com/feed"},
            {"The Guardian Film", "https://www.theguardian.com/film/rss"},
            {"The Guardian Culture", "https://www.theguardian.com/culture/rss"},
            {"The Playlist", "https://theplaylist.net/feed/"},
            {"Deadline", "https://deadline.com/feed/"},
            {"Variety", "https://variety.com/feed/"},
            {"CBC Arts", "https://www.cbc.ca/webfeed/rss/rss-arts"},
            {"The Hollywood Reporter", "https://www.hollywoodreporter.com/feed/"},
            {"IndieWire", "https://www.indiewire.com/feed/"},
            {"SlashFilm", "https://www.slashfilm.com/feed/"},
            // §7 · Sports (the 2026-12-18 extension)
            {"Yahoo Sports", "https://sports.yahoo.com/rss/"},
            {"The Guardian Sport", "https://www.theguardian.com/sport/rss"},
            {"CBC Sports", "https://www.cbc.ca/webfeed/rss/rss-sports"},
            {"ESPN", "https://www.espn.com/espn/rss/news"},
            {"BBC Sport", "http://feeds.bbci.co.uk/sport/rss.xml"},
            {"CBS Sports", "https://www.cbssports.com/rss/headlines/"},
            {"Sky Sports", "https://www.skysports.com/rss/12040"},
            // §8 · Canadian & local (the 2026-12-18 extension)
            {"CityNews Vancouver", "https://vancouver.citynews.ca/feed/"},
            {"Castanet", "https://www.castanet.net/rss/topheadlines.xml"},
            {"CBC Canada", "https://www.cbc.ca/webfeed/rss/rss-canada"},
            {"Global News", "https://globalnews.ca/feed/"},
            {"Global News BC", "https://globalnews.ca/bc/feed/"},
            {"The Globe and Mail Canada", "https://www.theglobeandmail.com/arc/outboundfeeds/rss/category/canada/?outputType=xml"},
            {"National Post", "https://nationalpost.com/feed"},
            // §9 · Business (the 2026-12-18 extension)
            {"Bloomberg Markets", "https://feeds.bloomberg.com/markets/news.rss"},
            {"CBC Business", "https://www.cbc.ca/webfeed/rss/rss-business"},
            {"TechCrunch", "https://techcrunch.com/feed/"},
            {"The Globe and Mail Business", "https://www.theglobeandmail.com/arc/outboundfeeds/rss/category/business/?outputType=xml"},
            {"CNBC", "https://www.cnbc.com/id/100003114/device/rss/rss.html"},
            {"Financial Post", "https://financialpost.com/feed"},
            {"Financial Times", "https://www.ft.com/rss/home"},
            {"MarketWatch", "https://feeds.content.dowjones.io/public/rss/mw_topstories"},
            // §10 · History (the 2026-12-18 extension)
            {"JSTOR Daily", "https://daily.jstor.org/feed/"},
            {"Open Culture", "https://www.openculture.com/feed"},
            {"Atlas Obscura", "https://www.atlasobscura.com/feeds/latest"},
            {"HistoryExtra", "https://www.historyextra.com/feed/"},
            {"Smithsonian Magazine", "https://www.smithsonianmag.com/rss/latest_articles/"},
            {"Smithsonian History", "https://www.smithsonianmag.com/rss/history/"},
            {"Aeon", "https://aeon.co/feed.rss"},
    };

    // ------------------------------------------------------------ the registry

    /**
     * One registered strand (3.5): a name, its feed table
     * ({source, url} rows, the diet shape the Scout has
     * always carried), its filter word (null — no filter:
     * every story its feeds carry is its own, the built-in
     * condition), and the label a turn into it signs in
     * under (a built-in's standing label; a listener's
     * topic signs in under its own name).
     */
    public static class Strand {
        public final String name;
        public final String[][] feeds;
        public final String filter;
        public final String label;

        Strand(String name, String[][] feeds, String filter, String label) {
            this.name = name;
            this.feeds = feeds;
            this.filter = filter;
            this.label = label;
        }
    }

    /** The registry, in registration order: the built-ins
     *  stand first, as they always have; a listener's
     *  topics register after them in shelf-file order. */
    private static final List<Strand> REGISTRY = new ArrayList<Strand>();

    static {
        // the seed (5.0): the ONE built-in — general news,
        // the catalogue's general/world section as its
        // table, no filter, its standing spoken label.
        // The hard-coded ai / science / space strands are
        // gone; topics reach the registry through Topics.
        REGISTRY.add(new Strand(GENERAL, GENERAL_FEEDS, null,
                "general news"));
    }

    /**
     * Register a strand, or re-register the strand of the
     * same name in its place (its order stands). The
     * listener-facing registration: a topic's label is its
     * own name. A blank name registers nothing.
     */
    public static synchronized void register(String name,
            String[][] feedTable, String filterWord) {
        if (name == null || name.trim().isEmpty()
                || feedTable == null) {
            return;
        }
        Strand s = new Strand(name, feedTable, filterWord, name);
        for (int i = 0; i < REGISTRY.size(); i++) {
            if (REGISTRY.get(i).name.equals(name)) {
                REGISTRY.set(i, s);
                return;
            }
        }
        REGISTRY.add(s);
    }

    /** Take a strand off the registry; the strand, or null
     *  when it was not there. Removing the built-ins is the
     *  same act as removing a listener's topic — the
     *  Identity Plan's end-state (the stock three go by
     *  this door when Ben calls for it). */
    public static synchronized Strand unregister(String name) {
        if (name == null) {
            return null;
        }
        for (int i = 0; i < REGISTRY.size(); i++) {
            if (REGISTRY.get(i).name.equals(name)) {
                return REGISTRY.remove(i);
            }
        }
        return null;
    }

    /** The strand registered under this name, or null. */
    public static synchronized Strand strand(String name) {
        if (name == null) {
            return null;
        }
        for (Strand s : REGISTRY) {
            if (s.name.equals(name)) {
                return s;
            }
        }
        return null;
    }

    /** A snapshot of the registry, in registration order. */
    public static synchronized List<Strand> strands() {
        return new ArrayList<Strand>(REGISTRY);
    }

    /** The registered names, in registration order. */
    public static synchronized List<String> strandNames() {
        List<String> out = new ArrayList<String>();
        for (Strand s : REGISTRY) {
            out.add(s.name);
        }
        return out;
    }

    /**
     * The home braid's turn order, as strand names: the
     * registry in its order, minus the strands switched
     * off (a name in off is off — the same rule for a
     * built-in and a listener's topic alike). The service
     * walks this list round-robin; the 3.2–3.4 seam that
     * mixed two species into one list from the Topics
     * side is gone — the order is the registry's own.
     */
    public static List<String> braidKeys(Set<String> off) {
        List<String> out = new ArrayList<String>();
        for (String n : strandNames()) {
            if (off != null && off.contains(n)) {
                continue;
            }
            out.add(n);
        }
        return out;
    }

    /**
     * THE one gather (3.5), with the book in hand (4.0):
     * the strand registered under this name — a built-in
     * or a listener's topic, the same door for both —
     * gathers over its feed table, its stories carrying
     * its name as their strand, and the merged pile is
     * asked against the register before the cap — the
     * told drop out, the cap shapes what is left. A null
     * book is the register-less gather: the pile capped
     * unchecked, exactly as the station has always run
     * when no Producer could come up. (5.1 — the power
     * audit §7 item 7: the two no-book doors that used
     * to stand in front of this one — gather(int) and
     * gather(String) — are removed; they had no caller
     * left in the station, and a null book through this
     * door is the same gather they ever made.) The pile
     * is drawn from ALL of the strand's sources and
     * ordered freshest-first across them (2.1); the
     * feeds are fetched in parallel (2.2), and the merged
     * pile is capped by capPile: 12 stories, at most 4
     * from any one source.
     */
    public static List<Story> gather(String strandName, Producer book) {
        Strand s = strand(strandName);
        if (s == null) {
            return new ArrayList<Story>();
        }
        return gatherFeeds(s.name, s.feeds, s.filter, book);
    }

    /** The one gather, over a strand's feed table, with the
     *  strand's filter applied inside it (3.5): the merged
     *  pile is filtered before it is ordered and capped, so
     *  the standing pile rules shape the topic's own pool —
     *  a null filter keeps everything, and the built-ins'
     *  path is the path 3.3 shipped, unchanged. 4.0: with a
     *  book in hand, the told are dropped after the sort and
     *  before the cap, so the cap counts untold stories
     *  only. */
    static List<Story> gatherFeeds(final String strandName,
                                   final String[][] feeds,
                                   final String filterWord,
                                   final Producer book) {
        final List<List<Story>> piles = new ArrayList<List<Story>>();
        for (int i = 0; i < feeds.length; i++) {
            piles.add(null);
        }
        final AtomicLong progress = new AtomicLong(System.currentTimeMillis());
        Thread[] threads = new Thread[feeds.length];
        for (int i = 0; i < feeds.length; i++) {
            final int idx = i;
            threads[i] = new Thread(new Runnable() {
                @Override
                public void run() {
                    try {
                        piles.set(idx, fetch(feeds[idx][0], feeds[idx][1],
                                strandName, progress));
                    } catch (Exception ignored) {
                    } finally {
                        // a feed landing OR failing is progress:
                        // the gather's silence clock restarts
                        progress.set(System.currentTimeMillis());
                    }
                }
            }, "syncfm-scout-" + strandName + "-" + idx);
            threads[i].start();
        }
        joinWithSilenceBudget(threads, progress, GATHER_SILENCE_MS);
        List<Story> all = applyFilter(filterWord, mergePiles(piles));
        sortFreshestFirst(all);
        all = dropTold(all, book);
        return capPile(all, PILE_MAX, PILE_PER_SOURCE);
    }

    /**
     * The told drop (4.0 — the scope's one reorder): the
     * stories the book has already told leave the pile
     * BEFORE the cap counts, so the cap's twelve are drawn
     * from untold stories however deep in the pile they
     * sit. The asking is the Producer's read-only lookup —
     * exact title, exact link, nothing else refuses — and
     * it changes nothing it touches: no story is adopted
     * by being dropped, and none by surviving. A null book
     * keeps the whole pile, the very list it was handed —
     * the register-less gather, untouched. Package-visible
     * so the bench drives the shipped step itself.
     */
    static List<Story> dropTold(List<Story> pile, Producer book) {
        if (book == null) {
            return pile;
        }
        List<Story> out = new ArrayList<Story>();
        for (Story s : pile) {
            if (!book.isTold(s)) {
                out.add(s);
            }
        }
        return out;
    }

    /**
     * The filter step (3.5 — the Topic Identity Plan §2;
     * Ben's sentence as a strand's definition: "If the
     * story is on topic, it's good"). A strand with no
     * filter keeps its whole pile, the very list it was
     * handed — the built-ins' condition, untouched. A
     * strand with a filter keeps the stories the filter
     * word shows up in. Package-visible so the bench
     * drives the shipped step itself.
     */
    static List<Story> applyFilter(String filterWord, List<Story> pile) {
        if (filterWord == null || filterWord.trim().isEmpty()) {
            return pile;
        }
        List<Story> out = new ArrayList<Story>();
        for (Story s : pile) {
            if (matchesFilter(filterWord, s)) {
                out.add(s);
            }
        }
        return out;
    }

    /**
     * The match itself: the filter word, case aside, in
     * the story's title or its gist. Nothing more is read
     * into it than Ben's sentence. Package-visible so the
     * bench drives the shipped match itself.
     */
    static boolean matchesFilter(String filterWord, Story s) {
        if (filterWord == null || s == null) {
            return false;
        }
        String n = filterWord.trim().toLowerCase(Locale.US);
        if (n.isEmpty()) {
            return false;
        }
        String title = s.title == null ? "" : s.title.toLowerCase(Locale.US);
        String gist = s.gist == null ? "" : s.gist.toLowerCase(Locale.US);
        return title.contains(n) || gist.contains(n);
    }

    /** Ben's stall budget for the gather: ten seconds without
     *  progress — no bytes, no feed landing — closes the pile. */
    static final long GATHER_SILENCE_MS = 10000L;

    /**
     * Wait for the feed threads, bounded by silence rather than
     * by the clock: returns when every thread has finished, or
     * when the progress stamp has not moved for silenceMs. A
     * feed still downloading keeps the stamp moving and is
     * never cut. An interrupt keeps whatever has landed, as the
     * standing join did.
     */
    static void joinWithSilenceBudget(Thread[] threads, AtomicLong progress,
                                      long silenceMs) {
        while (true) {
            boolean anyAlive = false;
            for (Thread t : threads) {
                if (t.isAlive()) {
                    anyAlive = true;
                    break;
                }
            }
            if (!anyAlive) {
                return;
            }
            if (System.currentTimeMillis() - progress.get() > silenceMs) {
                return;
            }
            try {
                Thread.sleep(200);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                return;
            }
        }
    }

    /** A feed's bytes, stamping the gather's progress clock as
     *  they pass: downloading is work happening. */
    private static class ProgressInputStream extends FilterInputStream {
        private final AtomicLong progress;

        ProgressInputStream(InputStream in, AtomicLong progress) {
            super(in);
            this.progress = progress;
        }

        @Override
        public int read() throws IOException {
            int b = super.read();
            if (b >= 0) {
                progress.set(System.currentTimeMillis());
            }
            return b;
        }

        @Override
        public int read(byte[] buf, int off, int len) throws IOException {
            int n = super.read(buf, off, len);
            if (n > 0) {
                progress.set(System.currentTimeMillis());
            }
            return n;
        }
    }

    /**
     * Cap a freshest-first pile (2.2): at most maxTotal stories,
     * at most maxPerSource of them from any one source. The walk
     * keeps the freshest items; a source that has spent its
     * allowance is skipped, never allowed to fill the head.
     */
    static List<Story> capPile(List<Story> sorted, int maxTotal, int maxPerSource) {
        List<Story> out = new ArrayList<Story>();
        java.util.Map<String, Integer> counts =
                new java.util.HashMap<String, Integer>();
        for (Story s : sorted) {
            if (out.size() >= maxTotal) {
                break;
            }
            Integer c = counts.get(s.source);
            int n = c == null ? 0 : c.intValue();
            if (n >= maxPerSource) {
                continue;
            }
            counts.put(s.source, Integer.valueOf(n + 1));
            out.add(s);
        }
        return out;
    }

    /** Combine per-feed piles into one, dropping repeat links. */
    static List<Story> mergePiles(List<List<Story>> piles) {
        List<Story> out = new ArrayList<Story>();
        Set<String> seen = new HashSet<String>();
        for (List<Story> pile : piles) {
            if (pile == null) {
                continue;
            }
            for (Story s : pile) {
                if (s != null && s.link != null && seen.add(s.link)) {
                    out.add(s);
                }
            }
        }
        return out;
    }

    /**
     * Freshest-first, in place. The sort is stable, so items of
     * equal standing keep their gathered order; an item whose
     * date cannot be parsed — or sits implausibly far in the
     * future — cannot be trusted and sorts last.
     */
    static void sortFreshestFirst(List<Story> pile) {
        final long now = System.currentTimeMillis();
        Collections.sort(pile, new Comparator<Story>() {
            @Override
            public int compare(Story a, Story b) {
                long ka = dateSortKey(a.date, now);
                long kb = dateSortKey(b.date, now);
                if (ka == kb) {
                    return 0;
                }
                return ka > kb ? -1 : 1;
            }
        });
    }

    private static long dateSortKey(String dateStr, long now) {
        Long t = parseDateMs(dateStr);
        if (t == null || t.longValue() > now + 3600L * 1000L) {
            return Long.MIN_VALUE;
        }
        return t.longValue();
    }

    /** Parse a feed date with the ingest patterns; null when unparseable. */
    static Long parseDateMs(String dateStr) {
        if (dateStr == null || dateStr.length() < 8) {
            return null;
        }
        String[] patterns = {
                "EEE, dd MMM yyyy HH:mm:ss Z",
                "EEE, dd MMM yyyy HH:mm:ss z",
                "dd MMM yyyy HH:mm:ss Z",
                "yyyy-MM-dd'T'HH:mm:ssZ",
                "yyyy-MM-dd'T'HH:mm:ss",
        };
        for (String pat : patterns) {
            try {
                SimpleDateFormat sdf = new SimpleDateFormat(pat, Locale.US);
                Date d = sdf.parse(dateStr.trim());
                if (d != null) {
                    return Long.valueOf(d.getTime());
                }
            } catch (Exception ignored) {}
        }
        return null;
    }

    private static List<Story> fetch(String source, String urlStr, String strand,
                                     AtomicLong progress) throws Exception {
        HttpURLConnection c = (HttpURLConnection) new URL(urlStr).openConnection();
        c.setRequestProperty("User-Agent", "Mozilla/5.0 (Android) NightService/1.0");
        c.setConnectTimeout(15000);
        c.setReadTimeout(20000);
        c.setInstanceFollowRedirects(true);
        InputStream in = c.getInputStream();
        try {
            return parse(new ProgressInputStream(in, progress), source, strand);
        } finally {
            try { in.close(); } catch (Exception ignored) {}
        }
    }

    private static List<Story> parse(InputStream in, String source, String strand) throws Exception {
        XmlPullParserFactory f = XmlPullParserFactory.newInstance();
        f.setNamespaceAware(false);
        XmlPullParser p = f.newPullParser();
        p.setInput(in, null);
        List<Story> out = new ArrayList<Story>();
        Set<String> seen = new HashSet<String>();
        Story cur = null;
        String tag = null;
        int ev = p.getEventType();
        while (ev != XmlPullParser.END_DOCUMENT) {
            if (ev == XmlPullParser.START_TAG) {
                tag = p.getName();
                if ("item".equals(tag)) {
                    cur = new Story();
                    cur.source = source;
                    cur.strand = strand;
                    cur.title = "";
                    cur.link = "";
                    cur.date = "";
                    cur.gist = "";
                }
            } else if (ev == XmlPullParser.TEXT && cur != null && tag != null) {
                String text = p.getText();
                if (text != null) {
                    if ("title".equals(tag)) {
                        cur.title += text;
                    } else if ("link".equals(tag)) {
                        cur.link += text;
                    } else if ("pubDate".equals(tag) || "dc:date".equals(tag)) {
                        cur.date += text;
                    } else if ("description".equals(tag)) {
                        if (text.length() > cur.gist.length()) {
                            cur.gist = text;
                        }
                    } else if ("content:encoded".equals(tag)) {
                        if (text.length() > cur.gist.length()) {
                            cur.gist = text;
                        }
                    }
                }
            } else if (ev == XmlPullParser.END_TAG) {
                if ("item".equals(p.getName()) && cur != null) {
                    cur.title = cleanText(cur.title);
                    cur.link = cur.link.trim();
                    cur.date = cur.date.trim();
                    cur.gist = cap(cleanText(cur.gist), 900);
                    if (cur.title.length() >= 12 && cur.link.length() > 8
                            && !seen.contains(cur.link) && freshEnough(cur.date)) {
                        seen.add(cur.link);
                        out.add(cur);
                        if (out.size() >= 12) {
                            return out;
                        }
                    }
                    cur = null;
                }
                tag = null;
            }
            ev = p.next();
        }
        return out;
    }

    private static boolean freshEnough(String dateStr) {
        Long t = parseDateMs(dateStr);
        if (t == null) {
            return true; // unparseable dates pass; the gate catches the dated lies
        }
        return System.currentTimeMillis() - t.longValue() <= MAX_AGE_MS;
    }

    static String cleanText(String s) {
        if (s == null) {
            return "";
        }
        s = s.replaceAll("<[^>]+>", " ");
        s = s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
                .replace("&quot;", "\"").replace("&#39;", "'").replace("&apos;", "'")
                .replace("&nbsp;", " ");
        s = s.replaceAll("&#\\d+;", " ");
        return s.replaceAll("\\s+", " ").trim();
    }

    private static String cap(String s, int n) {
        return s.length() <= n ? s : s.substring(0, n);
    }
}
