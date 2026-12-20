package ca.mrnight.syncfm;

import android.content.Context;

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
import java.util.concurrent.atomic.AtomicLong;

/**
 * The NVIDIA lane diagnostic (2.8, Ben's tap 2026-12-17 17:30;
 * Alex's trace spec, NVIDIA-LANE-CASE-2026-12-17). One traced
 * call from SETUP, reporting only shape and numbers, built to
 * decide between the case's three standing candidates — a
 * subtly corrupt key, the raw connection, the call path —
 * which are invisible from anywhere but this phone.
 *
 * The readout never carries the key itself, any other
 * substring of it, prompt text, response text or reasoning
 * text: key shape (present / length / the nvapi- prefix every
 * healthy NVIDIA key carries), HTTP status, timings, delta
 * counts, and how the call ended. That is all.
 *
 * The traced call mirrors Writer.callLane exactly — endpoint
 * and model read from Writer.LANES (the nvidia row), Writer's
 * SYSTEM prompt, stream=true, max_tokens 3200, temperature
 * 0.7, reasoning_budget 0 for a Nemotron model — and runs
 * under the station's own supervision, Writer.supervise with
 * Writer.SILENCE_BUDGET_MS, on Writer's lane pool. It makes
 * its own connection and touches no station state, so a
 * running broadcast is not disturbed. This class is the only
 * caller; Writer's station path is untouched.
 */
public final class LaneDiagnostic {

    /** The fixed user message for the traced call: a plain
     *  factual item, marked as the test it is. */
    static final String TEST_GIST =
            "This is a TEST item for a lane diagnostic; it is not a real story. "
            + "Source item: NASA reports that the James Webb Space Telescope has "
            + "observed a distant gas giant exoplanet and detected water vapour "
            + "in its atmosphere, in a study published by a team of astronomers "
            + "this week. The planet orbits a cool red dwarf star about forty "
            + "light years from Earth, and the team says follow-up observations "
            + "are planned for next year.";

    private LaneDiagnostic() {}

    // ---------------- key shape ----------------

    /**
     * One lane's key, as shape only: "groq key: absent", or
     * "groq key: present, 52 chars". The NVIDIA lane also
     * reports the prefix every healthy key of its kind
     * carries: ", starts with nvapi-: yes". The key itself
     * never appears — only its length and, for NVIDIA, that
     * one public prefix.
     */
    static String keyShapeLine(String laneName, String key, boolean nvidiaLane) {
        if (key == null || key.length() == 0) {
            return laneName + " key: absent";
        }
        String s = laneName + " key: present, " + key.length() + " chars";
        if (nvidiaLane) {
            s += ", starts with nvapi-: " + (key.startsWith("nvapi-") ? "yes" : "no");
        }
        return s;
    }

    /** The three lanes' shape lines, names from Writer.LANES. */
    static String[] keyShapeLines(String[] keys) {
        String[] out = new String[Writer.LANES.length];
        for (int i = 0; i < Writer.LANES.length; i++) {
            String name = Writer.LANES[i][0];
            out[i] = keyShapeLine(name, keyForLane(name, keys),
                    "nvidia".equals(name));
        }
        return out;
    }

    /**
     * A lane's key out of a LaneKeys array, by name (5.1).
     * LaneKeys.load's order is its own — {groq, openrouter,
     * nvidia} — and is NOT the cascade's order; through 5.0
     * the two orders coincided and this class paired lanes
     * with keys by position, which the 5.1 cascade reorder
     * would have silently mispair (the readout would have
     * shown Groq's key under NVIDIA's name). Pairing is by
     * name now, so neither order can drift against the other.
     */
    static String keyForLane(String name, String[] keys) {
        if (keys == null || name == null) {
            return null;
        }
        int idx = "groq".equals(name) ? 0
                : "openrouter".equals(name) ? 1
                : "nvidia".equals(name) ? 2 : -1;
        return idx >= 0 && idx < keys.length ? keys[idx] : null;
    }

    // ---------------- the trace ----------------

    /**
     * What one traced call did, in numbers only. Written by
     * the lane worker as the exchange runs; read once the
     * supervisor returns. On an abandonment the disconnect
     * races the worker's unwind, so the classification reads
     * the abandoned flag — set by the abandon hook itself,
     * before the cut — never the worker's late exception.
     */
    static final class Trace {
        volatile int httpStatus = -1;          // -1: no response code seen
        volatile long headersMs = -1;          // call start -> response code
        volatile long firstLineMs = -1;        // call start -> first line read
        volatile int reasoningDeltas = 0;
        volatile int contentDeltas = 0;
        volatile int contentChars = 0;
        volatile long maxGapMs = 0;            // longest silence between lines
        volatile long totalMs = -1;            // call start -> supervisor return
        volatile String finishReason = null;   // when the stream names one
        volatile String exceptionClass = null; // class name only, never a message
        volatile boolean abandoned = false;    // the silence budget fired
        volatile boolean workerFinished = false;
        volatile boolean streamEnded = false;  // [DONE] or a clean EOF
    }

