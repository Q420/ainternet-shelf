package ca.mrnight.syncfm;

/**
 * The engine epoch (3.0, Item 4 — the stop/play fix; Ben's
 * bug report, 2026-12-18: "if I stop the stream, and play,
 * it perpetually gathers").
 *
 * One number for the whole engine room. Every production,
 * generation and playback loop is started carrying the
 * epoch of its run and consults this counter as it works:
 * a loop whose epoch is no longer current exits at its
 * next check, and the production cycle re-checks before
 * it offers anything to the buffer, so a stale loop cannot
 * produce. Shutdown ADVANCES the epoch — the loops of the
 * old run are thereby sentenced at once, deterministically,
 * whether or not their interrupts have landed yet — and a
 * start confirms the previous run's threads dead (bounded
 * join) before it declares itself started, so stop → play
 * is mechanically a first start.
 *
 * 6.4 (the start-boundary fix — the 6.4 scope paper
 * §2.1): a START advances the epoch too, and the new
 * run carries the new generation. Through 6.3 only
 * shutdown advanced it, so the fill a stop leaves
 * running — started after shutdown's advance — shared
 * its epoch with the stream that retired it, and a
 * fill thread surviving its bounded join produced
 * inside the new run as a current-epoch ghost. Now
 * every boundary moves the number: what stands on the
 * far side of a start is a new generation by
 * construction, exactly as a fresh install's is.
 *
 * 6.5 (the bare pipeline — the scope paper §3.7, the
 * residue): the fill this counter spent 6.4 sentencing
 * is gone, and the counter STAYS — reduced to the one
 * job the code still needs it for. A previous run's
 * thread CAN outlive its run: the joins at the
 * boundaries are bounded (1200/600 ms) while a
 * gather's network timeouts run to 15–20 s, so a
 * writer caught mid-gather at a stop survives its
 * join with its interrupt already spent. When the
 * next start flips the shared running flag back up,
 * only the epoch tells that survivor it is not the
 * live run: it exits at its next check, and its
 * in-flight cycle drops at produceOne's stale door.
 * The voice threads read it the same way. Nothing
 * else is left for it to do, and it does nothing else.
 *
 * Pure arithmetic on one int: no Android, no allocation.
 * The bench drives this class itself.
 */
public class EngineEpoch {

    private int current = 0;

    /** The epoch a loop starting now must carry. */
    public synchronized int current() {
        return current;
    }

    /** Sentence every loop of the current run. Returns the
     *  new current epoch — the one the next run will carry. */
    public synchronized int advance() {
        return ++current;
    }

    /** True while a loop carrying this epoch is the live run. */
    public synchronized boolean isCurrent(int epoch) {
        return epoch == current;
    }
}
