package ca.mrnight.syncfm;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.BufferedReader;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.Callable;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.ThreadFactory;
import java.util.concurrent.atomic.AtomicLong;

/**
 * The Writer (framework only). Pooled lanes, all OpenAI-shaped
 * chat calls with the proven models, tried in the order Ben
 * ruled on 2026-12-19 (5.1, item 10: "Nvidia, then groq"):
 * NVIDIA -> Groq -> OpenRouter. Through 5.0 the cascade
 * initiated on Groq — the lane with the 100-requests-a-day cap
 * and, until this build, no reasoning leash — while NVIDIA, the
 * lane with the best allowance and its reasoning off since 2.7,
 * waited last. Every cycle now initiates on NVIDIA; Groq is the
 * fallback (leashed, below), and OpenRouter keeps the last
 * place it has always had — keyless on Ben's phone, it is
 * skipped there as it always was. Keys come from the app's own
 * setup, stored only on this phone.
 *
 * 2.3 (Item C — Ben's stall budget, 2026-12-17 13:20, corrected
 * 13:24): "it should be 10 seconds unless work is happening."
 * The budget measures SILENCE, not duration. Every lane call is
 * streamed, so work is observable chunk by chunk, and runs on a
 * worker thread under a supervisor: if no output has arrived
 * within SILENCE_BUDGET_MS of the call starting — or a gap of
 * that length opens mid-stream — the call is abandoned, the
 * connection is cut, and the pool fails over to the next lane.
 * While output is flowing the call is never cut for time: a
 * Writer mid-generation runs to completion. The standing 90 s
 * socket read timeout remains inside the exchange as an outer
 * backstop only. A late return from an abandoned call can never
 * surface: the supervisor has already returned null to the
 * caller, the connection is disconnected, and the worker's
 * eventual result is read by no one.
 *
 * 2.3 (Item E — transitions, Ben 2026-12-17 13:40): a segment
 * used to end by announcing the next one ("and now we're going
 * to go talk about this") — a guess, since the writer of
 * segment N cannot know what N+1 will be, and reality kept
 * contradicting it. The law now: a segment ENDS CLEAN, with no
 * forward references ever; and when a segment's strand differs
 * from the previous segment's, the segment OPENS with a
 * sign-in naming the turn, written by its own writer, who
 * knows exactly what the story is. The write path passes both
 * strands into the prompt assembly (buildUserPrompt); bulletin
 * segments keep their form but end clean like everything else.
 */
public class Writer {

    static final String SYSTEM =
            "You are the presenter-writer of sync fm, a calm around-the-clock radio programme "
            + "in the BBC tradition. Write ONLY the words the presenter speaks, as plain prose: no "
            + "markdown, no headings, no stage directions, no bullet points, no web addresses. Write "
            + "for the ear: measured pace, clear sentences. Use ONLY the facts in the source items "
            + "you are given; invent nothing, add no facts of your own. Where natural, name the "
            + "source in words, for example 'according to ScienceDaily'. "
            + "Length: between 150 and 190 words. "
            + "ONE BROADCAST: sync fm is a single continuous programme that never "
            + "ends and never closes. Every segment is one movement inside it, not a programme "
            + "of its own. Unless the task says this is the opening segment, the broadcast is "
            + "already under way when you begin and continues after you: do not greet the "
            + "listener, do not welcome them, and never sign off or close — no good morning, "
            + "no good evening, no good night, no 'that's all for now', no 'until next time', "
            + "nothing that ends anything. Begin in the flow of the programme. "
            + "END CLEAN: every segment ends with its own story and nothing else. Never "
            + "announce, trail or promise what comes next — no 'coming up', no 'next we "
            + "turn to', no naming a topic you are not presenting. You cannot know what "
            + "follows your segment; a turn is signed in at the head of the segment that "
            + "makes it, never trailed at the tail of yours. A sign-off is a sign-off.";

    // package-visible (2.8) so LaneDiagnostic traces the real
    // table instead of a copy that could drift from it. The
    // order is the cascade's (5.1, item 10): NVIDIA first,
    // then Groq, then OpenRouter. The keys array below is
    // parallel to THIS table — the constructor maps each
    // named key onto its lane's row, whatever the order.
    static final String[][] LANES = {
            {"nvidia", "https://integrate.api.nvidia.com/v1/chat/completions", "nvidia/nemotron-3-ultra-550b-a55b"},
            {"groq", "https://api.groq.com/openai/v1/chat/completions", "openai/gpt-oss-120b"},
            {"openrouter", "https://openrouter.ai/api/v1/chat/completions", "nvidia/nemotron-3-ultra-550b-a55b:free"},
    };

