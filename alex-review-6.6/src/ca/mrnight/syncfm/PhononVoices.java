package ca.mrnight.syncfm;

import android.content.Context;
import android.content.SharedPreferences;

import java.io.File;
import java.util.Collections;
import java.util.HashSet;
import java.util.Set;

/**
 * The Phonon voices Ben picked (6.2 — SYNC-FM-6.2-
 * SCOPE-2026-12-19 §1.3; Ben's roster ruling,
 * 2026-12-19 16:24-16:25: the picked set, corrected
 * by his own asterisk to 32). Thirty-two voices from
 * Gradium's catalogue — ten female, ten male, and
 * the twelve characters of the funny bench — standing
 * in the drawer's picker in three groups. The roster
 * is governed by PHONON-VOICE-SHORTLIST-2026-12-19:
 * its appendix is the name-and-id record, and this
 * table is checked against it by the bench, entry
 * for entry. The rest of the catalogue is not in
 * this build, by the paper's §2.
 *
 * A voice is a file: voices/&lt;id&gt;.safetensors in
 * the model folder, beside Harper's — the shelf when
 * the grant stands, the app's private folder when
 * it does not, exactly where PhononVoice.modelDir
 * already points. Every one of the 32 measures the
 * same 256,136 bytes at the pinned voices revision
 * (all 32 measured on this machine, 2026-12-19 —
 * the same size as Harper's file and the model's
 * default voice), so presence is the essentials'
 * own discipline: the file, at its exact size.
 *
 * Fetch-on-pick, download-once (Ben's standing voice
 * law from the Kokoro era: download the voice he's
 * trying to use, as he tries to use it). A pick
 * whose file is not here fetches it — once — from
 * the pinned voices repo, through the essentials'
 * own downloader; a pick whose file stands here is
 * instant. The picks themselves live in the "voice"
 * preferences: the host under KEY_HOST (Harper on a
 * fresh install — the one voice Ben's ear has
 * approved), the guest under KEY_GUEST, empty for
 * the standing default, same as host.
 *
 * 6.4 (Amendment 2): all 32 files ride inside the
 * build as embedded assets. A pick adopts its file
 * from the payload first — copy replaces download —
 * and the fetch above remains as the fallback for a
 * file the payload does not cover. In this build
 * line a roster voice stands ready from the first
 * open; there is no tap-to-download state for it.
 */
public class PhononVoices {

    public static final int GROUP_FEMALE = 0;
    public static final int GROUP_MALE = 1;
    public static final int GROUP_CHARACTERS = 2;

    public static final String[] GROUP_LABELS = {
            "Female", "Male", "Characters",
    };

    /** {name, catalogue id, group} — the shortlist's
     *  order within each group (the paper's §1.3). */
    public static final String[][] ROSTER = {
            {"Harper", "4SZHfMpw-p46Ywgs", "0"},
            {"Hadley", "bXwrkHhURL1VFJdG", "0"},
            {"Everly", "vjFyp2BcCyTlUmYb", "0"},
            {"Delia", "nGzMHMPAWGaJFHOo", "0"},
            {"Juniper", "NIWIOv5vTi5eRMj8", "0"},
            {"Zoey", "NbpkqMVS3CJeq2j8", "0"},
            {"Marlowe", "Bla6SbVMczYnOhfK", "0"},
            {"Brooklyn", "D6COLz20Hw7uh3UK", "0"},
            {"Tilly", "4rdlkbxRv4m3UQTW", "0"},
            {"Bryony", "gfP44RlHwr2kEwk7", "0"},
            {"Trevor", "0zLApsZfVLLNaEGl", "1"},
            {"Preston", "qIxlZ7Ei8KvWlyQH", "1"},
            {"Miles", "d9XCyhjo4JhkHF1d", "1"},
            {"Sterling", "6MFfc37kq0sBjBjy", "1"},
            {"Easton", "LMDIYE0Oa377Qh6Z", "1"},
            {"Micah", "40QrMVgAxFiUnP9f", "1"},
            {"Russell", "_6Aslh2DxfmnRLmP", "1"},
            {"Reuben", "CF0NgaMwHMMrHZn0", "1"},
            {"Toby", "dME3IWyZBvmh1n1q", "1"},
            {"Hugh", "YyKcxPG7iIgS3jsK", "1"},
            {"Captain Silas Blackwater", "xPDpsV3F592srkjA", "2"},
            {"Old Mortlake", "lX3LavMNdlIbgEHH", "2"},
            {"Vyrmathrax the Ancient", "xO8xQo3BrB8FuI6J", "2"},
            {"Grub the Ogre", "cYtsRSxV5q9IMehn", "2"},
            {"Sir Bramwell", "y2eiKxtQo2B67deU", "2"},
            {"Fairy Godmother", "QXNr0SvkukLB4wPq", "2"},
            {"The Thing Under the Stairs", "GXaSqMEmOg12OIYb", "2"},
            {"Morwenna of the Deep", "nOykTmcH9ydsGGIc", "2"},
            {"Azgorath", "dGyGDKo2osj7h3s7", "2"},
            {"Fennick the Young Elf", "cXoIXJ2llS8S0WOW", "2"},
            {"Master Aldric", "gSgG5Tor0GPEnqzC", "2"},
            {"The Snow Queen", "NIWoEurJHMJjyUTe", "2"},
    };

    /** Every catalogue voice file's exact size at the
     *  pinned revision — measured for all 32. */
    public static final long VOICE_BYTES = 256136L;

    public static final String PREFS = "voice";
    public static final String KEY_HOST = "phononHost";
    public static final String KEY_GUEST = "phononGuest";

