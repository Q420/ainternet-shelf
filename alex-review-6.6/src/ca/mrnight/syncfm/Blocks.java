package ca.mrnight.syncfm;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;

/**
 * Blocks — how topics feed the stream (3.6; the Topic
 * Plan, SYNC-FM-TOPIC-PLAN-2026-12-18 §4, Ben's model in
 * his words: "Ten stories in a row before topic change,
 * then the next ten, each topic is refreshed with new
 * stories as it finishes its ten" / "The scout and writer
 * constantly add until its ten. Then switches, then they
 * refill" / "Then no gaps :)"). The machine is 3.4's,
 * restored onto the 3.5 base by the Combined Plan
 * (SYNC-FM-COMBINED-PLAN-2026-12-18), with one correction
 * (below) and one simplification: keys are plain strand
 * names out of the 3.5 registry — 3.4's prefixed topic
 * keys belonged to the species the Identity Plan deleted,
 * and they do not come back.
 *
 * THE CORRECTION (3.6 — the restored scope §3.3; Alex's
 * finding on reading the 3.4 code, 2026-12-18): 3.4's
 * productionTarget() returned the first unfilled block
 * after the playing topic and kept returning it, so a
 * topic whose feeds or book ran dry monopolised
 * production — every later topic starved behind it,
 * head-of-line. The correction as built then was a dry
 * mark: a fruitless cycle marked its topic, and target
 * selection passed a marked topic over while an unmarked
 * unfilled block waited. The mark stood through 6.5 —
 * and 6.6 REMOVES it (the 6.6 final scope §2.4, Ben's
 * statement of 2026-12-19 20:05: anything beyond his
 * three sentences that can stand between a block and
 * its replacement story does not need to exist). The
 * mark was exactly that: state held against a topic
 * between its story leaving and its replacement being
 * written. The head-of-line concern it answered is
 * carried differently now, and more simply: target
 * selection takes the writer loop's round with it
 * (productionTarget(Set)) — the loop attempts each
 * block it owes once per round, in the scan's order,
 * and sleeps its plain poll when a round comes back
 * empty. The machine itself keeps no record of a
 * fruitless cycle: ask it twice, it names the same
 * target twice.
 *
 * 3.7 — ONE STREAM (the One-Stream Outline; the 3.7
 * scope §2): the lean is gone, and with it the lean
 * epoch this take used to judge entries by. Every entry
 * in a block is the stream's own and is spoken in its
 * turn — nothing is set aside for belonging to an older
 * aim, because there are no aims anymore, only the one
 * stream. In the lean's place, the STEER (steerTo): the
 * listener taps a topic's button and the rotation
 * re-anchors at that topic — production refills the set-
 * down block toward ten with fresh stories, and the
 * rotation resumes FROM the directed block.
 *
 * 3.8 — BLOCKS PLAY UNFILLED (the 3.8 scope,
 * SYNC-FM-3.8-UNFILLED-BLOCKS-SCOPE-2026-12-18 §2;
 * Ben's rulings, 2026-12-18 18:43–18:45: "It's filling
 * every block of ten before the speaker starts 😂 no
 * wonder it's gathering so long" / "A block can play
 * unfilled because by the time the speaker is done, the
 * next block will be complete. That rule was old
 * machinery" / "As long as it caps at ten writes per
 * block"). The full-ten promotion gate is removed:
 * everywhere the machine asked "is it full?" before the
 * speaker may have a block it now asks "is it empty?".
 * The ten-write cap stands as law on every path
 * (offer() refuses an eleventh write). And a steer to
 * an EMPTY block stands unspent until the block holds
 * its first story: production re-aims at the directed
 * topic first (productionTarget, while the directed
 * block stands empty), the blocks at hand play on,
 * and the directed block
 * joins at the next junction once it holds a story.
 *
 * 5.0 — BUFFER-FIRST FEEDING (the 5.0 scope,
 * SYNC-FM-5.0-BUFFER-FIRST-SCOPE-2026-12-19 §1–§2;
 * Ben's law, restated by him 2026-12-19 05:54: the
 * point of the buffer is that it is always being
 * filled — "there is always a story on standby in the
 * buffer"). The block of ten stops being the playback
 * unit and becomes the RESERVOIR it was designed as.
 * Between the blocks and the speaker stands the BUFFER,
 * three stories deep:
 *
 * - A block FEEDS the buffer three stories at a time
 *   from its top (feedBatch): the buffer plays its
 *   three, then the next topic's block feeds three.
 *   The turn order is the rotation's, read from the
 *   topic whose batch fed last (turnKey) — the anchor
 *   the whole-block machine kept in its playing key.
 * - Production writes new stories to the BOTTOM of a
 *   block (offer, as ever) as its top drains, keeping
 *   blocks full at ten behind the speaker, under the
 *   standing law: a story leaving for the speaker
 *   starts the next gather. Production's scan
 *   (productionTarget) is unchanged in shape, anchored
 *   at the last feeder.
 * - THE GAP ORDER IS GONE (6.5 — the bare pipeline):
 *   a feed that cannot complete its three from the
 *   in-turn block closes short, and the batch plays at
 *   what it holds. Nothing completes it — no gap
 *   topic, no fifty-back valve (both removed whole,
 *   §3 of the 6.5 paper).
 * - A topic whose sweep finds no untold story is
 *   unavailable for that attempt: its block drains,
 *   and production moves on within the same round —
 *   the writer loop's round, since 6.6 (the dry mark
 *   that used to carry this is out; see the correction
 *   above). An empty block is passed over by the feed,
 *   as it was by promotion.
 *
 * The steer (3.7) reads in the buffer's terms: the
 * buffer is the playing block now. Steering to the
 * topic whose batch stands in the buffer is a no-op —
 * the stream is already there. Any other steer sets
 * the buffer down: each unplayed segment returns to
 * the HEAD of its own topic's standing block, in its
 * order, ahead of anything produced since — the
 * interrupted block keeps its unplayed stories exactly
 * as the 3.7 set-down kept them, and production
 * refills it toward ten behind the directed block. A
 * steer to a block holding stories is spent by that
 * block's feed at the next junction; a steer to an
 * empty block stands unspent (3.8's §2.5 law, carried
 * whole) while the blocks at hand feed on. The
 * rotation resumes FROM the directed block: the anchor
 * stays at the set-down batch's topic, and the feed
 * scan reads on from there once the directed batch
 * has played.
 *
 * 6.5 — THE BARE PIPELINE (the 6.5 scope paper
 * §2–§3): the store is out — no snapshot, no restore;
 * the blocks live in memory for the run, and a start
 * is a cold start again. The gap order and the valve
 * are out (above).
 *
 * 6.6 — BEN'S THREE SENTENCES (the 6.6 final scope,
 * SYNC-FM-6.6-FINAL-SCOPE-2026-12-19; Ben's statement,
 * 2026-12-19 20:05): a block holds ten stories; the
 * speaker picks a story from each topic in turn; when
 * a story leaves a block, a new story is written into
 * that block, so there is always something in the
 * block — and anything beyond that which can stand
 * between a block and its replacement story is out.
 * Out under that law: the dry mark and every trace of
 * it (the set, the pass-over, the wipes, the writer
 * loop's all-dry branch), and the service's stale
 * doors that dropped a written story when a steer
 * landed mid-write (PlaybackService). What stands is
 * the machine as drawn: blocks of ten, a buffer of
 * three, production chasing the speaker's turn,
 * refilling each block in the order its stories left.
 *
 * This class is the machine only: keys, queues, counts.
 * It knows nothing of feeds or voices; a key is a
 * strand name out of the registry ("general", "music",
 * any name the listener's topics register). The service
 * sets the rotation from the braid — the registry's
 * switched-on strands, in order — asks productionTarget()
 * whose block to fill next, offers produced segments
 * into that topic's standing block, and takes from the
 * buffer through take(). Segment entries are the
 * buffer's own String[] shape; the take-point logic
 * lives here so the bench drives the shipped machine
 * itself.
 */