    /** The cascade position of the lane of this name, or -1. */
    static int laneIndex(String name) {
        for (int i = 0; i < LANES.length; i++) {
            if (LANES[i][0].equals(name)) {
                return i;
            }
        }
        return -1;
    }

    /** Ben's stall budget: ten seconds of silence, never ten
     *  seconds of work. */
    static final long SILENCE_BUDGET_MS = 10000L;

    /** Lane exchanges run here, one worker per call, so the
     *  supervisor can walk away from a silent lane without
     *  waiting for its socket to die. Daemon threads: an
     *  abandoned worker never holds the station open. */
    private static final ExecutorService LANE_POOL =
            Executors.newCachedThreadPool(new ThreadFactory() {
                @Override
                public Thread newThread(Runnable r) {
                    Thread t = new Thread(r, "syncfm-lane");
                    t.setDaemon(true);
                    return t;
                }
            });

    private final String[] keys; // parallel to LANES
    public String lastLane = "";

    private volatile int bandMin = 150;
    private volatile int bandMax = 190;
    private volatile String preferences = null;

    /**
     * The programme's pace: the segment length band (list item 4).
     * The defaults are the station's proven 150–190; a programme
     * block replaces them while it runs. A non-positive band
     * restores the defaults.
     */
    public void setWordBand(int min, int max) {
        if (min <= 0 || max <= min) {
            bandMin = 150;
            bandMax = 190;
        } else {
            bandMin = min;
            bandMax = max;
        }
    }

    /**
     * The listener's own preferences passage, read from their
     * Userpreference.md (list item 8, first cut). It rides in the
     * system prompt as a clearly labelled passage; null clears it.
     * The file is read, not learned into.
     */
    public void setPreferences(String prefs) {
        preferences = prefs == null || prefs.trim().length() == 0
                ? null : prefs.trim();
    }

    /** The system prompt with the current band and listener file. */
    private String systemText() {
        String s = SYSTEM;
        if (bandMin != 150 || bandMax != 190) {
            s = s.replace("between 150 and 190 words",
                    "between " + bandMin + " and " + bandMax + " words");
        }
        if (preferences != null) {
            s = s + "\n\nListener preferences, from the listener's own file "
                    + "(let them shape emphasis and manner only; the facts "
                    + "still come only from the source items):\n" + preferences;
        }
        return s;
    }

    public Writer(String groqKey, String openrouterKey, String nvidiaKey) {
        // parallel to LANES, in the cascade's order (5.1):
        // each named key lands on its own lane's row
        keys = new String[LANES.length];
        keys[laneIndex("nvidia")] =
                nvidiaKey == null ? "" : nvidiaKey.trim();
        keys[laneIndex("groq")] =
                groqKey == null ? "" : groqKey.trim();
        keys[laneIndex("openrouter")] =
                openrouterKey == null ? "" : openrouterKey.trim();
    }

    public boolean hasAnyKey() {
        for (String k : keys) {
            if (k.length() > 8) {
                return true;
            }
        }
        return false;
    }

    /**
     * Assemble the user prompt for one segment (2.3, Item E:
     * factored out of writeSegment so the bench can read the
     * exact assembled text). prevLabel names the subject of the
     * previous segment and curLabel this segment's — the
     * station's own topic labels ("artificial intelligence",
     * "science", "space", "the full mix"); prevLabel is null
     * for the first segment of a broadcast and for a deck
     * slice, whose writer cannot know what will precede it.
     *
     * The transition law rides here: a story segment whose
     * subject differs from the previous segment's opens with a
     * sign-in naming the turn; every segment ends clean.
     */
    String buildUserPrompt(String kind, List<Scout.Story> items, boolean opening,
                           String prevLabel, String curLabel) {
        StringBuilder facts = new StringBuilder();
        for (Scout.Story it : items) {
            facts.append("- (").append(it.source).append(", ").append(it.date).append(") ")
                    .append(it.title).append(": ").append(it.gist).append("\n");
        }
        String task;
        if (opening) {
            task = "This is the opening segment, the moment the listener switches on. Begin "
                    + "with the words 'This is sync fm.' Then welcome the listener "
                    + "briefly, and present the following story. End clean, with the "
                    + "story itself: never announce what comes next, and never sign off.";
        } else if ("bulletin".equals(kind)) {
            task = "Write a short news bulletin segment presenting the following two items in "
                    + "sequence, with a brief spoken link between them. The broadcast is already "
                    + "under way: no greeting, no welcome, no sign-off. End clean, with "
                    + "the second item itself: never announce what comes next.";
        } else {
            task = "Write a story segment presenting the following item. The broadcast is "
                    + "already under way and continues after this story: no greeting, no "
                    + "welcome, no sign-off. ";
            if (prevLabel != null && curLabel != null
                    && !prevLabel.equals(curLabel)) {
                task += "This story turns the programme to a new subject: until now it "
                        + "has been " + prevLabel + "; this story is " + curLabel + ". "
                        + "Open with a brief sign-in in your own natural voice that "
                        + "names the turn — in the manner of 'alright, now we're going "
                        + "to switch lanes and talk about " + curLabel + "' — then go "
                        + "straight into the story, and do not look back at the "
                        + "previous subject beyond the sign-in itself. ";
            } else {
                task += "Open in the flow of the programme. ";
            }
            task += "End clean, with the story itself: never announce what comes next.";
        }
        return task + "\n\nSource items:\n" + facts;
    }