    // ------------------------------------------------------------ the table

    /** The roster row for a catalogue id, or null. */
    public static String[] rowOf(String id) {
        if (id == null) {
            return null;
        }
        for (String[] row : ROSTER) {
            if (row[1].equals(id)) {
                return row;
            }
        }
        return null;
    }

    /** A voice's catalogue name, or null when the id
     *  is not one of the 32. */
    public static String nameOf(String id) {
        String[] row = rowOf(id);
        return row == null ? null : row[0];
    }

    /** A voice's group (GROUP_*), or -1. */
    public static int groupOf(String id) {
        String[] row = rowOf(id);
        return row == null ? -1 : Integer.parseInt(row[2]);
    }

    // ------------------------------------------------------------ the file

    /** A voice file's path inside the model folder —
     *  the layout Harper's file already stands in. */
    public static String relFor(String id) {
        return "voices/" + id + ".safetensors";
    }

    /** Where a voice file is fetched from: the pinned
     *  voices repo, the essentials' own address. */
    public static String urlFor(String id) {
        return PhononFiles.VOICES_REPO + relFor(id);
    }

    public static File fileFor(Context ctx, String id) {
        return new File(PhononVoice.modelDir(ctx), relFor(id));
    }

    /** The voice is here: its file stands at its
     *  exact size. A .part is a fetch in flight, not
     *  a voice. */
    public static boolean present(Context ctx, String id) {
        File f = fileFor(ctx, id);
        return f.isFile() && f.length() == VOICE_BYTES;
    }

    /** The voice rides in this build (6.4, Amendment
     *  2): its file stands among the embedded assets,
     *  so the pick adopts it from inside the app —
     *  instant, offline, no fetch. The drawer's
     *  standing words read this: a roster voice in a
     *  payload build stands ready before it is ever
     *  picked. */
    public static boolean assetStands(Context ctx, String id) {
        return rowOf(id) != null
                && PhononVoice.assetStands(ctx, relFor(id));
    }

    // ------------------------------------------------------------ the picks

    private static SharedPreferences prefs(Context ctx) {
        return ctx.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
    }

    /** The standing host pick: a catalogue id, Harper
     *  on a fresh install. A stored id that is not in
     *  the roster reads as Harper — the roster is the
     *  law of what can be picked. */
    public static String hostPick(Context ctx) {
        String id = prefs(ctx).getString(KEY_HOST, PhononFiles.HARPER_ID);
        return rowOf(id) != null ? id : PhononFiles.HARPER_ID;
    }

    public static void setHostPick(Context ctx, String id) {
        if (rowOf(id) == null) {
            return;
        }
        prefs(ctx).edit().putString(KEY_HOST, id).apply();
    }

    /** The standing guest pick: a catalogue id, or
     *  "" — same as host, the standing default. */
    public static String guestPick(Context ctx) {
        String id = prefs(ctx).getString(KEY_GUEST, "");
        if (id == null || id.isEmpty()) {
            return "";
        }
        return rowOf(id) != null ? id : "";
    }

    public static void setGuestPick(Context ctx, String id) {
        SharedPreferences.Editor e = prefs(ctx).edit();
        if (id == null || id.isEmpty() || rowOf(id) == null) {
            e.remove(KEY_GUEST);
        } else {
            e.putString(KEY_GUEST, id);
        }
        e.apply();
    }

    // ------------------------------------------------------------ the fetch

    private static final Set<String> FETCHING =
            Collections.synchronizedSet(new HashSet<String>());
    private static final Set<String> FAILED =
            Collections.synchronizedSet(new HashSet<String>());

    public static boolean isFetching(String id) {
        return FETCHING.contains(id);
    }

    /** The last fetch of this voice failed; the
     *  drawer says so, and another tap retries. */
    public static boolean fetchFailed(String id) {
        return FAILED.contains(id);
    }

    /**
     * Fetch a voice's file — once — in the
     * background (Ben's law: as he tries to use it).
     * No-op when the voice is already here, already
     * fetching, unknown to the roster, or while the
     * essentials download is in flight (its pool owns
     * the wire; the tap lands again after). The fetch
     * rides the essentials' own downloader, resume
     * and all, and lands in the model folder the
     * engine reads — the shelf when the grant stands.
     *
     * 6.4 (Amendment 2): the payload is tried first —
     * the voice is adopted from inside the build, a
     * copy instead of a download, instant and offline.
     * The download below is the standing fallback for
     * a file the payload does not cover; while the
     * assets stand it never triggers.
     */
    public static void fetch(final Context ctx, final String id) {
        if (rowOf(id) == null || present(ctx, id)
                || PhononVoice.downloading) {
            return;
        }
        synchronized (FETCHING) {
            if (FETCHING.contains(id)) {
                return;
            }
            FETCHING.add(id);
        }
        FAILED.remove(id);
        final Context app = ctx.getApplicationContext();
        new Thread(new Runnable() {
            @Override
            public void run() {
                try {
                    boolean ok = PhononVoice.adoptVoiceFile(
                            app, relFor(id), VOICE_BYTES);
                    if (!ok) {
                        ok = PhononVoice.downloadVoiceFile(
                                app, relFor(id), VOICE_BYTES);
                    }
                    if (!ok) {
                        FAILED.add(id);
                    }
                } catch (Throwable t) {
                    FAILED.add(id);
                } finally {
                    FETCHING.remove(id);
                }
            }
        }, "phonon-voice-fetch").start();
    }

    private PhononVoices() {
    }
}