public class Blocks {

    /** A block is ten stories (Ben's ruling, the Topic
     *  Plan §4 — the stack of ten is one topic's block). */
    public static final int BLOCK_SIZE = 10;

    /** A feed is three stories (5.0 — the 5.0 scope §1:
     *  a block feeds the buffer three stories at a time,
     *  and the buffer is three deep). */
    public static final int FEED_SIZE = 3;

    /** The rotation: strand names in turn order — the
     *  braid order: every switched-on strand, in the
     *  registry's order. */
    private List<String> rotation = new ArrayList<String>();

    /** Standing blocks by key: segments produced and
     *  waiting in that topic's reservoir. */
    private final Map<String, ArrayDeque<String[]>> standing =
            new HashMap<String, ArrayDeque<String[]>>();

    /** The buffer (5.0): the segments standing by for the
     *  speaker — one batch at a time, three at most, each
     *  carrying the key of the block it was drawn from
     *  (bufferSources, in step). A batch is one topic's
     *  stories, up to three — 6.5 removed the gap
     *  completion and the valve that used to top a short
     *  batch up from other sources. */
    private final ArrayDeque<String[]> buffer =
            new ArrayDeque<String[]>();
    private final ArrayDeque<String> bufferSources =
            new ArrayDeque<String>();

    /** The turn anchor (5.0): the topic whose batch fed
     *  the buffer last — the rotation's scans (the feed,
     *  production's target, the readout's peek) read the
     *  turn order from just after it, as they read it
     *  from after the playing topic while the block was
     *  the playback unit. Null before the first feed. */
    private String turnKey;