    /** Write one segment; null when every lane fails. */
    public String writeSegment(String kind, List<Scout.Story> items, boolean opening,
                               String prevLabel, String curLabel) {
        String user = buildUserPrompt(kind, items, opening, prevLabel, curLabel);
        String text = callLanes(user, null, null);
        if (text != null && wordCount(text) < bandMin - 40) {
            String retry = callLanes(user, text,
                    "That was too short. Rewrite it in full, between " + bandMin
                            + " and " + bandMax + " words, "
                            + "using the same source items.");
            if (retry != null) {
                text = retry;
            }
        }
        return text == null ? null : guardEdges(text, opening);
    }

    /**
     * Edge guard for the one-broadcast law (Amendments 01 + 02): a
     * greeting may appear only in the opening segment, and a sign-off
     * may appear nowhere. Strips a greeting first sentence (non-opening
     * segments) and a sign-off last sentence (every segment); the body
     * of a segment is never touched, and a segment is never emptied.
     */
    static String guardEdges(String text, boolean opening) {
        String[] sents = text.split("(?<=[.!?])\\s+");
        List<String> keep = new ArrayList<>();
        for (String s : sents) {
            if (!s.trim().isEmpty()) {
                keep.add(s.trim());
            }
        }
        if (!opening && keep.size() > 1 && isGreeting(keep.get(0))) {
            keep.remove(0);
        }
        if (keep.size() > 1 && isSignOff(keep.get(keep.size() - 1))) {
            keep.remove(keep.size() - 1);
        }
        return String.join(" ", keep);
    }

    private static boolean isGreeting(String sentence) {
        String s = sentence.toLowerCase();
        return s.contains("good morning") || s.contains("good afternoon")
                || s.contains("good evening") || s.contains("good night")
                || s.contains("welcome");
    }

    private static boolean isSignOff(String sentence) {
        String s = sentence.toLowerCase();
        String[] marks = {"good night", "goodnight", "that's all for now",
                "that is all for now", "that's all for tonight", "until next time",
                "until tomorrow", "thank you for listening", "thanks for listening",
                "thanks for joining", "thank you for joining", "sleep well",
                "rest well", "join us again", "we'll be back", "signing off"};
        for (String m : marks) {
            if (s.contains(m)) {
                return true;
            }
        }
        return false;
    }

    private String callLanes(String user, String priorAssistant, String followup) {
        return callLanes(user, priorAssistant, followup, 40);
    }

    private String callLanes(String user, String priorAssistant, String followup, int minWords) {
        for (int i = 0; i < LANES.length; i++) {
            if (keys[i].length() <= 8) {
                continue;
            }
            try {
                String out = callLane(LANES[i][1], LANES[i][2], keys[i], user,
                        priorAssistant, followup);
                if (out != null && wordCount(out) >= minWords) {
                    lastLane = LANES[i][0];
                    return clean(out);
                }
            } catch (Exception ignored) {}
        }
        return null;
    }

    /**
     * Ben's ruling, 2026-12-17: the Nemotron lanes run with
     * reasoning switched off — reasoning_budget 0 in the
     * request body. Nemotron's streamed reasoning phase is
     * the one the phone never survives (NVIDIA-LANE-CASE-
     * 2026-12-17: with reasoning off, first content lands at
     * 1.7 s instead of 12.2 s, in-band, clean stop). The
     * decision rides on the lane's model, here where the
     * bench can drive it.
     */
    static boolean reasoningOffFor(String model) {
        return model != null && model.contains("nemotron");
    }

