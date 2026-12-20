package ca.mrnight.syncfm;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.Service;
import android.content.BroadcastReceiver;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.IntentFilter;
import android.content.SharedPreferences;
import android.media.AudioAttributes;
import android.media.AudioFocusRequest;
import android.media.AudioManager;
import android.media.MediaMetadata;
import android.media.session.MediaSession;
import android.media.session.PlaybackState;
import android.os.Handler;
import android.os.IBinder;
import android.os.Looper;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;

import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.ArrayBlockingQueue;

/**
 * The live station's engine room (THE REBUILD PLAN, S2): playback,
 * the writer and speaker threads, and the text buffer — nothing
 * else lives here. Gathering is the Scout's, judgement the
 * Producer's, writing the Writer's, the voice the PhononVoice's.
 *
 * The face never names this class (R1). Everything the face may
 * see is published into StationState; commands arrive as intents
 * carrying StationState's action strings (ACTION_DIAL carries
 * the string extra "topic" — the name of the topic whose
 * button was tapped: a steer, 3.7). The MediaSession is internal to
 * this class and created lazily at engine start (R6). The
 * doorway creates nothing rich (R3): the Producer, the session
 * and the voice engine are each pulled in at first real use and
 * latch to the simpler behaviour on failure.
 */
public class PlaybackService extends Service {

    /** The spoken label for the stream itself when no one
     *  strand is being named; a strand's own label rides on
     *  its registration (3.5 — the Scout's registry carries
     *  it: a built-in's standing label, a listener's topic
     *  its own name). */
    private static final String HOME_LABEL = "the full mix";

    private static final String CHANNEL_ID = "night_service_playback";
    private static final int NOTIFICATION_ID = 1;
    private static final String BRIDGE_LINE =
            "You're listening to sync fm. We're gathering the latest for you now.";

    // ---- internal state; the face reads the StationState mirrors
    private static volatile boolean running = false;
    private static volatile boolean speaking = false;
    private static volatile String status = "OFF AIR";
    private static volatile String nowTitle = "";
    private static volatile String voiceNote = "DEVICE VOICE";
    /** The steer (3.7 — the One-Stream Outline §2; the 3.7
     *  scope §2.3): the name of the topic whose button was
     *  tapped, waiting for the rotation refresh to land it,
     *  or "" when no steer stands. A steer is an EVENT at a
     *  story junction, not a mode: applySteer records the
     *  name, the next refreshRotation lands it on the block
     *  machine (Blocks.steerTo — the rotation re-anchors at
     *  the directed topic) and clears it, and nothing about
     *  the stream's aim persists past that landing. The
     *  name is persisted across restarts as the last steer
     *  the listener asked for, and is re-landed at engine
     *  start; a name that has left the registry is simply
     *  dropped. Static: it belongs to the stream. */
    private static volatile String steerTarget = "";
    /** The custom topic table, refreshed from the shelf at
     *  engine start and read fresh by every cycle through
     *  Topics.load's stamp cache — an edit in the drawer
     *  lands on the next cycle, no reinstall, no restart.
     *  Each fresh load is stood in the Scout's registry
     *  (Topics.syncRegistry), so the topics resolve exactly
     *  as the built-in strands do: by name, in the one
     *  registry (3.5). */
    private List<Topics.Topic> customTopics = new ArrayList<Topics.Topic>();

    private volatile int controlSeq = 0;
    /** The render stamp (3.7): bumped on every steer. The
     *  downloaded-voice path renders one segment ahead into a
     *  one-slot queue, and a segment rendered before a
     *  steer belongs to the block the steer set down — the
     *  stamp is how the player knows it: an audio item
     *  whose stamp is not the stream's is set aside
     *  unheard. The stamp guards the audio slot only: no
     *  block entry carries it and no take judges by it —
     *  it is not the lean epoch, which 3.7 removed whole;
     *  it exists because rendered audio, unlike text,
     *  cannot be re-read at the junction. Static: it
     *  belongs to the stream. */
    private static volatile int steerStamp = 0;
    /** The engine epoch (3.0, Item 4 — the stop/play fix):
     *  every production, generation and playback loop
     *  carries the epoch of the run that started it;
     *  shutdown advances the epoch, and a stale loop exits
     *  at its next check and cannot produce. Package-
     *  visible so the epoch bench drives the shipped
     *  counter itself. 6.5 (the bare pipeline): the
     *  epoch is the one residue of the machinery cut
     *  around it — it stays because a thread CAN outlive
     *  a run (the bounded joins are shorter than a
     *  gather's network timeouts; the 6.5 build report
     *  carries the arithmetic), and it is now the only
     *  thing that sentences such a survivor. Its role
     *  is narrowed to that, and nothing else. */
    static final EngineEpoch ENGINE_EPOCH = new EngineEpoch();

    private TextToSpeech tts;
    private volatile boolean ttsReady = false;
    private volatile boolean uttering = false;
    private long emptySince = 0;
    private boolean bridgeSpoken = false;
    private int uttN = 0;

    /** The stream's blocks (3.6 — the Topic Plan §4,
     *  restored on the 3.5 base by the Combined Plan;
     *  3.7 — the steer and the refill ride on it):
     *  production fills one topic's block of ten at a time,
     *  one block ahead of the speaker, and the speaker
     *  takes from the playing block. Blocks.java carries
     *  the machine. Static, like the buffer it replaces:
     *  the blocks belong to the stream, not to one service
     *  instance.
     *  5.0 — buffer-first feeding (the 5.0 scope): the
     *  blocks stand as reservoirs and feed the machine's
     *  buffer three stories at a time; the speaker takes
     *  from the buffer. 6.5 (the bare pipeline): the
     *  tending is gone — no top-up, no gap completion,
     *  no fifty-back valve. A batch plays at what its
     *  block holds; the next block feeds at the drain. */
    private static final Blocks blocks = new Blocks();
    /** The carried pile (5.1 — the power audit §7
     *  item 3): the last gather's untaken candidates,
     *  kept under their target topic's name so a block's
     *  fill walks what is already in the phone's hand
     *  instead of re-gathering per story. PileCarry
     *  carries the container; produceOne walks it. */
    private final PileCarry carry = new PileCarry();
    private Producer producer;
    private boolean producerFailed;
    private int segCount = 0;
    private boolean openingPending = true;
    /** The leave latch: a story leaving the buffer for
     *  the speaker records a leave (the take's record,
     *  through takeCurrent), and the latch's monitor
     *  carries the station's change signal (3.0, Item 5)
     *  for the voice loops that wait on events — speech
     *  pausing or resuming, a story produced. 6.5 (the
     *  bare pipeline): the writer loop no longer waits
     *  on this latch — the latch as a production gate is
     *  out, and the writer polls on a plain timer. What
     *  stands here is the change signal and the take's
     *  record, which the speaker's side still lives by.
     *  Static, like the blocks it serves: a leave must
     *  not be lost when a service instance is replaced. */
    private static final ProductionTrigger trigger = new ProductionTrigger();
    /** The writer loop's plain timer (6.5 — the bare
     *  pipeline): the only wait the production loop has.
     *  When there is nothing to produce — every block
     *  full, or every unfilled block marked for this
     *  cycle — the loop sleeps this long and looks
     *  again. No latch, no signal: a loop that polls
     *  cannot be locked out by an event nobody sends.
     *  Ten seconds is the station's standing human
     *  cadence for retrying a dead lane (produceOne's
     *  Writer wait), carried here. */
    private static final long WRITER_POLL_MS = 10000L;
    /** Consecutive AudioTrack.write errors that abandon
     *  the item being played (5.1 — the power audit §7
     *  item 8's guard, in playItem). */
    private static final int WRITE_ERROR_LIMIT = 3;
    /** The host voice's current output level (2.4, Item A
     *  point 5): the RMS of the voice audio most recently
     *  written to the voice player's track, published per
     *  written chunk by playItem; 0 while silent, paused, or
     *  on hold music (the music player never touches it).
     *  Read through currentVoiceLevel(); a single volatile
     *  float, no allocation anywhere on the path. */
    private static volatile float voiceLevel = 0f;
    /** The subject label of the last segment offered to the
     *  buffer (2.3, Item E): the Writer is told it and the new
     *  segment's own, so a change of subject is signed in at the
     *  incoming segment's head. Null until the first segment. */
    private String lastSegLabel = null;
    private Writer writer;
    private Thread writerThread;
    private String laneSig = "";
    private long lastLaneCheck = 0;
    private String lastProgrammeName = "";

    // ---- Phonon voice (behind the same switch; device TTS is fallback)
    private static class AudioItem {
        final float[] samples;
        final int sampleRate;
        final String title;
        /** The render stamp of the moment the segment's
         *  text was taken (3.7): the player sets aside
         *  anything rendered before the last steer,
         *  unheard — it belongs to the block the steer
         *  set down. */
        final int stamp;