    /** The directed key (3.7 — the steer): the topic a
     *  steer named, waiting for the next junction. While
     *  it stands, the feed takes its block first once the
     *  block holds a story, and that feed spends it — a
     *  steer directs the next batch, it does not hold the
     *  stream (a held direction would be a mode, and the
     *  steer is an event). One exception (3.8, the scope
     *  §2.5): while the directed block stands EMPTY the
     *  steer is not spent by other blocks feeding — it
     *  stands until the block's first story lands, and
     *  production re-aims at the directed topic meanwhile
     *  (productionTarget). Null whenever no steer stands. */
    private String directedKey;

    /**
     * Set the rotation. Standing blocks of topics no
     * longer in the rotation are set aside — produced
     * for a braid that has moved on (a box switched off,
     * a topic removed), they are never spoken. The
     * buffer is not touched: a story standing by is
     * never cut, and its batch plays out even when its
     * topic has left the rotation (the playing block's
     * law, carried to the buffer).
     */
    public synchronized void setRotation(List<String> keys) {
        List<String> next = keys == null
                ? new ArrayList<String>() : new ArrayList<String>(keys);
        rotation = next;
        List<String> drop = new ArrayList<String>();
        for (String k : standing.keySet()) {
            if (!rotation.contains(k)) {
                drop.add(k);
            }
        }
        for (String k : drop) {
            standing.remove(k);
        }
        if (directedKey != null && !rotation.contains(directedKey)) {
            directedKey = null;
        }
    }

    /** The rotation as set, in turn order. */
    public synchronized List<String> rotation() {
        return new ArrayList<String>(rotation);
    }

    /** The topic whose batch stands in the buffer — or,
     *  between batches, the topic that fed last (the
     *  anchor keeps naming the finished topic, as the
     *  playing key did). Null before the first feed. */
    public synchronized String playingKey() {
        if (!buffer.isEmpty()) {
            String src = bufferSources.peek();
            if (src != null) {
                return src;
            }
        }
        return turnKey;
    }

    /** The turn anchor: the topic whose batch fed last. */
    public synchronized String turnKey() {
        return turnKey;
    }

    /** How many segments stand in a topic's block. */
    public synchronized int standingSize(String key) {
        ArrayDeque<String[]> q = standing.get(key);
        return q == null ? 0 : q.size();
    }

    /** A topic's standing block stands at ten: full. */
    public synchronized boolean isFull(String key) {
        return standingSize(key) >= BLOCK_SIZE;
    }