    /**
     * The exit, exactly one of the four. The order is the
     * causation order: a budget cut explains everything the
     * worker records after it; a worker's own exception comes
     * next; then an HTTP refusal; a worker that simply ran to
     * the end of its stream completed. The residue — a worker
     * that neither finished, nor was cut, nor recorded
     * anything — is reported as an unrecorded exception
     * rather than dressed up as a completion.
     */
    static String classifyExit(Trace t) {
        if (t.abandoned) {
            return "SILENCE-CUT";
        }
        if (t.exceptionClass != null) {
            return "EXCEPTION";
        }
        if (t.httpStatus >= 0 && (t.httpStatus < 200 || t.httpStatus >= 300)) {
            return "HTTP-ERROR";
        }
        if (t.workerFinished) {
            return "COMPLETED";
        }
        return "EXCEPTION";
    }

    /** The trace's readout lines, in display order. */
    static String[] traceLines(Trace t) {
        List<String> lines = new ArrayList<String>();
        lines.add("http status: " + (t.httpStatus < 0
                ? "none" : String.valueOf(t.httpStatus)));
        lines.add("headers at: " + msOrNotReached(t.headersMs));
        lines.add("first line at: " + msOrNotReached(t.firstLineMs));
        lines.add("reasoning deltas: " + t.reasoningDeltas);
        lines.add("content deltas: " + t.contentDeltas);
        lines.add("content chars: " + t.contentChars);
        lines.add("max gap between lines: " + t.maxGapMs + " ms");
        lines.add("total: " + msOrNotReached(t.totalMs));
        lines.add("finish reason: " + (t.finishReason == null
                ? "none" : t.finishReason));
        String exit = classifyExit(t);
        if ("EXCEPTION".equals(exit)) {
            exit += " (" + (t.exceptionClass == null
                    ? "unrecorded" : t.exceptionClass) + ")";
        }
        lines.add("exit: " + exit);
        return lines.toArray(new String[0]);
    }

    private static String msOrNotReached(long ms) {
        return ms < 0 ? "not reached" : ms + " ms";
    }

    /** The whole SETUP readout: key shapes, then the trace —
     *  or the not-run line when there was no usable key. */
    static String fullReport(String[] keys, Trace trace) {
        StringBuilder sb = new StringBuilder();
        sb.append("LANE KEYS (shape only)");
        for (String line : keyShapeLines(keys)) {
            sb.append('\n').append(line);
        }
        sb.append("\n\nNVIDIA LANE TEST");
        if (trace == null) {
            sb.append("\ncall: not run — nvidia key absent or too short to use");
        } else {
            for (String line : traceLines(trace)) {
                sb.append('\n').append(line);
            }
        }
        return sb.toString();
    }

    // ---------------- the run ----------------

    /**
     * The full diagnostic for SETUP: resolve the keys the way
     * the station does, then trace one NVIDIA call when a
     * usable key stands (longer than 8 chars — the station's
     * own skip threshold in Writer.callLanes). Blocking; the
     * caller runs it on a background thread.
     */
    public static String runDiagnostic(Context ctx) {
        String[] keys = LaneKeys.load(ctx);
        String nvidiaKey = keyForLane("nvidia", keys);
        Trace trace = null;
        if (nvidiaKey != null && nvidiaKey.length() > 8) {
            trace = runTracedCall(nvidiaKey);
        }
        return fullReport(keys, trace);
    }

