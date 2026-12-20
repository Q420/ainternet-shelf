package ca.mrnight.syncfm;

/**
 * The one shared surface between the face and the service
 * (THE REBUILD PLAN, 2026-12-16, R1). A small plain holder:
 * fields, the topic stop labels, and the command action strings —
 * nothing else. The service publishes its state here; the face
 * reads it and sends intent commands. This class names no other
 * app class, and no other app class is named by it, so loading
 * the face never loads the engine room.
 *
 * Written once, per the plan; never extended casually.
 *
 * 3.7 (the One-Stream Outline): the dial is gone. There is
 * no dial position and no lean to mirror — SYNC is the
 * radio itself, not a stop on it. In their place the
 * service publishes playingTopic: the name of the topic
 * whose block is playing (or next to play), read off the
 * block machine itself. TOPIC_STOPS carries the three
 * built-in stops' labels — the row holds topics only now.
 * ACTION_DIAL keeps its name and its string: it is the
 * command the face has always sent, and in 3.7 it carries
 * a steer (the tapped topic's name in its "topic" extra).
 *
 * 5.0: TOPIC_STOPS carries the ONE built-in stop's label —
 * general news. The hard-coded ai / science / space stops
 * are gone from the row; every other stop on it is a
 * listener's topic out of the shelf file.
 */
public class StationState {

    public static final String[] TOPIC_STOPS = {"GENERAL NEWS"};

    public static final String ACTION_TOGGLE = "ca.mrnight.syncfm9.TOGGLE";
    public static final String ACTION_STOP = "ca.mrnight.syncfm9.STOP";
    public static final String ACTION_SKIP = "ca.mrnight.syncfm9.SKIP";
    public static final String ACTION_DIAL = "ca.mrnight.syncfm9.DIAL";

    public static volatile boolean running;
    public static volatile boolean playing;
    public static volatile String status = "OFF AIR";
    public static volatile String voiceLine = "";
    public static volatile String headline = "";
    // The topic whose block is playing, or next to play
    // (3.7): a strand name out of the registry — a
    // built-in's key or a listener topic's own name — or
    // "" while nothing stands ready (the stream is
    // gathering; the face reads the full mix). Published
    // by the service from the block machine's peek, so
    // the readout is a fact of the machine, never a
    // memory of the last tap.
    public static volatile String playingTopic = "";
    // The host voice's live output level, [0,1] (2.4, Item B):
    // mirrored by the service beside its own level hook so the
    // face can read it without naming the service class (R1).
    // The HOST'S VOICE only — 0 in silence, in pause, under the
    // hold music, and on the device-TTS fallback.
    public static volatile float voiceLevel = 0f;

    public static void reset() {
        running = false;
        playing = false;
        status = "OFF AIR";
        voiceLine = "";
        headline = "";
        playingTopic = "";
        voiceLevel = 0f;
    }
}