    /** How many segments stand in the buffer. */
    public synchronized int bufferSize() {
        return buffer.size();
    }

    /** The buffer stands empty — no story on standby. */
    public synchronized boolean bufferEmpty() {
        return buffer.isEmpty();
    }

    /** Segments held anywhere: the buffer plus every
     *  standing block. */
    public synchronized int totalSegments() {
        int n = buffer.size();
        for (ArrayDeque<String[]> q : standing.values()) {
            n += q.size();
        }
        return n;
    }

    /** Nothing held anywhere. */
    public synchronized boolean isEmpty() {
        return totalSegments() == 0;
    }

    /**
     * Offer a produced segment into a topic's standing
     * block — to its BOTTOM (5.0): production writes to
     * the bottom of the block as the top drains. False
     * when the topic is not in the rotation (its block
     * was set aside — the segment is dropped, as a stale
     * write always has been) or the block already stands
     * at ten (production's target moves on; an eleventh
     * segment is never held — the cap is law on every
     * path, 3.8 scope §2.2: the ordinary fill and the
     * interrupted-block refill alike).
     */
    public synchronized boolean offer(String key, String[] seg) {
        if (key == null || seg == null || !rotation.contains(key)) {
            return false;
        }
        ArrayDeque<String[]> q = standing.get(key);
        if (q == null) {
            q = new ArrayDeque<String[]>();
            standing.put(key, q);
        }
        if (q.size() >= BLOCK_SIZE) {
            return false;
        }
        q.add(seg);
        return true;
    }

    /**
     * Whose block production fills next. Production
     * constantly adds (Ben's words) until every block in
     * the rotation stands at ten — nearest turn first:
     * the scan runs in turn order from just after the
     * topic whose batch fed last, wrapping all the way
     * round, and the first unfilled block it meets is
     * the target. The next block is therefore always
     * secured before anything further out is filled —
     * production stays ahead of the speaker — a topic
     * whose batch just fed is refilled once the nearer
     * turns stand full ("then switches, then they
     * refill"), and the feeding topic's own block is
     * scanned last, so a block set down by a steer
     * refills behind the directed block rather than
     * ahead of it. Production chases the speaker's turn:
     * each block is refilled in the order its stories
     * left (6.6 — the 6.6 final scope §2.3: when a story
     * leaves a block, a new story is written into that
     * block). Null only when every block in the rotation
     * stands full. A feeding key that has left the
     * rotation (its box switched off, the topic removed)
     * counts as no anchor: the scan starts at the
     * rotation's head.
     *
     * One aim stands ahead of the scan (3.8, the scope
     * §2.5): while a steer to an EMPTY block stands
     * unspent, the directed topic is the target — the
     * directed block feeds at the first story it holds,
     * so its first story is what production owes before
     * anything else.
     */
    public synchronized String productionTarget() {
        return productionTarget(null);
    }

    /**
     * The same scan, walking the writer loop's round
     * (6.6): blocks named in {@code tried} — the blocks
     * the loop has already attempted in its current
     * round — are passed over, so one round attempts
     * each block production owes exactly once, in the
     * scan's order, and the round is over when this
     * returns null with blocks still standing short.
     * The round is the loop's own work list, held in
     * the loop and nowhere else: the machine keeps no
     * record of a fruitless cycle (the dry mark that
     * used to hold it is out, §2.4 of the 6.6 final
     * scope), and a block the round passes over is
     * heard again at the head of the very next round —
     * first, if it is the block the speaker just took
     * from. The directed aim yields to the round like
     * any other target: a directed block already tried
     * this round is not re-aimed at until the next.
     */
    public synchronized String productionTarget(Set<String> tried) {
        if (rotation.isEmpty()) {
            return null;
        }
        if (directedKey != null && rotation.contains(directedKey)
                && standingSize(directedKey) == 0
                && (tried == null || !tried.contains(directedKey))) {
            return directedKey;
        }
        int ti = turnKey == null ? -1 : rotation.indexOf(turnKey);
        int start = ti < 0 ? 0 : ti + 1;
        for (int i = 0; i < rotation.size(); i++) {
            String k = rotation.get((start + i) % rotation.size());
            if (isFull(k)) {
                continue;
            }
            if (tried != null && tried.contains(k)) {
                continue;
            }
            return k;
        }
        return null;
    }

