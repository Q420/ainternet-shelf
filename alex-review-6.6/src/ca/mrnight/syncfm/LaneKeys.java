package ca.mrnight.syncfm;

import android.content.Context;
import android.content.SharedPreferences;
import android.net.Uri;

import java.io.BufferedReader;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;

/**
 * Where the Writer's lane keys come from (Ben's design,
 * 2026-12-16): one Markdown file he owns, linked once through
 * the system file picker, with a labelled line per lane —
 *
 *     Groq: gsk_...
 *     OpenRouter: sk-or-...
 *     NVIDIA: nvapi-...
 *
 * The file is re-read on the station's key re-check cadence, so
 * an edit lands everywhere on its own. Keys pasted into SETUP
 * remain as a fallback; a key found in the file wins over the
 * pasted one. Keys are read only on this phone and never leave
 * it except to their own lane's endpoint, as before.
 *
 * 6.4 — THE KEYS RIDE IN (Amendment 1 to the 6.4 scope
 * paper; Ben's ruling, 2026-12-19 17:50: "ship it to me
 * with the keys already in it"). This build carries Ben's
 * keys file inside it as an embedded payload. At load —
 * the first start, in practice — when NO key stands in
 * either standing source, the payload gets the same parse
 * the linked file gets, and the result is adopted into
 * the pasted store: from then on the keys simply stand,
 * reported as "saved" like any pasted key, and the
 * payload is never consulted again. Keys already standing
 * are never overwritten by it. A build whose payload is
 * absent behaves exactly as 6.3 did. The payload is a
 * FOR-BEN-ONLY build's cargo: the product line ships
 * without it, and its values are never printed anywhere —
 * presence and lane pairing only, the diagnostic's
 * discipline.
 */
public final class LaneKeys {

    public static final String PREFS = "keysfile";
    public static final String PREF_URI = "uri";
    private static final String[] LABELS = {"groq", "openrouter", "nvidia"};

    private LaneKeys() {}

    /** The embedded payload's asset name (6.4). */
    static final String PAYLOAD_ASSET = "embedded-keys.txt";

    /** {groq, openrouter, nvidia} — file first, pasted
     *  fallback; and, when no key stands at all, the
     *  embedded payload's adoption (6.4). */
    public static String[] load(Context ctx) {
        return loadWithPayload(ctx, readPayload(ctx));
    }

    /** load with the payload's text named — the bench's
     *  seam (6.4). The standing sources resolve exactly
     *  as they always have; the payload is reached only
     *  when not one lane stands keyed from either. */
    static String[] loadWithPayload(Context ctx, String payloadText) {
        SharedPreferences lanes = ctx.getSharedPreferences("lanes", Context.MODE_PRIVATE);
        String[] out = new String[]{
                lanes.getString("groq", ""),
                lanes.getString("openrouter", ""),
                lanes.getString("nvidia", ""),
        };
        String[] fromFile = parse(readLinkedFile(ctx));
        for (int i = 0; i < 3; i++) {
            if (fromFile[i].length() > 8) {
                out[i] = fromFile[i];
            }
        }
        for (int i = 0; i < 3; i++) {
            if (out[i].length() > 8) {
                return out; // keys stand: the payload
                // never overwrites what stands
            }
        }
        String[] adopted = adoptPayload(ctx, payloadText);
        return adopted != null ? adopted : out;
    }

    /**
     * Adopt the payload's keys (6.4): the same parse the
     * linked file gets, its result saved into the pasted
     * store under the lane names — paired by name, as
     * everywhere else — so the keys stand from then on
     * and this door is never reached again. Null when
     * the payload carries no key at all (an absent
     * payload included): the caller keeps 6.3's answer.
     */
    static String[] adoptPayload(Context ctx, String payloadText) {
        String[] parsed = parse(payloadText);
        boolean any = false;
        for (int i = 0; i < 3; i++) {
            if (parsed[i].length() > 8) {
                any = true;
            }
        }
        if (!any) {
            return null;
        }
        SharedPreferences.Editor e = ctx.getSharedPreferences(
                "lanes", Context.MODE_PRIVATE).edit();
        for (int i = 0; i < 3; i++) {
            if (parsed[i].length() > 8) {
                e.putString(LABELS[i], parsed[i]);
            }
        }
        e.apply();
        return parsed;
    }