        AudioItem(float[] samples, int sampleRate, String title, int stamp) {
            this.samples = samples;
            this.sampleRate = sampleRate;
            this.title = title;
            this.stamp = stamp;
        }
    }

    private static final Object ENGINE_LOCK = new Object();
    private static PhononVoice sharedEngine;
    private volatile boolean phononMode = false;
    private volatile boolean phononActive = false;
    /** True while the Phonon player is sounding a segment — the
     *  hold music reads it: no music under the voice. */
    private volatile boolean phononPlaying = false;
    private final ArrayBlockingQueue<AudioItem> audioSlot =
            new ArrayBlockingQueue<AudioItem>(1);
    private volatile int cutSeq = 0;
    private Thread genThread;
    private Thread playThread;

    private AudioManager audioManager;
    private AudioFocusRequest focusRequest;
    private MediaSession mediaSession;
    private boolean resumeOnGain = false;
    private boolean noisyRegistered = false;
    private final Handler mainHandler = new Handler(Looper.getMainLooper());

    private final BroadcastReceiver noisyReceiver = new BroadcastReceiver() {
        @Override
        public void onReceive(Context context, Intent intent) {
            if (AudioManager.ACTION_AUDIO_BECOMING_NOISY.equals(intent.getAction())) {
                pauseSpeech(false);
            }
        }
    };

    private final AudioManager.OnAudioFocusChangeListener focusListener =
            new AudioManager.OnAudioFocusChangeListener() {
                @Override
                public void onAudioFocusChange(int focusChange) {
                    switch (focusChange) {
                        case AudioManager.AUDIOFOCUS_LOSS:
                            resumeOnGain = false;
                            pauseSpeech(false);
                            abandonFocus();
                            break;
                        case AudioManager.AUDIOFOCUS_LOSS_TRANSIENT:
                        case AudioManager.AUDIOFOCUS_LOSS_TRANSIENT_CAN_DUCK:
                            if (speaking) {
                                pauseSpeech(true);
                            }
                            break;
                        case AudioManager.AUDIOFOCUS_GAIN:
                            if (resumeOnGain && running && !speaking) {
                                resumeOnGain = false;
                                resumeSpeech();
                            }
                            break;
                        default:
                            break;
                    }
                }
            };

    // ------------------------------------------------------------ state out

    /** Mirror the internal state into StationState for the face. */
    private static void publish() {
        StationState.running = running;
        StationState.playing = speaking;
        StationState.status = status;
        StationState.voiceLine = voiceNote;
        StationState.headline = nowTitle;
        StationState.playingTopic = currentTopicName();
    }

    /**
     * The name of the topic whose block is playing — or,
     * between blocks, whose block plays next (3.7): the
     * block machine's own account of the stream, read
     * through its peek (Blocks.peekKey), so the face's
     * readout names a fact of the machine rather than a
     * memory of the last tap. "" when nothing stands
     * ready: the stream is gathering, and the readout
     * says the full mix.
     */
    private static String currentTopicName() {
        String key = blocks.peekKey();
        return key == null ? "" : key;
    }

    private static void setStatus(String s) {
        status = s;
        StationState.status = s;
    }

    private static void setTitle(String t) {
        nowTitle = t;
        StationState.headline = t;
    }

    private static void setVoice(String v) {
        voiceNote = v;
        StationState.voiceLine = v;
    }

    // ------------------------------------------------------------ doorway

    @Override
    public void onCreate() {
        super.onCreate();
        audioManager = (AudioManager) getSystemService(Context.AUDIO_SERVICE);
        NotificationManager nm =
                (NotificationManager) getSystemService(Context.NOTIFICATION_SERVICE);
        if (nm != null) {
            nm.createNotificationChannel(new NotificationChannel(
                    CHANNEL_ID, "Playback", NotificationManager.IMPORTANCE_LOW));
        }
        publish();
    }

    // ------------------------------------------------------------ pull-ins
    // Wake lean, pull rich (Ben, 2026-12-16): each rich piece is
    // pulled in at its first real use, guarded, so a failure costs
    // a feature, never the station.

    private Producer producerOrNull() {
        if (producer != null || producerFailed) {
            return producer;
        }
        try {
            producer = new Producer(this);
        } catch (Throwable t) {
            producerFailed = true;
        }
        return producer;
    }

    private void ensureSession() {
        if (mediaSession != null) {
            return;
        }
        try {
            MediaSession s = new MediaSession(this, "syncfm");
            s.setCallback(new MediaSession.Callback() {
                @Override
                public void onPlay() {
                    if (!running) {
                        startEngine();
                    } else if (!speaking) {
                        resumeSpeech();
                    }
                }

                @Override
                public void onPause() {
                    if (running && speaking) {
                        pauseSpeech(false);
                    }
                }

                @Override
                public void onStop() {
                    endStream();
                }

                @Override
                public void onSkipToNext() {
                    if (running) {
                        skipSegment();
                    }
                }
            });
            mediaSession = s;
        } catch (Throwable ignored) {}
    }

    /**
     * A stop, whole (6.5 — the bare pipeline): the
     * stream shuts down and the service stops with it.
     * Off means off — nothing follows a stop. Through
     * 6.4 a fill run followed a stop and topped the
     * stock up behind the silence; the fill is out
     * (§3 of the 6.5 paper), and the next press of play
     * is a cold start, as every start was before 5.3.
     */
    private void endStream() {
        shutdownEngine();
        stopForeground(true);
        stopSelf();
    }

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {
        String action = intent == null ? null : intent.getAction();
        if (StationState.ACTION_STOP.equals(action)) {
            endStream();
            return START_NOT_STICKY;
        }
        if (StationState.ACTION_DIAL.equals(action)) {
            if (running) {
                // a steer rides this command with the tapped
                // topic's name attached (3.7): the name is
                // the topic's identity, for a built-in and a
                // listener's topic alike
                applySteer(intent.getStringExtra("topic"));
            }
            return START_NOT_STICKY;
        }
        if (StationState.ACTION_SKIP.equals(action)) {
            if (running) {
                skipSegment();
            }
            return START_NOT_STICKY;
        }
        if (!running) {
            startEngine();
        } else if (speaking) {
            pauseSpeech(false);
        } else {
            resumeSpeech();
        }
        return START_NOT_STICKY;
    }

    // ------------------------------------------------------------ engine