    /** The first topic in turn order after the anchor
     *  whose block holds a story — the feed's scan, and
     *  the readout's between batches. Null when every
     *  block in the rotation stands empty. */
    private String nextFeeder() {
        if (rotation.isEmpty()) {
            return null;
        }
        int ti = turnKey == null ? -1 : rotation.indexOf(turnKey);
        int start = ti < 0 ? 0 : ti + 1;
        for (int i = 0; i < rotation.size(); i++) {
            String k = rotation.get((start + i) % rotation.size());
            if (standingSize(k) > 0) {
                return k;
            }
        }
        return null;
    }

    /**
     * Whose block would feed the buffer next (5.0): the
     * directed topic's, while a steer stands over a
     * block holding stories; otherwise the feed scan's
     * next feeder. Null when every block stands empty.
     */
    public synchronized String feedKey() {
        if (directedKey != null && standingSize(directedKey) > 0) {
            return directedKey;
        }
        return nextFeeder();
    }

    /** Move up to max segments from a block's top into
     *  the buffer, each tagged with its source. Returns
     *  how many moved. */
    private int moveToBuffer(String key, int max) {
        if (key == null || max <= 0) {
            return 0;
        }
        ArrayDeque<String[]> q = standing.get(key);
        if (q == null) {
            return 0;
        }
        int moved = 0;
        while (moved < max && !q.isEmpty()) {
            buffer.add(q.poll());
            bufferSources.add(key);
            moved++;
        }
        return moved;
    }

    /**
     * Feed the buffer (5.0 — the scope §1; 6.5 — the
     * bare pipeline): three stories from the top of the
     * in-turn block. The feeder is the directed topic's
     * block while a steer stands over a block holding
     * stories (that feed spends the steer); otherwise
     * the first block holding stories in turn order
     * after the last feeder — an EMPTY block is passed
     * over, there is nothing to feed, and its topic
     * rejoins the order at its first story. The feeder
     * becomes the turn anchor. Feeding an
     * already-standing buffer moves nothing: a batch
     * plays its three — or what its block held, if
     * fewer (6.5: nothing completes a short batch; the
     * gap order and the valve are out, and a short batch
     * plays short exactly as a block played unfilled in
     * 3.8) — before the next feed. Returns how many
     * segments the buffer holds for the batch.
     */
    public synchronized int feedBatch() {
        if (!buffer.isEmpty()) {
            return buffer.size();
        }
        if (rotation.isEmpty()) {
            return 0;
        }
        String feeder = null;
        if (directedKey != null && standingSize(directedKey) > 0) {
            feeder = directedKey;
            directedKey = null;
        } else {
            feeder = nextFeeder();
        }
        int moved = 0;
        if (feeder != null) {
            moved = moveToBuffer(feeder, FEED_SIZE);
            turnKey = feeder;
        }
        return moved;
    }