    /** The embedded payload's text, or "" when this
     *  build carries none (6.4): an absent asset is a
     *  build without keys in it, and load behaves
     *  exactly as 6.3's did. */
    private static String readPayload(Context ctx) {
        try {
            InputStream in = ctx.getAssets().open(PAYLOAD_ASSET);
            if (in == null) {
                return "";
            }
            BufferedReader r = new BufferedReader(
                    new InputStreamReader(in, StandardCharsets.UTF_8));
            StringBuilder sb = new StringBuilder();
            String line;
            while ((line = r.readLine()) != null && sb.length() < 262144) {
                sb.append(line).append('\n');
            }
            r.close();
            return sb.toString();
        } catch (Exception e) {
            return "";
        }
    }

    /** Per-lane source for the SETUP readout: "file", "saved", or "". */
    public static String[] sources(Context ctx) {
        SharedPreferences lanes = ctx.getSharedPreferences("lanes", Context.MODE_PRIVATE);
        String[] pasted = new String[]{
                lanes.getString("groq", ""),
                lanes.getString("openrouter", ""),
                lanes.getString("nvidia", ""),
        };
        String[] fromFile = parse(readLinkedFile(ctx));
        String[] out = new String[3];
        for (int i = 0; i < 3; i++) {
            if (fromFile[i].length() > 8) {
                out[i] = "file";
            } else if (pasted[i].length() > 8) {
                out[i] = "saved";
            } else {
                out[i] = "";
            }
        }
        return out;
    }

    public static boolean isLinked(Context ctx) {
        return ctx.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
                .getString(PREF_URI, "").length() > 0;
    }

    public static String signature(String[] keys) {
        StringBuilder sb = new StringBuilder();
        for (String k : keys) {
            sb.append(k == null ? 0 : k.hashCode()).append(':');
        }
        return sb.toString();
    }

    private static String readLinkedFile(Context ctx) {
        String uri = ctx.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
                .getString(PREF_URI, "");
        if (uri.length() == 0) {
            return "";
        }
        try {
            InputStream in = ctx.getContentResolver()
                    .openInputStream(Uri.parse(uri));
            if (in == null) {
                return "";
            }
            BufferedReader r = new BufferedReader(
                    new InputStreamReader(in, StandardCharsets.UTF_8));
            StringBuilder sb = new StringBuilder();
            String line;
            while ((line = r.readLine()) != null && sb.length() < 262144) {
                sb.append(line).append('\n');
            }
            r.close();
            return sb.toString();
        } catch (Exception e) {
            return "";
        }
    }

    /**
     * One labelled line per lane. The label may sit in markdown
     * dressing (**Groq:**, ## Groq, - Groq —); the key is the
     * first long token after it on the same line.
     */
    static String[] parse(String text) {
        String[] out = {"", "", ""};
        if (text == null || text.length() == 0) {
            return out;
        }
        for (String raw : text.split("\n")) {
            String line = raw.replace("*", "").replace("#", "")
                    .replace("`", "").trim();
            String low = line.toLowerCase();
            for (int i = 0; i < 3; i++) {
                if (out[i].length() > 0) {
                    continue;
                }
                int at = low.indexOf(LABELS[i]);
                if (at < 0 && i == 1) {
                    at = low.indexOf("open router");
                }
                if (at < 0) {
                    continue;
                }
                String rest = line.substring(at + LABELS[i].length());
                rest = rest.replaceFirst("^[\\s:=\\-–—]+", "");
                for (String tok : rest.split("\\s+")) {
                    String t = tok.replaceAll("[^A-Za-z0-9_\\-\\.]", "");
                    if (t.length() >= 16) {
                        out[i] = t;
                        break;
                    }
                }
            }
        }
        return out;
    }
}
