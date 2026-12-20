package ca.mrnight.syncfm;

/**
 * The buffer-leave latch (2.6, the reduced chain).
 *
 * The latch's law: a story leaving the text buffer for
 * the speaker records a leave; leaves coalesce — any
 * number of leaves while a cycle runs amount to exactly
 * one owed cycle, because the loop re-reads the state
 * of the blocks before it sleeps again. The writer loop
 * waits on this latch when the block machine names no
 * production target — every block already full, or
 * (5.1) every unfilled block dry — and a leave is what
 * can change that.
 *
 * The latch's monitor also carries the station's change
 * signal (3.0, Item 5): state changes that another loop
 * used to discover by polling — a story produced, speech
 * paused or resumed, a steer — call signalChange(), and
 * a loop that has nothing to do waits in awaitChange()
 * and wakes the moment the signal lands, instead of
 * waking on a timer to look. 5.1 (the power audit §7
 * item 5): the generation loop's waits ride on this
 * monitor with no timeout of their own — the backstop
 * polls are gone; shutdown's interrupt and the engine
 * epoch are the exits, as they are for every other loop.
 *
 * The 3.0 stack-law seam that used to stand here
 * (STACK_MAX / hasRoom — the level law of the buffer
 * that held ten) is removed in 5.1 (the audit §7
 * item 7): the block law replaced the stack in 3.6,
 * and nothing in the station has read the seam since.
 * The latch itself was never the seam's — it predates
 * the stack and outlives it.
 */
public class ProductionTrigger {

    private boolean pending = false;

    /** A story has left the buffer for the speaker. */
    public synchronized void storyLeft() {
        pending = true;
        notifyAll();
    }

    /**
     * Wait up to ms for a leave. Returns true — the leave
     * consumed — when one was owed or arrives in the wait;
     * false on timeout, with any leave that raced the
     * timeout left pending for the next call. An interrupt
     * reports false and likewise leaves the latch as it was.
     */
    public synchronized boolean awaitLeave(long ms) {
        long deadline = System.currentTimeMillis() + ms;
        while (!pending) {
            long left = deadline - System.currentTimeMillis();
            if (left <= 0) {
                return false;
            }
            try {
                wait(left);
            } catch (InterruptedException e) {
                return false;
            }
        }
        pending = false;
        return true;
    }

    /**
     * Announce a change somewhere in the station — a story
     * produced, speech paused or resumed, the lean moved.
     * Wakes every awaitChange waiter at once; sets no flag
     * of its own, because each waiter re-reads its own
     * condition when it wakes.
     */
    public synchronized void signalChange() {
        notifyAll();
    }

    /**
     * Wait up to ms for a change on this monitor — a leave,
     * or any signalChange. A timeout of 0 waits until a
     * signal or an interrupt ends it (5.1 — the backstop
     * polls are gone; the generation loop waits this way,
     * and shutdown's interrupt is its exit). A positive
     * timeout is a backstop, not the mechanism: it exists
     * so a waiter periodically re-checks what no signal
     * announces (a shelf edit landing under a latched
     * writer loop). An interrupt simply ends the wait;
     * the caller re-checks its guards either way.
     */
    public synchronized void awaitChange(long ms) {
        try {
            wait(ms);
        } catch (InterruptedException e) {
            // the caller re-checks its guards
        }
    }
}