    /**
     * One traced call to the NVIDIA lane, mirroring
     * Writer.callLane's exchange under the station's own
     * supervision. The worker records the trace as it goes;
     * the supervisor's verdict — completed, or cut at ten
     * seconds of silence — is the station's own.
     */
    static Trace runTracedCall(String key) {
        final Trace t = new Trace();
        final long start = System.currentTimeMillis();
        // the NVIDIA row, found by name (5.1): its position
        // in the table is the cascade's business, not this
        // trace's — through 5.0 the row stood last and was
        // read by index
        final int nv = Writer.laneIndex("nvidia");
        final String endpoint = Writer.LANES[nv][1];
        final String model = Writer.LANES[nv][2];

        final HttpURLConnection c;
        final byte[] payload;
        try {
            JSONArray messages = new JSONArray();
            messages.put(new JSONObject().put("role", "system")
                    .put("content", Writer.SYSTEM));
            messages.put(new JSONObject().put("role", "user")
                    .put("content", TEST_GIST));
            JSONObject body = new JSONObject();
            body.put("model", model);
            body.put("messages", messages);
            body.put("max_tokens", 3200);
            body.put("temperature", 0.7);
            body.put("stream", true);
            if (Writer.reasoningOffFor(model)) {
                body.put("reasoning_budget", 0);
            }
            payload = body.toString().getBytes(StandardCharsets.UTF_8);

            c = (HttpURLConnection) new URL(endpoint).openConnection();
            c.setRequestMethod("POST");
            c.setRequestProperty("Authorization", "Bearer " + key);
            c.setRequestProperty("Content-Type", "application/json");
            c.setConnectTimeout(10000);
            c.setReadTimeout(90000);
            c.setDoOutput(true);
        } catch (Exception e) {
            t.exceptionClass = e.getClass().getName();
            t.workerFinished = true;
            t.totalMs = System.currentTimeMillis() - start;
            return t;
        }

        final AtomicLong progress = new AtomicLong(start);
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
                    t.httpStatus = code;
                    t.headersMs = System.currentTimeMillis() - start;
                    if (code < 200 || code >= 300) {
                        return null;
                    }
                    InputStream in = c.getInputStream();
                    try {
                        readStream(in, progress, start, t);
                    } finally {
                        try { in.close(); } catch (Exception ignored) {}
                    }
                } catch (Exception e) {
                    t.exceptionClass = e.getClass().getName();
                } finally {
                    t.workerFinished = true;
                }
                return null;
            }
        };
        Writer.supervise(exchange, progress, Writer.SILENCE_BUDGET_MS,
                new Runnable() {
                    @Override
                    public void run() {
                        // flagged before the cut: the cut is the
                        // cause of whatever the worker records next
                        t.abandoned = true;
                        try {
                            c.disconnect();
                        } catch (Exception ignored) {}
                    }
                });
        t.totalMs = System.currentTimeMillis() - start;
        return t;
    }

    /**
     * Read the response stream the way Writer.assembleStream
     * does — progress stamped at every line read, any bytes at
     * all are work happening — while counting what the trace
     * reports: first line, the longest gap between lines, the
     * reasoning and content deltas, the content's characters,
     * and the finish reason when the stream names one. The
     * words themselves are counted and discarded, never kept.
     */
    private static void readStream(InputStream in, AtomicLong progress,
                                   long start, Trace t) throws Exception {
        BufferedReader r = new BufferedReader(
                new InputStreamReader(in, StandardCharsets.UTF_8));
        String line;
        long lastLineAt = -1;
        while ((line = r.readLine()) != null) {
            long now = System.currentTimeMillis();
            if (progress != null) {
                progress.set(now);
            }
            if (t.firstLineMs < 0) {
                t.firstLineMs = now - start;
            }
            if (lastLineAt >= 0) {
                long gap = now - lastLineAt;
                if (gap > t.maxGapMs) {
                    t.maxGapMs = gap;
                }
            }
            lastLineAt = now;
            if (line.startsWith("data:")) {
                String payload = line.substring(5).trim();
                if ("[DONE]".equals(payload)) {
                    t.streamEnded = true;
                    break;
                }
                if (extractStringField(payload, "reasoning_content") != null) {
                    t.reasoningDeltas++;
                }
                String frag = Writer.extractContent(payload);
                if (frag != null) {
                    t.contentDeltas++;
                    t.contentChars += frag.length();
                }
                String fr = extractStringField(payload, "finish_reason");
                if (fr != null) {
                    t.finishReason = fr;
                }
            }
        }
        t.streamEnded = true;
    }

    /**
     * The value of the first "key" string in a chunk of lane
     * JSON, unescaped; null when the chunk carries none, or
     * carries it null or non-string. Hand-parsed, the same
     * discipline as Writer.extractContent, so the diagnostic
     * reads the stream the way the station does.
     */
    static String extractStringField(String json, String key) {
        int i = json.indexOf("\"" + key + "\"");
        if (i < 0) {
            return null;
        }
        int colon = json.indexOf(':', i + key.length() + 2);
        if (colon < 0) {
            return null;
        }
        int p = colon + 1;
        while (p < json.length()
                && (json.charAt(p) == ' ' || json.charAt(p) == '\t')) {
            p++;
        }
        if (p >= json.length() || json.charAt(p) != '"') {
            return null; // null or non-string carries no value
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
}