    /**
     * Steer the stream to a topic (3.7 — the One-Stream
     * Outline §2; the 3.7 scope §2.3–2.4): the listener
     * tapped the topic's button. The stream re-anchors
     * at the directed topic: the buffer — the playing
     * block, in 5.0's terms — is set down where it
     * stands (the story being told is the service's to
     * finish; this machine is only ever read between
     * stories), and each unplayed segment goes back to
     * the HEAD of its own topic's standing block, in its
     * order, ahead of anything produced since. Production
     * then refills those blocks toward ten with fresh
     * stories (productionTarget scans them in their
     * turns, behind the directed block); in the common
     * run a set-down block stands full again long before
     * its turn, so to the listener it is a brand new
     * block (Ben's worked example, 2026-12-18 18:20:
     * steer away during the third of ten — seven remain,
     * the writers add three fresh, the block returns as
     * ten). The next feed takes the directed topic's
     * block — once it holds a story; a steer to an empty
     * block stands unspent until then (feedBatch,
     * productionTarget) — and the rotation resumes FROM
     * there: the anchor stays at the set-down batch's
     * topic, and the scans read on from it once the
     * directed batch has played.
     *
     * Steering to the topic whose batch stands in the
     * buffer is a no-op — the stream is already there. A
     * topic not in the rotation (its box is off, or it
     * was removed) cannot be steered to: false, and
     * nothing moves. Segments in the buffer whose topic
     * has itself left the rotation are set aside with
     * their standing block, as setRotation already rules
     * for that case.
     */
    public synchronized boolean steerTo(String key) {
        if (key == null || !rotation.contains(key)) {
            return false;
        }
        if (!buffer.isEmpty() && key.equals(bufferSources.peek())) {
            return true; // already there: the stream stands
        }
        if (!buffer.isEmpty()) {
            // set the buffer down: each unplayed segment
            // returns to the head of its own topic's
            // standing block, in its order, ahead of
            // anything produced since
            Map<String, ArrayDeque<String[]>> back =
                    new HashMap<String, ArrayDeque<String[]>>();
            List<String> order = new ArrayList<String>();
            while (!buffer.isEmpty()) {
                String[] seg = buffer.poll();
                String src = bufferSources.poll();
                if (src == null || !rotation.contains(src)) {
                    continue; // set aside with its block
                }
                ArrayDeque<String[]> g = back.get(src);
                if (g == null) {
                    g = new ArrayDeque<String[]>();
                    back.put(src, g);
                    order.add(src);
                }
                g.add(seg);
            }
            for (String src : order) {
                ArrayDeque<String[]> g = back.get(src);
                ArrayDeque<String[]> q = standing.get(src);
                if (q != null) {
                    g.addAll(q);
                }
                standing.put(src, g);
            }
        }
        // the anchor stays where it stands — the set-down
        // batch's topic, or the last topic that fed: the
        // scans read the rotation from there, and
        // production's refill order falls out of it. The
        // direction itself is carried by directedKey,
        // which the feed reads first (feedBatch).
        directedKey = key;
        return true;
    }

    /**
     * The key of the batch the speaker is taking from —
     * or, between batches, the key of the block the feed
     * would draw on next, in the feed's own order (5.0:
     * the directed block while a steer stands over a
     * block holding stories; otherwise the next feeder).
     * Null when every block stands empty. The face's
     * now-playing readout reads the stream through this
     * (3.7): which topic's batch is playing is a fact of
     * the machine, and the service publishes it from
     * here.
     */
    public synchronized String peekKey() {
        if (!buffer.isEmpty()) {
            String src = bufferSources.peek();
            if (src != null) {
                return src;
            }
        }
        return feedKey();
    }

    /**
     * Take the next segment for the speaker. Every entry
     * is the stream's own (3.7): the take polls the
     * buffer's head and records its leave on the latch —
     * there is no older aim whose entries could be set
     * aside, the lean having been removed whole. When
     * the buffer drains, the next block in turn order
     * feeds its three and the take continues there; when
     * every block stands empty, the take is dry: null.
     */
    public synchronized String[] take(ProductionTrigger trig) {
        if (buffer.isEmpty()) {
            // the buffer has drained: the next block in
            // turn order feeds its three. turnKey keeps
            // naming the topic that fed last until a new
            // feed lands: the feed's scan, production's
            // target and the readout all read the rotation
            // from the same place
            if (feedBatch() == 0) {
                return null;
            }
        }
        String[] seg = PlaybackService.takeCurrent(buffer, trig);
        if (seg != null) {
            bufferSources.poll();
        }
        return seg;
    }

    /** Stop's clean slate: every block and the buffer
     *  set aside, and the machine stands as it did
     *  before the first start. */
    public synchronized void clear() {
        standing.clear();
        buffer.clear();
        bufferSources.clear();
        turnKey = null;
        directedKey = null;
    }
}