    /**
     * The Groq lane's leash (5.1 — the power audit §7
     * item 4; Ben's ruling, 2026-12-19 14:21: "give him
     * his leash"). Through 5.0 the gpt-oss lane sent NO
     * reasoning control of any kind and ran at its default
     * reasoning effort inside the same 3,200-token budget
     * as the story — every reasoning byte streamed to the
     * phone, held the call (and the radio) open for its
     * whole duration, and was discarded by the parser
     * (the audit's §5, culprit 3).
     *
     * The field is Groq's own, verified against Groq's
     * API at this build (live probe through the Groq
     * connector, 2026-12-19): the request carries
     * reasoning_effort, whose lowest setting is "low" —
     * "none" is refused (HTTP 400: "`reasoning_effort`
     * must be one of `low`, `medium`, or `high`"), and
     * the Nemotron field does NOT carry over
     * (reasoning_budget in a Groq body is refused
     * outright: HTTP 400, "property 'reasoning_budget'
     * is unsupported"). On the probe prompt, "low" cut
     * the reasoning phase from 256 to 208 reasoning
     * tokens and the completion from 685 to 316 tokens
     * against the unleashed default. The leash constrains
     * the model's hidden reasoning only; it is not a cap
     * on production, per Ben's ruling. The decision rides
     * on the lane's model, beside reasoningOffFor, where
     * the bench can drive it.
     */
    static String reasoningEffortFor(String model) {
        return model != null && model.contains("gpt-oss") ? "low" : null;
    }

    /**
     * One lane, under the silence budget. The exchange itself —
     * connect, send, streamed read — runs on a lane worker; this
     * thread supervises it. The request asks for a stream so
     * output is observable as it arrives; a lane that answers in
     * one plain body despite that is read whole, the same
     * assembly either way.
     */
    private String callLane(String endpoint, String model, String key, String user,
                            String priorAssistant, String followup) throws Exception {
        JSONArray messages = new JSONArray();
        messages.put(new JSONObject().put("role", "system").put("content", systemText()));
        messages.put(new JSONObject().put("role", "user").put("content", user));
        if (priorAssistant != null && followup != null) {
            messages.put(new JSONObject().put("role", "assistant").put("content", priorAssistant));
            messages.put(new JSONObject().put("role", "user").put("content", followup));
        }
        JSONObject body = new JSONObject();
        body.put("model", model);
        body.put("messages", messages);
        body.put("max_tokens", 3200);
        body.put("temperature", 0.7);
        body.put("stream", true);
        if (reasoningOffFor(model)) {
            body.put("reasoning_budget", 0);
        }
        String effort = reasoningEffortFor(model);
        if (effort != null) {
            body.put("reasoning_effort", effort);
        }
        final byte[] payload = body.toString().getBytes(StandardCharsets.UTF_8);

        final HttpURLConnection c = (HttpURLConnection) new URL(endpoint).openConnection();
        c.setRequestMethod("POST");
        c.setRequestProperty("Authorization", "Bearer " + key);
        c.setRequestProperty("Content-Type", "application/json");
        // the connect has the same ten seconds of silence to beat;
        // the 90 s read timeout stays as the outer backstop inside
        // the exchange — the working budget is the supervisor's
        c.setConnectTimeout(10000);
        c.setReadTimeout(90000);
        c.setDoOutput(true);

        final AtomicLong progress = new AtomicLong(System.currentTimeMillis());
        Callable<String> exchange = new Callable<String>() {
            @Override
            public String call() {
                try {
                    OutputStream os = c.getOutputStream();
                    try {
                        os.write(payload);
                    } finally {
                        os.close();
                    }
                    int code = c.getResponseCode();
                    if (code < 200 || code >= 300) {
                        return null;
                    }
                    InputStream in = c.getInputStream();
                    try {
                        return assembleStream(in, progress);
                    } finally {
                        try { in.close(); } catch (Exception ignored) {}
                    }
                } catch (Exception e) {
                    return null;
                }
            }
        };
        return supervise(exchange, progress, SILENCE_BUDGET_MS, new Runnable() {
            @Override
            public void run() {
                try {
                    c.disconnect();
                } catch (Exception ignored) {}
            }
        });
    }

    /**
     * Run one lane exchange under the silence budget. Polls the
     * worker's progress stamp: output arriving resets the clock,
     * and only silence — from the call's start, or between
     * chunks — can abandon the call. On abandonment the abandon
     * hook runs (the connection is cut) and null returns at
     * once; whatever the worker produces afterwards is a late
     * return and is read by no one, so it can never reach the
     * buffer or the book.
     */
    static String supervise(Callable<String> work, AtomicLong progress,
                            long silenceMs, Runnable abandon) {
        Future<String> fut;
        try {
            fut = LANE_POOL.submit(work);
        } catch (Exception e) {
            return null;
        }
        while (!fut.isDone()) {
            if (System.currentTimeMillis() - progress.get() > silenceMs) {
                if (abandon != null) {
                    try { abandon.run(); } catch (Exception ignored) {}
                }
                fut.cancel(false);
                return null;
            }
            try {
                Thread.sleep(100);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                if (abandon != null) {
                    try { abandon.run(); } catch (Exception ignored) {}
                }
                fut.cancel(false);
                return null;
            }
        }
        try {
            return fut.get();
        } catch (Exception e) {
            return null;
        }
    }

