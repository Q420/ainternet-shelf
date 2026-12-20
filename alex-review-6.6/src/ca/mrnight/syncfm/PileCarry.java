package ca.mrnight.syncfm;

import java.util.ArrayDeque;
import java.util.List;

/**
 * The carried pile (5.1 — the power audit §7 item 3,
 * fixing its W2 / culprit 2).
 *
 * Through 5.0, one production cycle gathered its
 * target's whole table, capped the merged pile at
 * twelve, took one story from it (two on a bulletin
 * turn) — and threw the other ten or eleven
 * already-fetched, already book-checked candidates
 * away. The next story for the same block gathered
 * from zero: filling one block of ten cost ten full
 * sweeps, and a cold fill of the shipped registry
 * cost on the order of 8,290 feed fetches, every one
 * a fresh connection (the audit's §2 arithmetic).
 *
 * The carry is the pile, kept: the cycle that gathers
 * stocks the pile here under its target's name, and
 * the block's next cycles walk what is already in the
 * phone's hand. The carry is re-gathered only when it
 * empties or the target changes — a different topic's
 * cycle never walks another topic's pile. Nothing
 * about the stories changes: same pile, same order,
 * same book — the service's validate walk still gates
 * every candidate at its take, exactly as it did when
 * the pile was fresh, and a candidate the book refuses
 * is dropped as the walk passes it, as it was when the
 * whole pile was thrown away.
 *
 * This class is the container only: whose pile, how
 * much of it stands, the next candidate. The gather,
 * the book and the write are the service's.
 */
public class PileCarry {

    /** The topic whose pile stands carried; null when
     *  nothing stands. */
    private String key;

    /** The carried candidates, in the pile's own
     *  (freshest-first) order. */
    private final ArrayDeque<Scout.Story> pile =
            new ArrayDeque<Scout.Story>();

    /** The carried pile stands for this topic and has
     *  candidates left to walk. */
    public synchronized boolean holdsFor(String k) {
        return k != null && k.equals(key) && !pile.isEmpty();
    }

    /** Stock a fresh gather's pile under its topic,
     *  replacing whatever stood carried. */
    public synchronized void stock(String k, List<Scout.Story> fresh) {
        key = k;
        pile.clear();
        if (fresh != null) {
            pile.addAll(fresh);
        }
    }

    /** The next candidate in the pile's order, or null
     *  when the carried pile stands empty. */
    public synchronized Scout.Story poll() {
        return pile.poll();
    }

    /** How many candidates stand carried. */
    public synchronized int size() {
        return pile.size();
    }

    /** The topic whose pile stands carried, or null. */
    public synchronized String key() {
        return key;
    }

    /** Drop the carried pile (a fresh start's clean
     *  slate, beside the blocks' own). */
    public synchronized void clear() {
        key = null;
        pile.clear();
    }
}