    /** Bounded join on a previous run's thread (3.0,
     *  Item 4): wait for it to die, but never forever —
     *  a thread stuck in a network read costs the bound,
     *  and the engine epoch covers its survival. */
    private static void joinQuietly(Thread t, long ms) {
        if (t == null || t == Thread.currentThread() || !t.isAlive()) {
            return;
        }
        try {
            t.join(ms);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }

    private void startEngine() {
        if (writerThread != null) {
            writerThread.interrupt();
        }
        // the stop/play fix (3.0, Item 4): before this run
        // declares itself started, the previous run's loops
        // are confirmed dead — bounded joins, so a slow
        // thread costs a moment, never a hang.
        joinQuietly(writerThread, 1200);
        joinQuietly(genThread, 600);
        joinQuietly(playThread, 600);
        writerThread = null;
        genThread = null;
        playThread = null;
        // the epoch advance (3.0's boundary; 6.4's
        // start-boundary fix; kept whole in 6.5 as the
        // paper's §3.7 residue): a start ADVANCES the
        // epoch, as shutdown does, and this run carries
        // the new generation. Through 6.4 the advance
        // also sentenced the stop-left fill; the fill is
        // gone, and what it sentences now is any thread
        // of a previous run that outlived its bounded
        // join — a writer caught mid-gather above all,
        // whose fetch timeouts run longer than the join:
        // it exits at its next epoch check, and its
        // in-flight cycle drops at produceOne's stale
        // door. A start is a fresh start by construction,
        // not by the joins' success — stop → play is
        // mechanically a first start.
        final int myEpoch = ENGINE_EPOCH.advance();
        running = true;
        speaking = true;
        lastSegLabel = null;
        // 6.5 (the bare pipeline): a start is a cold
        // start again — the slate is cleared and
        // production fills from the rotation's head. The
        // 5.3 store that loaded written stock back is
        // out with the fill it belonged to; the told
        // register is the station's only memory across
        // a stop, as it was before 5.3.
        blocks.clear();
        carry.clear();
        // the opening — the switch-on greeting segment —
        // belongs to the run that first writes into an
        // empty station, and every start is that run
        // again: its first fresh write is the greeting,
        // because a greeting belongs at switch-on and
        // never between segments.
        openingPending = true;
        setStatus("GATHERING");
        setTitle("");
        ensureSession();
        if (mediaSession != null) {
            mediaSession.setActive(true);
        }
        publishSessionState();
        startForeground(NOTIFICATION_ID, buildNotification());
        requestFocus();
        registerNoisy();
        // the last steer persists by name (3.7): the name
        // is read back and stood against the registry, the
        // shelf's table synced into it here at engine start
        // (3.5); the first rotation refresh lands it, so a
        // station that was steered to music wakes reaching
        // for music's block first. A name that is not
        // registered is dropped — the stream simply starts
        // at the rotation's head.
        // 5.0: Ben's ten topics ride in as a default seed
        // through the custom-topic path (his correction,
        // 2026-12-19: "Add my topics back — add custom,
        // not hard coded") — seeded into topics.txt BEFORE
        // the first sync reads the file, so they register
        // as ordinary custom topics from the first cycle.
        // Names already standing in the file are untouched:
        // no duplicate, no rewrite.
        Topics.seedDefaults(this);
        syncTopics();
        steerTarget = getSharedPreferences("station", MODE_PRIVATE)
                .getString("steer", "");
        if (steerTarget == null) {
            steerTarget = "";
        }
        if (!steerTarget.isEmpty()
                && Scout.strand(steerTarget) == null) {
            steerTarget = "";
            persistSteer();
        }
        String[] lk = LaneKeys.load(this);
        laneSig = LaneKeys.signature(lk);
        writer = new Writer(lk[0], lk[1], lk[2]);
        // the listener file (list item 8): read at engine start,
        // passed to the Writer as a labelled passage
        String listenerPrefs = Prefs.readPreferences(this);
        if (listenerPrefs != null) {
            writer.setPreferences(listenerPrefs);
        }
        SharedPreferences vp = getSharedPreferences("voice", MODE_PRIVATE);
        // the engine preference is this package's own:
        // a fresh package starts with empty preferences,
        // so no retired engine name can be stored here
        phononMode = "phonon".equals(vp.getString("engine", "device"));
        phononActive = false;
        if (phononMode) {
            // 6.4 (Amendment 2): the essentials ride in
            // this build — at first start they are
            // adopted from the payload, no download
            // attempted; the readiness check below reads
            // the folder as it stands
            PhononVoice.ensureFromAssets(this);
        }
        if (phononMode && PhononVoice.isModelReady(this)) {
            phononActive = true;
            setVoice("PHONON \u2014 LOADING");
            startPhononThreads(myEpoch);
        } else {
            setVoice(phononMode
                    ? "DEVICE VOICE \u2014 PHONON NOT READY" : "DEVICE VOICE");
        }
        if (tts == null) {
            tts = new TextToSpeech(getApplicationContext(), new TextToSpeech.OnInitListener() {
                @Override
                public void onInit(int code) {
                    if (code == TextToSpeech.SUCCESS) {
                        ttsReady = true;
                        try {
                            tts.setSpeechRate(0.97f);
                            tts.setOnUtteranceProgressListener(new UtteranceProgressListener() {
                                @Override
                                public void onStart(String id) {
                                    // nothing to order here (2.6):
                                    // this segment's leave from the
                                    // buffer, back in pump(), already
                                    // ordered the next cycle
                                }

                                @Override
                                public void onDone(String id) {
                                    uttering = false;
                                    pump();
                                }

                                @Override
                                public void onError(String id) {
                                    uttering = false;
                                    pump();
                                }
                            });
                        } catch (Exception ignored) {}
                        pump();
                    } else {
                        setStatus("VOICE UNAVAILABLE");
                        updateNotification();
                    }
                }
            });
        }
        writerThread = new Thread(new Runnable() {
            @Override
            public void run() {
                writerLoop(myEpoch);
            }
        }, "syncfm-writer");
        writerThread.start();
        // the hold music's clock (3.0, Item 5): the ticker
        // is armed, not posted to run for the engine's whole
        // life — it works only while the music is sounding
        // or fading, and parks in the steady states; its
        // player is built lazily at the first working moment
        musicTickArmed = false;
        armMusicTick();
        publish();
        pump();
    }

    private void shutdownEngine() {
        // the epoch moves first (3.0, Item 4): every loop
        // of this run is sentenced at once, deterministically,
        // whether its interrupt lands now or later; the
        // interrupts below remain as the wake-up. 6.5:
        // the epoch is the one residue (the paper's
        // §3.7) — this advance and the start's are its
        // whole remaining work.
        ENGINE_EPOCH.advance();
        running = false;
        speaking = false;
        phononActive = false;
        cutSeq++;
        audioSlot.clear();
        if (genThread != null) {
            genThread.interrupt();
            genThread = null;
        }
        if (playThread != null) {
            playThread.interrupt();
            playThread = null;
        }
        setStatus("OFF AIR");
        setTitle("");
        lastSegLabel = null;
        if (mediaSession != null) {
            mediaSession.setActive(false);
        }
        publishSessionState();
        if (writerThread != null) {
            writerThread.interrupt();
            writerThread = null;
        }
        // 6.5: the slate is cleared in memory, and that
        // is the whole of it — there is no store to save
        // to. A stop throws written stories away again,
        // as it did before 5.3; the book keeps what was
        // told, and the next start gathers fresh.
        blocks.clear();
        carry.clear();
        releaseMusic();
        if (tts != null) {
            try {
                tts.stop();
                tts.shutdown();
            } catch (Exception ignored) {}
            tts = null;
            ttsReady = false;
            uttering = false;
        }
        unregisterNoisy();
        abandonFocus();
        publish();
    }

    private void pauseSpeech(boolean resume) {
        resumeOnGain = resume;
        speaking = false;
        if (tts != null && !phononActive) {
            try {
                tts.stop();
            } catch (Exception ignored) {}
        }
        uttering = false;
        if (running) {
            setStatus("PAUSED");
            updateNotification();
        }
        trigger.signalChange(); // the waiting loops re-check at once (3.0, Item 5)
        publish();
    }

    private void resumeSpeech() {
        speaking = true;
        setStatus(blocks.isEmpty() && !phononActive ? "GATHERING" : "ON AIR");
        updateNotification();
        trigger.signalChange(); // speech resuming is a change the loops wait on
        armMusicTick(); // the music may be wanted again from this moment
        publish();
        pump();
    }

    /**
     * Persist the steer's name — the last topic the
     * listener directed the stream to — in the "station"
     * preferences, so a fresh start re-lands it (3.7).
     * The face writes the same key when it records a
     * steer of its own while the engine is off; the
     * engine start reads it back.
     */
    private void persistSteer() {
        getSharedPreferences("station", MODE_PRIVATE).edit()
                .putString("steer", steerTarget)
                .apply();
    }

    /**
     * The steer (3.7 — the One-Stream Outline §2; the 3.7
     * scope §2.3; Ben's words, 2026-12-18: "Sync is the
     * radio the topics are what feeds sync" / "if I click
     * the button itself then it steers towards music after
     * that current story not after that block" / "it
     * resumes from that new directed block").
     *
     * A tap on a topic's button is an EVENT, not a mode.
     * This call records the directed topic's name and
     * bumps the control sequence and the render stamp;
     * the story currently speaking is untouched — nothing
     * here cuts it, and Ben's older law stands: a turn
     * never cuts a story mid-telling. The landing happens
     * at the next story junction, in the machinery: the
     * writer loop's next rotation refresh (and the first
     * refresh after this call, which the change signal
     * wakes) calls Blocks.steerTo, the playing block is
     * set down with its unplayed stories kept, and the
     * next take promotes the directed topic's block. The
     * rotation then resumes FROM the directed block.
     * Nothing is discarded: the interrupted block keeps
     * its unplayed stories and production refills it
     * toward ten behind the directed block; it returns
     * at whatever it holds (3.8 — blocks play unfilled).
     * A name that is not
     * registered — a topic removed between the face's
     * build and this call — steers nowhere, quietly.
     *
     * The render stamp is this call's one shadow: a
     * segment the voice path rendered before the steer
     * and has not yet played belongs to the set-down
     * block, and the player sets it aside by the stamp.
     * The text path needs no such guard: its takes happen
     * at the junction itself, after the landing.
     */
    private void applySteer(String name) {
        if (name == null) {
            return;
        }
        syncTopics();
        if (Scout.strand(name) == null) {
            return;
        }
        steerTarget = name;
        steerStamp++;
        controlSeq++;
        persistSteer();
        // wake the loops: the writer loop's refresh lands
        // the steer, and the generation loop re-reads the
        // stream it renders for
        trigger.signalChange();
        publish();
        pump();
    }

    /**
     * Take the next segment off a block's queue for the
     * speaker (3.7): the head entry, with its leave
     * recorded on the latch like any departure. Every
     * entry is the stream's own — the lean epoch that
     * once judged entries here was removed whole with
     * the lean, and a block's entries are spoken in
     * their order or not at all. Package-visible, with
     * the queue and the latch passed in, so the bench
     * drives the shipped take itself.
     */
    static String[] takeCurrent(java.util.Deque<String[]> q,
            ProductionTrigger trig) {
        String[] seg = q.poll();
        if (seg == null) {
            return null;
        }
        trig.storyLeft();
        return seg;
    }

    /**
     * Skip: end the story being told and move to the next one.
     * For the voice path the cut signal stops the player mid-segment and
     * the already-generated next segment plays; for the device
     * voice, stopping the utterance lets its listener advance
     * the pump.
     */
    private void skipSegment() {
        cutSeq++;
        if (tts != null && !phononActive) {
            try {
                tts.stop();
            } catch (Exception ignored) {}
            uttering = false;
            mainHandler.postDelayed(new Runnable() {
                @Override
                public void run() {
                    pump();
                }
            }, 250);
        }
    }

    // ------------------------------------------------------------ speaker

    private synchronized void pump() {
        if (phononActive) {
            return;
        }
        if (!speaking || !running || tts == null || !ttsReady || uttering) {
            return;
        }
        String[] seg = takeFromBuffer();
        if (seg == null) {
            if (emptySince == 0) {
                emptySince = System.currentTimeMillis();
            }
            setStatus(writer != null && !writer.hasAnyKey() ? "SETUP NEEDED" : "GATHERING");
            updateNotification();
            mainHandler.postDelayed(new Runnable() {
                @Override
                public void run() {
                    if (emptySince != 0
                            && System.currentTimeMillis() - emptySince > 25000
                            && !bridgeSpoken && speaking && running
                            && tts != null && ttsReady && !uttering) {
                        bridgeSpoken = true;
                        uttering = true;
                        setTitle("");
                        setStatus("ON AIR");
                        tts.speak(BRIDGE_LINE, TextToSpeech.QUEUE_FLUSH, null,
                                "bridge" + (++uttN));
                    } else {
                        pump();
                    }
                }
            }, 1500);
            return;
        }
        emptySince = 0;
        bridgeSpoken = false;
        uttering = true;
        setTitle(seg[1]);
        setStatus("ON AIR");
        updateNotification();
        // the number expander stands here now (6.0): it
        // was built for a voice that garbled digits, and
        // the device voice keeps the behaviour it has
        // always had — its input is expanded exactly as
        // the block used to store it. Phonon, who
        // normalizes herself, never passes through here
        tts.speak(Numbers.expand(seg[0]), TextToSpeech.QUEUE_FLUSH, null, "seg" + (++uttN));
    }

    // ------------------------------------------------------------ phonon

    private void startPhononThreads(final int myEpoch) {
        genThread = new Thread(new Runnable() {
            @Override
            public void run() {
                genLoop(myEpoch);
            }
        }, "syncfm-phonon-gen");
        playThread = new Thread(new Runnable() {
            @Override
            public void run() {
                playLoop(myEpoch);
            }
        }, "syncfm-phonon-play");
        genThread.start();
        playThread.start();
    }

    private void fallBackToDevice(String note) {
        phononActive = false;
        setVoice(note);
        synchronized (ENGINE_LOCK) {
            if (sharedEngine != null) {
                sharedEngine.release();
                sharedEngine = null;
            }
        }
        pump();
    }

    private void genLoop(int myEpoch) {
        PhononVoice engine = null;
        while (running && phononActive && ENGINE_EPOCH.isCurrent(myEpoch)) {
            if (!speaking) {
                // paused: wait on the latch's monitor, woken
                // the moment speech resumes (3.0, Item 5 —
                // this was a 300 ms poll). 5.1 (the power
                // audit §7 item 5): the backstop timeout is
                // gone — the wait is indefinite, and
                // shutdown's interrupt is the exit, as it
                // is for every other loop; the guards are
                // re-read at the loop's head on every wake
                trigger.awaitChange(0);
                continue;
            }
            String[] seg = nextSpeechText();
            if (seg == null) {
                // dry: the next produced story announces
                // itself on the same monitor — produceOne
                // signals as it offers (3.0, Item 5 — this
                // was a 400 ms poll). 5.1: indefinite, like
                // the paused wait above — no timer stands
                // between this loop and the events it
                // actually waits for
                trigger.awaitChange(0);
                continue;
            }
            // the render stamp of the moment this text was
            // taken (3.7): if a steer lands while it renders,
            // the finished audio belongs to the set-down
            // block and the player sets it aside by it
            int stampAtTake = steerStamp;
            // the engine is built once per run and stands
            // (6.0). The text is spoken exactly as the
            // Writer wrote it; the runtime normalizes
            // numbers itself. 6.2: the engine carries the
            // picked 32 — it was built speaking the host
            // pick (Harper the floor), and the voice is
            // applied per segment, immediately below.
            if (engine == null) {
                try {
                    synchronized (ENGINE_LOCK) {
                        if (sharedEngine != null) {
                            sharedEngine.release();
                            sharedEngine = null;
                        }
                        sharedEngine = new PhononVoice(getApplicationContext());
                        engine = sharedEngine;
                    }
                    setVoice("PHONON \u00b7 " + engine.currentVoiceName()
                            .toUpperCase());
                } catch (Throwable t) {
                    fallBackToDevice("PHONON FAILED \u2014 DEVICE VOICE");
                    return;
                }
            }
            // the voice for THIS segment (6.2), applied
            // here — at the render boundary — so a pick
            // lands on the next segment the engine
            // renders, never mid-segment, and a segment
            // already rendered keeps the voice it was
            // rendered in: a bulletin carrying a guest
            // override renders in the guest voice; every
            // other segment in the standing host pick.
            // A voice whose file is not here (a fetch
            // still in flight) leaves the engine in the
            // voice it has — the host carries the
            // segment, and the pick lands on a later
            // segment once the file stands.
            String wantVoice = voiceForSegment(seg);
            if (wantVoice != null
                    && !wantVoice.equals(engine.currentVoiceName())
                    && engine.selectVoice(wantVoice)) {
                setVoice("PHONON \u00b7 " + wantVoice.toUpperCase());
            }
            int seqAtStart = controlSeq;
            try {
                float[] samples = engine.generate(seg[0]);
                if (seqAtStart != controlSeq) {
                    continue; // a steer landed mid-generation: stale audio
                }
                if (!ENGINE_EPOCH.isCurrent(myEpoch)) {
                    return; // this run is over: render nothing more for it
                }
                audioSlot.put(new AudioItem(
                        samples, PhononVoice.SAMPLE_RATE, seg[1], stampAtTake));
            } catch (InterruptedException e) {
                return;
            } catch (Throwable t) {
                fallBackToDevice("PHONON FAILED \u2014 DEVICE VOICE");
                return;
            }
        }
    }

    /** The guest override a fresh bulletin carries
     *  (6.2): the standing guest pick's catalogue id,
     *  or "-1" — the host voice — while the guest
     *  stands at same-as-host (the standing default).
     *  5.3's guestSid, in catalogue terms. */
    private String guestOverride() {
        String guest = PhononVoices.guestPick(this);
        return guest.isEmpty() ? "-1" : guest;
    }

    /** A segment's voice override (6.2): the fourth
     *  element, a guest catalogue id, or "-1" — the
     *  host voice. The slot is 5.3's, retired to a
     *  constant at 6.0 when Phonon carried one voice;
     *  the bulletin carries the guest's id again. */
    private static String segVoiceOverride(String[] seg) {
        if (seg == null || seg.length < 4 || seg[3] == null) {
            return "-1";
        }
        return seg[3];
    }

    /**
     * The catalogue name of the voice a segment
     * renders in (6.2): a bulletin carrying a guest
     * override renders in the guest voice; every
     * other segment in the standing host pick. A
     * voice whose file is not here — a fetch still
     * in flight, a guest picked moments ago — reads
     * as the host pick (and the host pick reads as
     * Harper while HER pick is in flight): the
     * segment is carried, never dropped, and the
     * pick lands on a later segment once the file
     * stands. Null only when nothing can be named —
     * the engine then keeps the voice it has.
     */
    private String voiceForSegment(String[] seg) {
        String override = segVoiceOverride(seg);
        if (!"-1".equals(override)) {
            String guest = PhononVoices.nameOf(override);
            if (guest != null
                    && PhononVoices.present(this, override)) {
                return guest;
            }
        }
        String hostId = PhononVoices.hostPick(this);
        if (PhononVoices.present(this, hostId)) {
            return PhononVoices.nameOf(hostId);
        }
        return PhononFiles.HARPER_NAME;
    }

    /** The next text to speak, with pump()'s dry-spell bridge rule. */
    private String[] nextSpeechText() {
        String[] seg = takeFromBuffer();
        if (seg != null) {
            emptySince = 0;
            bridgeSpoken = false;
            return seg;
        }
        if (emptySince == 0) {
            emptySince = System.currentTimeMillis();
        }
        setStatus("GATHERING");
        if (System.currentTimeMillis() - emptySince > 25000 && !bridgeSpoken) {
            bridgeSpoken = true;
            // the bridge line is made, not taken: filler
            // belongs to the stream as it stands now, and
            // its render carries the stamp of the moment
            // it is taken like any other segment's
            return new String[]{BRIDGE_LINE, "", "", "-1",
                    String.valueOf(steerStamp)};
        }
        return null;
    }

    private void playLoop(int myEpoch) {
        while (running && phononActive && ENGINE_EPOCH.isCurrent(myEpoch)) {
            AudioItem item;
            try {
                // the queue itself is the wait (5.1 — the
                // power audit §7 item 5): through 5.0 this
                // polled the one-slot queue at 500 ms, two
                // wakes a second for as long as nothing
                // sounded. take() blocks until an item
                // lands; shutdown's interrupt is the exit,
                // as it already was for every other loop
                item = audioSlot.take();
            } catch (InterruptedException e) {
                return;
            }
            if (item != null) {
                if (item.stamp != steerStamp) {
                    // rendered before the last steer (3.7):
                    // set aside, never speaks — it belongs
                    // to the block the steer set down. The
                    // item already playing is never cut by a
                    // steer — it left this slot before the
                    // tap, and playItem does not read the
                    // stamp.
                    continue;
                }
                playItem(item, myEpoch);
            }
        }
    }

    private void playItem(AudioItem item, int myEpoch) {
        int myCut = cutSeq;
        phononPlaying = true;
        // no production order here (2.6): this item's text left
        // the buffer in nextSpeechText(), and the leave already
        // ordered the next cycle
        setTitle(item.title);
        setStatus("ON AIR");
        updateNotification();
        android.media.AudioTrack track = null;
        try {
            float[] samples = item.samples;
            short[] pcm = new short[samples.length];
            for (int i = 0; i < samples.length; i++) {
                float v = samples[i];
                if (v > 1f) v = 1f;
                if (v < -1f) v = -1f;
                pcm[i] = (short) (v * 32767);
            }
            int sr = item.sampleRate;
            int minBuf = android.media.AudioTrack.getMinBufferSize(sr,
                    android.media.AudioFormat.CHANNEL_OUT_MONO,
                    android.media.AudioFormat.ENCODING_PCM_16BIT);
            track = new android.media.AudioTrack.Builder()
                    .setAudioAttributes(new AudioAttributes.Builder()
                            .setUsage(AudioAttributes.USAGE_MEDIA)
                            .setContentType(AudioAttributes.CONTENT_TYPE_SPEECH)
                            .build())
                    .setAudioFormat(new android.media.AudioFormat.Builder()
                            .setSampleRate(sr)
                            .setEncoding(android.media.AudioFormat.ENCODING_PCM_16BIT)
                            .setChannelMask(android.media.AudioFormat.CHANNEL_OUT_MONO)
                            .build())
                    .setBufferSizeInBytes(Math.max(minBuf, sr * 2))
                    .setTransferMode(android.media.AudioTrack.MODE_STREAM)
                    .build();
            track.play();
            int off = 0;
            // the write-error guard (5.1 — the power audit
            // §7 item 8): a write that returns an error is
            // counted, and WRITE_ERROR_LIMIT in a row
            // abandons the item. Through 5.0 an erroring
            // track was retried every 60 ms without
            // advancing for the item's whole length — a
            // latent spin on a broken track (the audit's
            // §1 names it a guard, not a finding: no
            // evidence it ever fired). A full buffer is
            // not an error: a zero return is the standing
            // backpressure and still just waits, uncounted.
            int writeErrors = 0;
            boolean trackFailed = false;
            while (off < pcm.length && running && phononActive && cutSeq == myCut
                    && ENGINE_EPOCH.isCurrent(myEpoch)) {
                if (!speaking) {
                    publishLevel(0f); // paused: nothing is sounding
                    if (track.getPlayState() == android.media.AudioTrack.PLAYSTATE_PLAYING) {
                        track.pause();
                    }
                    Thread.sleep(200);
                    continue;
                }
                if (track.getPlayState() != android.media.AudioTrack.PLAYSTATE_PLAYING) {
                    track.play();
                }
                int n = track.write(pcm, off, Math.min(8192, pcm.length - off),
                        android.media.AudioTrack.WRITE_NON_BLOCKING);
                if (n > 0) {
                    writeErrors = 0;
                    // publish the level at the PLAYBACK HEAD
                    // for the face (2.5 mouth-sync fix): the
                    // RMS of the window the track has just
                    // PLAYED — what is sounding now, not what
                    // was just queued into its ~1 s buffer
                    publishLevel(levelAtHead(samples,
                            track.getPlaybackHeadPosition()));
                    off += n;
                } else if (n < 0) {
                    if (++writeErrors >= WRITE_ERROR_LIMIT) {
                        trackFailed = true;
                        break;
                    }
                    Thread.sleep(60);
                } else {
                    Thread.sleep(60);
                }
            }
            while (!trackFailed && running && phononActive && cutSeq == myCut
                    && ENGINE_EPOCH.isCurrent(myEpoch)
                    && track.getPlaybackHeadPosition() < off) {
                if (!speaking) {
                    publishLevel(0f); // paused: nothing is sounding
                    if (track.getPlayState() == android.media.AudioTrack.PLAYSTATE_PLAYING) {
                        track.pause();
                    }
                    Thread.sleep(200);
                    continue;
                }
                if (track.getPlayState() != android.media.AudioTrack.PLAYSTATE_PLAYING) {
                    track.play();
                }
                // the drain: keep the face's level on the
                // playback head while the tail sounds (2.5)
                publishLevel(levelAtHead(samples,
                        track.getPlaybackHeadPosition()));
                Thread.sleep(120);
            }
        } catch (Exception ignored) {
        } finally {
            publishLevel(0f); // the item is over: silence reads 0
            phononPlaying = false;
            armMusicTick(); // the voice is done: the music may be wanted now
            if (track != null) {
                try { track.stop(); } catch (Exception ignored) {}
                try { track.release(); } catch (Exception ignored) {}
            }
        }
    }

    /**
     * The host voice's current output level (2.4, Item A
     * point 5 — the support hook for the face port): the RMS
     * of the voice audio most recently written to the voice player's
     * player's track, as a linear float in [0, 1] (0 = silence,
     * 1 = full-scale). Updated per written chunk while a
     * segment sounds; 0 while paused, while nothing is
     * playing, and while the hold music plays — the level is
     * the HOST'S VOICE only, never the music. On the device-
     * TTS fallback the engine renders inside itself and no
     * samples reach this class, so the reading stays 0 there.
     * A single volatile read: no allocation, safe to call
     * from any thread at any cadence.
     */
    public static float currentVoiceLevel() {
        return voiceLevel;
    }

    /**
     * Publish a voice level to both readers: this class's own
     * hook and StationState, where the face reads it without
     * naming the service class (R1; 2.4 Item B bridge).
     */
    private static void publishLevel(float v) {
        voiceLevel = v;
        StationState.voiceLevel = v;
    }

    /**
     * RMS of samples[off .. off+n) — the level hook's whole
     * arithmetic, kept allocation-free for the playback path:
     * pure accumulation over the array already in hand.
     * Package-visible so the level bench drives the shipped
     * arithmetic itself (the house pattern for bench seams).
     */
    /**
     * The level of what is SOUNDING now (2.5 mouth-sync fix):
     * the RMS of the window of samples ending at the track's
     * playback head — the last ~85 ms actually played. The
     * 2.4 hook published at WRITE time, and the track's ~1 s
     * buffer made the face lip-sync to audio up to a second
     * before it was heard. Before ~64 frames have played
     * there is nothing to hear yet: 0. Package-visible for
     * the bench, like rmsOf.
     */
    static float levelAtHead(float[] samples, int headFrames) {
        int end = Math.min(headFrames, samples.length);
        int start = Math.max(0, end - 2048);
        if (end - start < 64) return 0f;
        return rmsOf(samples, start, end - start);
    }

    static float rmsOf(float[] samples, int off, int n) {
        double sumSq = 0;
        for (int i = off; i < off + n; i++) {
            double v = samples[i];
            sumSq += v * v;
        }
        return (float) Math.sqrt(sumSq / n);
    }

    // ------------------------------------------------------------ hold music

    // Ben's hold music (2.2; the four-things plan, thing 1):
    // "Airport Lounge" by Kevin MacLeod (CC-BY 4.0) — the CLEAN
    // track, re-encoded to 128 kbps and embedded as an asset.
    // The contract: the music plays ONLY while the station is
    // fetching or writing — running, unpaused, and no voice
    // sounding — loops in those states, and fades out as a
    // spoken segment begins. Never under speech. The power law
    // holds: shutdownEngine releases the player with everything
    // else, so off is off, music included. A failure to build
    // the player costs the music, never the station.
    private android.media.MediaPlayer musicPlayer;
    private float musicLevel = 0f;
    private static final float MUSIC_TARGET = 0.5f;
    /** The ticker's armed flag (3.0, Item 5 — the power
     *  audit's first waste): the ticker is posted only
     *  while it has work — the music wanted, sounding, or
     *  fading — and parks in the steady states. In 2.x it
     *  reposted itself every 80 ms for the engine's whole
     *  life, ~45,000 main-thread wakes an hour, including
     *  the whole time the voice was speaking and the music
     *  was faded out. The state changes that can bring the
     *  music in re-arm it: engine start, speech resuming,
     *  a spoken item ending. */
    private volatile boolean musicTickArmed = false;

    private final Runnable musicTick = new Runnable() {
        @Override
        public void run() {
            tickHoldMusic();
            if (musicTickWanted()) {
                mainHandler.postDelayed(this, 80);
            } else {
                musicTickArmed = false;
            }
        }
    };

    /** The music is wanted, by its contract: the station
     *  runs, unpaused, with no voice sounding. */
    private boolean musicWanted() {
        return running && speaking && !uttering && !phononPlaying;
    }

    /** The ticker has work: the music is wanted, or it is
     *  still sounding or fading and a fade step can change
     *  it. False in every steady state — the ticker parks. */
    private boolean musicTickWanted() {
        if (!running) {
            return false;
        }
        if (musicWanted() || musicLevel > 0f) {
            return true;
        }
        if (musicPlayer != null) {
            try {
                return musicPlayer.isPlaying();
            } catch (Exception ignored) {}
        }
        return false;
    }

    /** Arm the ticker if it is parked. Idempotent; called
     *  from the state changes that can bring the music in. */
    private void armMusicTick() {
        if (!musicTickArmed) {
            musicTickArmed = true;
            mainHandler.removeCallbacks(musicTick);
            mainHandler.post(musicTick);
        }
    }

    private void tickHoldMusic() {
        boolean want = musicWanted();
        if (want) {
            if (musicPlayer == null) {
                musicPlayer = createMusicPlayer();
                musicLevel = 0f;
            }
            if (musicPlayer != null) {
                try {
                    if (!musicPlayer.isPlaying()) {
                        musicPlayer.start();
                    }
                } catch (Exception ignored) {}
                if (musicLevel < MUSIC_TARGET) {
                    musicLevel = Math.min(MUSIC_TARGET, musicLevel + 0.05f);
                    try {
                        musicPlayer.setVolume(musicLevel, musicLevel);
                    } catch (Exception ignored) {}
                }
            }
        } else if (musicPlayer != null) {
            // fade out — a step faster than the fade in, so the
            // handover to the voice is clean — then hold paused
            if (musicLevel > 0f) {
                musicLevel = Math.max(0f, musicLevel - 0.09f);
                try {
                    musicPlayer.setVolume(musicLevel, musicLevel);
                } catch (Exception ignored) {}
            }
            if (musicLevel <= 0f) {
                try {
                    if (musicPlayer.isPlaying()) {
                        musicPlayer.pause();
                    }
                } catch (Exception ignored) {}
            }
        }
    }

    /** The looping player over the embedded track; null on any failure. */
    private android.media.MediaPlayer createMusicPlayer() {
        try {
            // the asset is copied out once (versioned name) so the
            // player reads a plain file whatever the packaging did
            java.io.File f = new java.io.File(getCacheDir(), "airport_lounge_66.mp3");
            if (!f.isFile() || f.length() == 0) {
                java.io.InputStream in = getAssets().open("airport_lounge.mp3");
                try {
                    java.io.FileOutputStream out = new java.io.FileOutputStream(f);
                    try {
                        byte[] buf = new byte[65536];
                        int n;
                        while ((n = in.read(buf)) > 0) {
                            out.write(buf, 0, n);
                        }
                    } finally {
                        out.close();
                    }
                } finally {
                    in.close();
                }
            }
            android.media.MediaPlayer mp = new android.media.MediaPlayer();
            mp.setAudioAttributes(new AudioAttributes.Builder()
                    .setUsage(AudioAttributes.USAGE_MEDIA)
                    .setContentType(AudioAttributes.CONTENT_TYPE_MUSIC)
                    .build());
            mp.setDataSource(f.getAbsolutePath());
            mp.setLooping(true);
            mp.setVolume(0f, 0f);
            mp.prepare();
            return mp;
        } catch (Exception e) {
            return null;
        }
    }

    private void releaseMusic() {
        mainHandler.removeCallbacks(musicTick);
        musicTickArmed = false;
        if (musicPlayer != null) {
            try {
                musicPlayer.stop();
            } catch (Exception ignored) {}
            try {
                musicPlayer.release();
            } catch (Exception ignored) {}
            musicPlayer = null;
        }
        musicLevel = 0f;
    }

    // ------------------------------------------------------------ writer

    private void writerLoop(int myEpoch) {
        // the round (6.6): the blocks this loop has
        // attempted since it last went idle. The set is
        // the loop's own work list — it lives here, is
        // read only by target selection through the
        // loop's own calls, and clears the moment a
        // round completes. It is not a mark: nothing in
        // the machine holds it, no event wipes it, and
        // no topic carries it past the round.
        java.util.Set<String> roundTried =
                new java.util.HashSet<String>();
        while (running && ENGINE_EPOCH.isCurrent(myEpoch)) {
            try {
                // lane re-check: keys saved in SETUP, or edited in
                // the linked keys file, land on their own
                if (System.currentTimeMillis() - lastLaneCheck > 45000) {
                    lastLaneCheck = System.currentTimeMillis();
                    String[] lk = LaneKeys.load(this);
                    String sig = LaneKeys.signature(lk);
                    if (!sig.equals(laneSig)) {
                        laneSig = sig;
                        writer = new Writer(lk[0], lk[1], lk[2]);
                        String lp = Prefs.readPreferences(this);
                        if (lp != null) {
                            writer.setPreferences(lp);
                        }
                    }
                    // programme machinery (list item 4): the
                    // current block's pace sets the Writer's
                    // band. Through 3.6 the programme clock ran
                    // at home only — its gate keyed on the dial
                    // position, and its emphasis wrote a braid
                    // cursor the block machine made readerless
                    // in 3.6. 3.7 removes the dial whole: there
                    // is no home and away left to gate on, so
                    // the station's clock simply runs, and the
                    // cursor write goes with the machinery it
                    // belonged to (named in the build report).
                    Programme prog = Programme.current(this);
                    if (prog != null) {
                        writer.setWordBand(prog.minWords, prog.maxWords);
                        if (!prog.name.equals(lastProgrammeName)) {
                            lastProgrammeName = prog.name;
                        }
                    } else {
                        writer.setWordBand(-1, -1);
                        lastProgrammeName = "";
                    }
                }
                // the block law (3.6 — the Topic Plan §4;
                // 3.7 — the steer): production fills
                // BLOCKS, one topic at a time, one block
                // ahead of the speaker. The rotation is
                // refreshed on every cycle — and the
                // refresh is also where a standing steer
                // lands (refreshRotation) — and the machine
                // names whose block to fill; the buffer is
                // fed from the blocks at the speaker's
                // takes (Blocks.take), three at a time.
                // 6.5 (the bare pipeline — the 6.5 scope
                // paper §2): that is the whole of it. The
                // loop produces into the named block, and
                // when there is nothing to produce it
                // sleeps on a plain timer and looks again.
                // No fill runs beneath it, no latch gates
                // it, no valve completes its batches, and
                // nothing is persisted: gather, check,
                // write, speak.
                // 6.6 (Ben's three sentences — the 6.6
                // final scope §2): the loop works a ROUND.
                // The machine names the blocks production
                // owes — every block standing short of ten,
                // in the speaker's turn order — and the
                // loop attempts each owed block once,
                // carrying the round in its own hands
                // (roundTried): a fruitless attempt is
                // noted here and nowhere else, the loop
                // walks on to the next block it owes, and
                // when every owed block has had its
                // attempt the round is over — the loop
                // sleeps on its plain timer and the next
                // round hears every block fresh. The dry
                // mark that used to carry this (3.6–6.5)
                // is out: it was state held against a
                // topic between its story leaving and its
                // replacement being written, and under
                // Ben's law nothing stands there. One
                // starved topic still cannot hold the
                // rotation's production behind it — the
                // round walks past it within the round,
                // and its block is heard again at the
                // next round's head if the speaker's turn
                // has made it the nearest debt.
                refreshRotation();
                String targetKey = blocks.productionTarget(roundTried);
                if (targetKey == null) {
                    // nothing the loop can attempt: either
                    // every block stands full, or every
                    // block standing short has had its
                    // attempt in this round. The round is
                    // over — it clears, the loop sleeps on
                    // its plain timer and looks again: no
                    // latch, no signal. A take from the
                    // speaker is what opens a target, and
                    // the timer is what notices it.
                    roundTried.clear();
                    sleepPoll();
                    continue;
                }
                boolean produced;
                try {
                    produced = produceOne(myEpoch, targetKey);
                } catch (InterruptedException e) {
                    // shutdown's interrupt landed inside the
                    // cycle's own wait: this run is over
                    return;
                } catch (Exception e) {
                    // a cycle that throws is a fruitless
                    // cycle: the sweep or the write failed,
                    // and it takes the fruitless path below
                    // instead of an error breath
                    produced = false;
                }
                if (!produced) {
                    // a fruitless attempt (6.6): the block
                    // joins this round's tried set — the
                    // loop's own note, held in the loop and
                    // nowhere in the machine — and the loop
                    // walks on to the next block it owes.
                    // If the run ended under the cycle the
                    // loop's head reads its guards and
                    // exits, as at every other path.
                    roundTried.add(targetKey);
                }
            } catch (InterruptedException e) {
                return;
            } catch (Exception e) {
                // an unexpected failure anywhere else in
                // the cycle (6.5): the loop sleeps on its
                // plain timer and re-runs the cycle's
                // head — never a latch wait, and never a
                // sleep that re-runs the work on a cadence
                // the state does not call for. An interrupt
                // inside that sleep is shutdown's own: the
                // run is over, as at every other wait
                try {
                    sleepPoll();
                } catch (InterruptedException ie) {
                    return;
                }
            }
        }
    }

    /** The writer loop's plain timer (6.5): sleep one
     *  poll, interruptibly — shutdown's interrupt ends it
     *  and the loop's head re-checks its guards, as at
     *  every wait in the room. */
    private static void sleepPoll() throws InterruptedException {
        Thread.sleep(WRITER_POLL_MS);
    }

    /**
     * Take the next segment for the speaker. Both
     * take-points (pump for the device voice,
     * nextSpeechText for the voice path) come through
     * here, so no leave can be missed by either path.
     * The machine's take feeds the buffer from the next
     * block at the drain and records the leave; a fresh
     * segment was already told at production (markTold
     * in produceOne), so the take itself marks nothing.
     * 6.5 (the bare pipeline): the re-tell's airing
     * mark is gone with the valve — no segment carries
     * a sixth element anymore — and there is no store
     * to persist the take to.
     */
    private String[] takeFromBuffer() {
        return blocks.take(trigger);
    }

    /**
     * Refresh the listener's topics from the shelf and
     * stand them in the Scout's registry (3.5): the one
     * load the service has always made, now with its
     * registration behind it, so every resolution below —
     * aim, braid, steer, labels — reads the registry by
     * name, the built-ins and the listener's topics
     * through the same door.
     */
    private void syncTopics() {
        customTopics = Topics.load(this);
        Topics.syncRegistry(customTopics);
    }

    /** The braid's turn order, from the live boxes: every
     *  strand's face-box switch is keyed by its name
     *  ("strandEnabled:<name>" in the station preferences,
     *  on by default) — the same key and the same default
     *  for a built-in and a listener's topic alike (3.5;
     *  the switch itself moved from the drawer to the
     *  face's boxes in 3.7, the key did not move).
     *  Scout.braidKeys owns the order itself: the registry
     *  in its order, minus the switched off. */
    private List<String> currentBraidKeys() {
        java.util.Set<String> off = new java.util.HashSet<String>();
        for (String n : Scout.strandNames()) {
            if (!strandEnabled(n)) {
                off.add(n);
            }
        }
        return Scout.braidKeys(off);
    }

    /**
     * The rotation the block machine works to, refreshed
     * on every cycle — the braid: the registry in its
     * order, minus the strands whose face box is off
     * (3.7 — the One Stream: the rotation is the one
     * stream's whole membership; there is no lean
     * rotation of one anymore).
     *
     * The refresh is GATED on change (5.1 — the power
     * audit §7 item 6). Through 5.0 every cycle ran the
     * whole of it: the registry sync (every custom topic
     * unregistered and re-registered) and setRotation
     * (the rotation rebuilt) — on the writer loop's
     * tightest cadence, the all-full wait's 2 seconds
     * included — although Topics.load was already
     * stamp-cached and nothing could have changed in
     * that span that a comparison would not catch. Now:
     * the registry sync runs only when the shelf's table
     * actually moved against the table last stood in
     * (Topics.sameTable), and setRotation only when the
     * table moved, the braid moved (a face box toggled),
     * or a steer stands to be landed. A drawer edit still
     * lands on the next cycle — its write moves the
     * table, and the comparison sees it.
     *
     * The refresh is also where a STEER LANDS. A steer
     * recorded by applySteer is landed here, on the
     * refreshed rotation, in the same call: Blocks.
     * steerTo re-anchors the machine at the directed
     * topic, and the name is cleared — the steer was an
     * event, and it has happened. A steer whose name has
     * left the registry (the topic removed in the
     * drawer, or the file edited under the station) is
     * dropped here, at the moment of the cycle, exactly
     * as it is at engine start; a steer to a topic whose
     * box is off is spent the same way — the topic is
     * not in the rotation to be directed to, and the
     * event does not wait for it (named in the build
     * report).
     */
    private void refreshRotation() {
        List<Topics.Topic> fresh = Topics.load(this);
        boolean topicsMoved = !Topics.sameTable(fresh, customTopics);
        if (topicsMoved) {
            customTopics = fresh;
            Topics.syncRegistry(customTopics);
        }
        List<String> keys = currentBraidKeys();
        if (topicsMoved || !steerTarget.isEmpty()
                || !keys.equals(blocks.rotation())) {
            blocks.setRotation(keys);
        }
        if (!steerTarget.isEmpty()) {
            String name = steerTarget;
            steerTarget = "";
            if (Scout.strand(name) != null) {
                blocks.steerTo(name);
            } else {
                persistSteer();
            }
            publish();
        }
    }

    /**
     * One cycle of the reduced chain (2.6): make ONE story —
     * for the block the machine named (3.6, the Topic Plan
     * §4): the cycle's story goes into that topic's standing
     * block, and production keeps cycling until the block
     * stands at ten. Gather the target strand's sweep; walk
     * it freshest-first; the first story the book has not
     * told is the story — checked once, written once,
     * offered to the block. A bulletin cycle (every third
     * produced segment, Ben's named exception) collects two
     * validated stories from the same sweep and writes them
     * as ONE segment of the block — a bulletin is a way
     * stories leave the block, not a separate supply (the
     * plan's working line); a bulletin sweep that yields
     * only one writes it as a plain story. Returns true
     * when a segment reached the block.
     *
     * 5.1: the sweep is the carried pile (PileCarry) — the
     * cycle gathers only when the carry stands empty for
     * this target, and walks what it holds otherwise. Same
     * stories, same order, same book; the gather is what
     * changed, and only in how often it happens.
     */
    private boolean produceOne(int myEpoch, String targetKey) throws Exception {
        if (writer == null || !writer.hasAnyKey()) {
            setStatus("SETUP NEEDED");
            return false;
        }
        boolean opening = openingPending;
        boolean bulletinTurn = !opening && segCount % 3 == 2;
        int nItems = bulletinTurn ? 2 : 1;
        // the render stamp of the cycle's start: it is
        // stamped on the entry at its end, and the voice
        // path judges rendered audio by it. Nothing else
        // rides on it (6.6): through 6.5 a cycle across
        // which a steer landed dropped its copy at the
        // door below instead of offering it — the doors
        // are out, and the stamp is a stamp again, not a
        // witness
        int myStamp = steerStamp;
        if (blocks.isEmpty()) {
            setStatus("GATHERING");
        }
        // the Producer pulls in here, as it always has — never
        // in the doorway; if it cannot come up, the station
        // runs register-less, exactly as 1.1 did. 4.0: the
        // book rides into the gather itself, so the pile the
        // cap shapes is already untold; the validate walk
        // below re-checks it as it always has, and a null
        // book gathers unchecked, as before.
        // 5.1 (the power audit §7 item 3): the pile is
        // CARRIED. Through 5.0 this cycle gathered the
        // target's whole table, took its one or two
        // stories, and threw the rest of the capped pile
        // away — the block's next story gathered from
        // zero, ten full sweeps to fill one block. Now
        // the gather stocks the carry (PileCarry) and the
        // walk draws on it: a fresh sweep happens only
        // when the carried pile stands empty or the
        // target has changed. The walk itself is the one
        // the station has always run — validate gates
        // every candidate at its take, a refused candidate
        // is dropped as the walk passes it, and the walk
        // stops the moment its stories stand collected, so
        // the untaken candidates stay carried, unvalidated
        // and unadopted, exactly as they stood in the
        // discarded pile before.
        Producer prod = producerOrNull();
        if (!carry.holdsFor(targetKey)) {
            carry.stock(targetKey, Scout.gather(targetKey, prod));
        }
        List<Scout.Story> items = new ArrayList<Scout.Story>();
        Scout.Story st;
        while (items.size() < nItems
                && (st = carry.poll()) != null) {
            int id = prod == null ? 0 : prod.validate(st);
            if (id >= 0) {
                st.id = prod == null ? -1 : id;
                items.add(st);
            }
        }
        if (items.isEmpty()) {
            return false; // the sweep held nothing the book allows
        }
        String kind = bulletinTurn && items.size() == 2 ? "bulletin" : "story";
        if (!opening && blocks.isEmpty() && !uttering) {
            setStatus("WRITING");
        }
        // the Writer is told the previous segment's subject
        // and this one's (Item E): a change is signed in at
        // this segment's head
        String curLabel = labelForStrand(items.get(0).strand);
        String text = writer.writeSegment(kind, items, opening,
                lastSegLabel, curLabel);
        if (!ENGINE_EPOCH.isCurrent(myEpoch)) {
            return false; // this run ended under the
            // cycle: its blocks stand wiped, and the epoch
            // sentences the copy with the run (the 6.5
            // residue, kept whole). It is the only door
            // left (6.6): through 6.5 a steer landing
            // mid-write, or the control sequence moving
            // under the write, dropped the finished story
            // here — machinery standing between a block
            // and its replacement story, out under Ben's
            // law. A steer now directs the speaker's next
            // turn and nothing else; the story lands in
            // the block it was written for.
        }
        if (text == null) {
            setStatus("WRITER WAITING");
            Thread.sleep(10000);
            return false;
        }
        if (prod != null) {
            for (Scout.Story it : items) {
                prod.markTold(it.id);
            }
        }
        // queue entries carry the stories they tell (third
        // element, comma-separated IDs), a voice override
        // (fourth element; "-1" is the host voice), and the
        // render stamp of the cycle that produced them
        // (fifth element) — the stamp's paper trail in the
        // block; the take judges nothing by it (3.7)
        StringBuilder ids = new StringBuilder();
        for (Scout.Story it : items) {
            if (it.id < 0) {
                continue;
            }
            if (ids.length() > 0) {
                ids.append(',');
            }
            ids.append(it.id);
        }
        // the Writer's text is stored RAW (6.0): Phonon
        // normalizes numbers itself, and the device path
        // expands at its own speak site — the expander no
        // longer stands between the Writer and the block.
        // The voice override element (6.2): the bulletin
        // is the designated guest segment again, as it
        // was through 5.3 — it carries the standing guest
        // pick's catalogue id, or "-1" (the host voice)
        // while the guest stands at same-as-host. The
        // device path has only the one voice and ignores
        // the override, as it always has.
        String sidOverride = "bulletin".equals(kind)
                ? guestOverride() : "-1";
        // the segment goes into the TARGET topic's standing
        // block (3.6): the machine refuses the offer only
        // when the topic itself has left the rotation (its
        // block is gone with it) or the block already
        // stands at ten — never because the stream moved
        // while the story was being written (6.6).
        // 6.5: the segment is the five-element shape of
        // 3.7–5.0 again — the valve's slot (element 5)
        // and the store's written-moment (element 6) are
        // out with the machinery that read them.
        boolean offered = blocks.offer(targetKey,
                new String[]{text, items.get(0).title,
                ids.toString(), sidOverride, String.valueOf(myStamp)});
        if (!offered) {
            return false;
        }
        lastSegLabel = curLabel;
        segCount++;
        openingPending = false;
        trigger.signalChange(); // a story landed: the dry
        // generation loop wakes on the event, not on a poll
        pump();
        return true;
    }

    /**
     * Manage topics, service side (list item 3): the
     * per-strand switches live in the "station" preferences
     * as "strandEnabled:<name>" (default on) — one key by
     * name for every strand, built-in or the listener's
     * own (3.5). The switch itself is the topic's box on
     * the face (3.7 — the drawer's toggles retired to it);
     * the key and the default did not move. A strand
     * switched off leaves the braid.
     */
    private boolean strandEnabled(String name) {
        return getSharedPreferences("station", MODE_PRIVATE)
                .getBoolean("strandEnabled:" + name, true);
    }

    /** The spoken subject label for a strand name (Item E):
     *  the label its registration carries (3.5) — a
     *  built-in's standing label, a listener's own topic
     *  its own name (3.2's law, now the registry's). A name
     *  that is not registered labels itself, as it did. */
    private static String labelForStrand(String strandName) {
        if (strandName == null) {
            return HOME_LABEL;
        }
        Scout.Strand s = Scout.strand(strandName);
        if (s != null) {
            return s.label;
        }
        return strandName;
    }

    // ------------------------------------------------------------ plumbing

    private boolean requestFocus() {
        if (audioManager == null) {
            return false;
        }
        if (focusRequest == null) {
            focusRequest = new AudioFocusRequest.Builder(AudioManager.AUDIOFOCUS_GAIN)
                    .setAudioAttributes(new AudioAttributes.Builder()
                            .setUsage(AudioAttributes.USAGE_MEDIA)
                            .setContentType(AudioAttributes.CONTENT_TYPE_SPEECH)
                            .build())
                    .setOnAudioFocusChangeListener(focusListener)
                    .build();
        }
        return audioManager.requestAudioFocus(focusRequest)
                == AudioManager.AUDIOFOCUS_REQUEST_GRANTED;
    }

    private void abandonFocus() {
        if (audioManager != null && focusRequest != null) {
            try {
                audioManager.abandonAudioFocusRequest(focusRequest);
            } catch (Exception ignored) {}
        }
    }

    private void registerNoisy() {
        if (!noisyRegistered) {
            registerReceiver(noisyReceiver,
                    new IntentFilter(AudioManager.ACTION_AUDIO_BECOMING_NOISY));
            noisyRegistered = true;
        }
    }

    private void unregisterNoisy() {
        if (noisyRegistered) {
            try {
                unregisterReceiver(noisyReceiver);
            } catch (Exception ignored) {}
            noisyRegistered = false;
        }
    }

    /** The station's mode line, for the session metadata
     *  (3.7): the topic whose block is playing, named by
     *  its label — or the full mix while nothing stands
     *  ready. The machine's own account, through the same
     *  peek the face's readout reads. */
    private String modeText() {
        String key = blocks.peekKey();
        if (key == null) {
            return "THE FULL MIX";
        }
        return labelForStrand(key).toUpperCase() + " \u2014 NOW PLAYING";
    }

    /**
     * Publish the station's state to the lock-screen session,
     * called wherever the notification is refreshed — the same
     * moments the face hears about a change.
     */
    private void publishSessionState() {
        if (mediaSession == null) {
            return;
        }
        long actions = PlaybackState.ACTION_PLAY | PlaybackState.ACTION_PAUSE
                | PlaybackState.ACTION_STOP | PlaybackState.ACTION_SKIP_TO_NEXT;
        int state = !running ? PlaybackState.STATE_STOPPED
                : speaking ? PlaybackState.STATE_PLAYING
                : PlaybackState.STATE_PAUSED;
        mediaSession.setPlaybackState(new PlaybackState.Builder()
                .setActions(actions)
                .setState(state, 0, speaking ? 1f : 0f)
                .build());
        mediaSession.setMetadata(new MediaMetadata.Builder()
                .putString(MediaMetadata.METADATA_KEY_TITLE, "sync fm")
                .putString(MediaMetadata.METADATA_KEY_ARTIST,
                        status + " \u00b7 " + modeText())
                .build());
    }

    private void updateNotification() {
        publishSessionState();
        publish();
        NotificationManager nm =
                (NotificationManager) getSystemService(Context.NOTIFICATION_SERVICE);
        if (nm != null && running) {
            nm.notify(NOTIFICATION_ID, buildNotification());
        }
    }

    private Notification buildNotification() {
        // The face is named by string, never by class reference:
        // this class must not drag the face into its own loading,
        // and the tree must compile before the face lands (R1).
        Intent open = new Intent();
        open.setComponent(new ComponentName(getPackageName(),
                "ca.mrnight.syncfm.MainActivity"));
        open.setFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP);
        PendingIntent content = PendingIntent.getActivity(
                this, 0, open,
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);

        Intent toggle = new Intent(this, PlaybackService.class);
        toggle.setAction(StationState.ACTION_TOGGLE);
        PendingIntent togglePi = PendingIntent.getService(
                this, 1, toggle,
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);

        Intent stop = new Intent(this, PlaybackService.class);
        stop.setAction(StationState.ACTION_STOP);
        PendingIntent stopPi = PendingIntent.getService(
                this, 2, stop,
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);

        Notification.Builder b = new Notification.Builder(this, CHANNEL_ID)
                .setSmallIcon(android.R.drawable.ic_media_play)
                .setContentTitle("sync fm")
                .setContentText(status)
                .setContentIntent(content)
                .setOngoing(true)
                .addAction(0, speaking ? "Pause" : "Play", togglePi)
                .addAction(0, "Stop", stopPi);
        return b.build();
    }

    @Override
    public void onDestroy() {
        shutdownEngine();
        if (mediaSession != null) {
            mediaSession.release();
            mediaSession = null;
        }
        super.onDestroy();
    }

    @Override
    public IBinder onBind(Intent intent) {
        return null;
    }
}
