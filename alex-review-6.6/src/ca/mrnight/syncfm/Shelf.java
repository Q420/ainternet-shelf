package ca.mrnight.syncfm;

import android.os.Build;
import android.os.Environment;

import java.io.File;

/**
 * THE SHELF (Ben's requirement, 2026-12-16): the
 * station's shared files live in a folder in shared
 * storage that he can see, downloaded once, and every
 * sync fm build finds them there — the told register,
 * the block store, topics, programmes, the listener
 * file, and the voice engine's model files. Needs his
 * all-files grant (a one-time settings toggle per
 * app); readers use direct paths, which is what the
 * grant is for. Without the grant the app falls back
 * to its own private folder, exactly as before.
 *
 * Through 5.3 these helpers lived on KokoroVoice,
 * which is where the shelf was born. When Kokoro
 * retired (6.0) the shelf stayed — it was never hers;
 * Producer, Topics, Programme and Prefs all read
 * through here now (BlockStore did too, until 6.5
 * took the store out). The folder name and the
 * grant test are byte-for-byte the ones 5.3 used: the
 * shelf on Ben's phone does not move.
 */
public class Shelf {

    public static final String SHELF_FOLDER = "syncfm-shelf";

    public static File shelfDir() {
        return new File(Environment.getExternalStorageDirectory(), SHELF_FOLDER);
    }

    public static boolean shelfGranted() {
        return Build.VERSION.SDK_INT >= 30
                && Environment.isExternalStorageManager();
    }

    private Shelf() {
    }
}