    /**
     * Assemble a lane's answer from its response stream, stamping
     * progress at every line read — a data chunk, a heartbeat
     * comment, any bytes at all are work happening. Streamed
     * (SSE) answers are accumulated delta by delta; a plain
     * one-body answer is parsed whole at the end. Null when the
     * stream dies or carries no content.
     */
    static String assembleStream(InputStream in, AtomicLong progress) {
        StringBuilder content = new StringBuilder();
        StringBuilder plain = new StringBuilder();
        boolean sse = false;
        try {
            BufferedReader r = new BufferedReader(
                    new InputStreamReader(in, StandardCharsets.UTF_8));
            String line;
            while ((line = r.readLine()) != null) {
                if (progress != null) {
                    progress.set(System.currentTimeMillis());
                }
                if (line.startsWith("data:")) {
                    sse = true;
                    String payload = line.substring(5).trim();
                    if ("[DONE]".equals(payload)) {
                        break;
                    }
                    String frag = extractContent(payload);
                    if (frag != null) {
                        content.append(frag);
                    }
                } else if (line.startsWith(":")) {
                    // a stream heartbeat: work happening, nothing to add
                } else if (line.trim().length() > 0) {
                    plain.append(line).append('\n');
                }
            }
        } catch (Exception e) {
            return null;
        }
        if (sse) {
            return content.length() == 0 ? null : content.toString();
        }
        if (plain.length() > 0) {
            String frag = extractContent(plain.toString());
            return frag == null || frag.length() == 0 ? null : frag;
        }
        return null;
    }

    /**
     * The value of the first "content" string in a chunk of lane
     * JSON — a streamed delta's, or a whole body's message —
     * unescaped; null when the chunk carries none (a role-only
     * delta, a reasoning chunk, a null content). Hand-parsed so
     * the assembly has no JSON-library dependency: the chunk
     * shapes are the three lanes' own, and the bench drives
     * this exact code.
     */
    static String extractContent(String json) {
        int i = json.indexOf("\"content\"");
        if (i < 0) {
            return null;
        }
        int colon = json.indexOf(':', i + 9);
        if (colon < 0) {
            return null;
        }
        int p = colon + 1;
        while (p < json.length()
                && (json.charAt(p) == ' ' || json.charAt(p) == '\t')) {
            p++;
        }
        if (p >= json.length() || json.charAt(p) != '"') {
            return null; // null or non-string content carries no words
        }
        return parseJsonString(json, p);
    }

    /** A JSON string literal starting at its opening quote. */
    private static String parseJsonString(String json, int quoteAt) {
        StringBuilder sb = new StringBuilder();
        int p = quoteAt + 1;
        while (p < json.length()) {
            char ch = json.charAt(p);
            if (ch == '"') {
                return sb.toString();
            }
            if (ch == '\\' && p + 1 < json.length()) {
                char esc = json.charAt(p + 1);
                switch (esc) {
                    case 'n': sb.append('\n'); p += 2; break;
                    case 't': sb.append('\t'); p += 2; break;
                    case 'r': sb.append('\r'); p += 2; break;
                    case 'b': sb.append('\b'); p += 2; break;
                    case 'f': sb.append('\f'); p += 2; break;
                    case '/': sb.append('/'); p += 2; break;
                    case '\\': sb.append('\\'); p += 2; break;
                    case '"': sb.append('"'); p += 2; break;
                    case 'u':
                        if (p + 5 < json.length()) {
                            try {
                                sb.append((char) Integer.parseInt(
                                        json.substring(p + 2, p + 6), 16));
                            } catch (Exception ignored) {}
                            p += 6;
                        } else {
                            p = json.length();
                        }
                        break;
                    default: sb.append(esc); p += 2; break;
                }
            } else {
                sb.append(ch);
                p++;
            }
        }
        return sb.toString();
    }

    static String clean(String text) {
        text = text.replaceAll("[#*_`>]+", "");
        text = text.replaceAll("https?://\\S+", "");
        text = text.replaceAll("\\s+", " ");
        return text.trim();
    }

    static int wordCount(String text) {
        String t = text.trim();
        return t.length() == 0 ? 0 : t.split("\\s+").length;
    }
}
