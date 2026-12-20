package ca.mrnight.syncfm;

import android.app.Activity;
import android.content.ComponentName;
import android.content.Intent;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.text.TextUtils;
import android.view.Gravity;
import android.view.View;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.TextView;

import java.util.ArrayList;
import java.util.List;

/**
 * The Instrument face (Ben's pick, mock-up B, 2026-12-16):
 * matte black, the ring, lab readouts in the corners, the
 * programme slot under the wordmark, the topic stops under
 * the stream.
 *
 * 3.7 (the One-Stream Outline; Ben's words, 2026-12-18:
 * "Sync is the radio the topics are what feeds sync"):
 * SYNC is the radio itself and has no stop — the row
 * holds topics only: the three built-ins, then the
 * listener's own topics in shelf-file order, the row
 * scrolling sideways when it outgrows the face. Each
 * stop carries TWO controls (Ben, 18:15): the BOX — the
 * topic's input switch; on, the topic feeds gathering
 * and stands in the rotation; off, it stops contributing
 * and leaves the rotation, and the stream itself stays
 * alive either way — and the BUTTON ITSELF, which steers:
 * the story currently speaking finishes, the directed
 * topic's block plays next even mid-block, and the
 * rotation resumes from the directed block. The mode
 * line names the topic whose block is playing, read off
 * the service's mirror of the block machine — a fact of
 * the machine, never a memory of the last tap.
 *
 * REBUILD (sync fm 2.0): this face is LIGHT by design (plan R1).
 * It reads only StationState and sends intent commands to the
 * service, addressed by name — it never names the service class,
 * so drawing this screen loads nothing of the engine. Every
 * preference-derived index is validated before use (R5).
 */
public class MainActivity extends Activity {

    private static final int BG = Color.rgb(8, 9, 11);
    private static final int INK = Color.rgb(242, 244, 247);
    private static final int BODY = Color.rgb(185, 191, 199);
    private static final int MODE = Color.rgb(154, 163, 173);
    private static final int FAINT = Color.rgb(107, 114, 128);
    private static final int DOT_OFF = Color.rgb(51, 55, 61);
    private static final int LABEL_OFF = Color.rgb(95, 102, 111);
    private static final int HAIRLINE = Color.rgb(29, 32, 37);
    private static final int RULE = Color.rgb(58, 63, 70);

    private static final int[] STRAND_COLOURS = {
            // GENERAL — violet (5.0: the one built-in stop
            // wears the first built-in colour, as the row's
            // first stop always has)
            Color.rgb(167, 139, 250),
    };

    /** The house colour the face wears while no one
     *  topic's block is playing (3.7): the amber SYNC
     *  wore while it was a stop, kept for the radio
     *  itself now that SYNC is the radio and not a stop
     *  on it. */
    private static final int HOME_COLOUR = Color.rgb(232, 163, 61);

    /** The colour a listener's own topic wears on its stop
     *  (3.2): the light violet of the SKIP key — kin to the
     *  house violet, and no built-in's own colour. */
    private static final int CUSTOM_COLOUR = Color.rgb(196, 181, 253);

    private static final String SERVICE_CLASS = "ca.mrnight.syncfm.PlaybackService";

    /** The keys file picker's request code (3.1: the picker
     *  launches from here now that SETUP is the drawer; its
     *  result is handed to the drawer, which stays open). */
    public static final int REQ_KEYS_FILE = 7;

    private SetupDrawer setupDrawer;

    private TextView statusLine;
    private TextView modeLine;
    private TextView nowLine;
    private TextView cap;
    private TextView voiceCorner;
    private TextView dialCorner;
    private RingView ring;
    private EqView eq;
    private String lastHeadline = "";
    private String lastPlayingKey = null;
    /** The stops row, built dynamically: the three
     *  built-in topics, then the listener's own topics in
     *  shelf-file order (3.7 — topics only; SYNC is the
     *  radio and has no stop). stopKeys carries each
     *  stop's identity — an Integer position for a
     *  built-in, the topic's name (a String) for a
     *  listener's topic — and the view lists run parallel
     *  to it: the dot, the label, the box glyph, and the
     *  stop's cell. */
    private final List<TextView> stopDots = new ArrayList<TextView>();
    private final List<TextView> stopLabels = new ArrayList<TextView>();
    private final List<TextView> stopBoxGlyphs = new ArrayList<TextView>();
    private final List<LinearLayout> stopCells = new ArrayList<LinearLayout>();
    private final List<Object> stopKeys = new ArrayList<Object>();
    private LinearLayout stopsRow;
    private final Handler ticker = new Handler(Looper.getMainLooper());
    private final Runnable tick = new Runnable() {
        @Override
        public void run() {
            refreshFace();
            ticker.postDelayed(this, 200);
        }
    };

    /** A command to the service, addressed by name — never by class. */
    private Intent serviceIntent(String action) {
        Intent i = new Intent();
        i.setComponent(new ComponentName(getPackageName(), SERVICE_CLASS));
        i.setAction(action);
        return i;
    }

    private static String orEmpty(String s) {
        return s == null ? "" : s;
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        float density = getResources().getDisplayMetrics().density;

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackgroundColor(BG);
        int padX = (int) (24 * density);
        root.setPadding(padX, (int) (20 * density), padX, (int) (18 * density));

        // ---- corner readouts
        LinearLayout top = new LinearLayout(this);
        top.setOrientation(LinearLayout.HORIZONTAL);
        TextView buildTag = corner("SF 6.6 · LIVE SYNTHESIS");
        top.addView(buildTag, new LinearLayout.LayoutParams(
                0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        cap = corner(cornerVoiceText());
        cap.setGravity(Gravity.RIGHT);
        top.addView(cap, new LinearLayout.LayoutParams(
                0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        root.addView(top);

        // ---- wordmark + programme slot
        TextView title = new TextView(this);
        title.setText("sync fm");
        title.setTextColor(INK);
        title.setTextSize(36);
        title.setTypeface(Typeface.create("sans-serif-medium", Typeface.NORMAL));
        title.setGravity(Gravity.CENTER);
        title.setLetterSpacing(0.30f);
        LinearLayout.LayoutParams tp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        tp.topMargin = (int) (34 * density);
        root.addView(title, tp);

        modeLine = new TextView(this);
        modeLine.setTextColor(MODE);
        modeLine.setTextSize(12);
        modeLine.setGravity(Gravity.CENTER);
        modeLine.setLetterSpacing(0.35f);
        LinearLayout.LayoutParams mp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        mp.topMargin = (int) (10 * density);
        root.addView(modeLine, mp);

        View rule = new View(this);
        rule.setBackgroundColor(RULE);
        LinearLayout.LayoutParams rp = new LinearLayout.LayoutParams(
                (int) (44 * density), 1);
        rp.gravity = Gravity.CENTER_HORIZONTAL;
        rp.topMargin = (int) (18 * density);
        root.addView(rule, rp);

        // ---- the ring (the toggle)
        ring = new RingView(this);
        int ringSize = (int) (250 * density);
        LinearLayout.LayoutParams gp = new LinearLayout.LayoutParams(ringSize, ringSize);
        gp.gravity = Gravity.CENTER_HORIZONTAL;
        gp.topMargin = (int) (26 * density);
        root.addView(ring, gp);
        ring.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                startForegroundService(serviceIntent(StationState.ACTION_TOGGLE));
                ticker.postDelayed(new Runnable() {
                    @Override
                    public void run() {
                        refreshFace();
                    }
                }, 200);
            }
        });

        // ---- status (the pill, from Ben's face design)
        statusLine = new TextView(this);
        statusLine.setTextSize(12);
        statusLine.setGravity(Gravity.CENTER);
        statusLine.setLetterSpacing(0.4f);
        GradientDrawable pill = new GradientDrawable();
        pill.setCornerRadius(999f);
        pill.setColor(Color.argb(10, 255, 255, 255));
        pill.setStroke(1, Color.argb(22, 255, 255, 255));
        statusLine.setBackground(pill);
        statusLine.setPadding((int) (16 * density), (int) (7 * density),
                (int) (16 * density), (int) (7 * density));
        LinearLayout.LayoutParams sp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.WRAP_CONTENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        sp.gravity = Gravity.CENTER_HORIZONTAL;
        sp.topMargin = (int) (20 * density);
        root.addView(statusLine, sp);

        // ---- quiet controls
        LinearLayout controls = new LinearLayout(this);
        controls.setOrientation(LinearLayout.HORIZONTAL);
        TextView setupBtn = quietButton("SETUP");
        setupBtn.setGravity(Gravity.CENTER);
        buttonChrome(setupBtn, Color.argb(30, 255, 255, 255),
                Color.argb(8, 255, 255, 255), density);
        LinearLayout.LayoutParams b1 = new LinearLayout.LayoutParams(
                0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
        b1.rightMargin = (int) (8 * density);
        controls.addView(setupBtn, b1);
        TextView skipBtn = quietButton("SKIP");
        skipBtn.setGravity(Gravity.CENTER);
        skipBtn.setTextColor(Color.rgb(196, 181, 253));
        buttonChrome(skipBtn, Color.argb(77, 167, 139, 250),
                Color.argb(20, 139, 92, 246), density);
        LinearLayout.LayoutParams b2 = new LinearLayout.LayoutParams(
                0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
        b2.rightMargin = (int) (8 * density);
        controls.addView(skipBtn, b2);
        TextView stopBtn = quietButton("STOP");
        stopBtn.setGravity(Gravity.CENTER);
        controls.addView(stopBtn, new LinearLayout.LayoutParams(
                0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        LinearLayout.LayoutParams cp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        cp.topMargin = (int) (12 * density);
        root.addView(controls, cp);
        setupBtn.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                // SETUP is the drawer now (3.1): it slides up
                // over this face, the station playing behind it
                setupDrawer.open();
            }
        });
        skipBtn.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                if (StationState.running) {
                    startService(serviceIntent(StationState.ACTION_SKIP));
                }
            }
        });
        stopBtn.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                if (StationState.running) {
                    startService(serviceIntent(StationState.ACTION_STOP));
                }
                StationState.reset();
                ticker.postDelayed(new Runnable() {
                    @Override
                    public void run() {
                        refreshFace();
                    }
                }, 200);
            }
        });

        // ---- the stops: the three built-in topics, then
        // the listener's own topics in shelf-file order
        // (3.7 — topics only; SYNC is the radio and has no
        // stop). The row scrolls sideways when it outgrows
        // the face; buildStops fills it, here and whenever
        // the topics change.
        android.widget.HorizontalScrollView stopsScroll =
                new android.widget.HorizontalScrollView(this);
        stopsScroll.setHorizontalScrollBarEnabled(false);
        stopsScroll.setFillViewport(true);
        stopsRow = new LinearLayout(this);
        stopsRow.setOrientation(LinearLayout.HORIZONTAL);
        stopsScroll.addView(stopsRow);
        LinearLayout.LayoutParams stp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        stp.topMargin = (int) (24 * density);
        root.addView(stopsScroll, stp);
        buildStops();

        // ---- spacer
        root.addView(new View(this), new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, 0, 1f));

        // ---- now speaking strip
        View hair = new View(this);
        hair.setBackgroundColor(HAIRLINE);
        root.addView(hair, new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, 1));
        LinearLayout nowRow = new LinearLayout(this);
        nowRow.setOrientation(LinearLayout.HORIZONTAL);
        nowRow.setGravity(Gravity.CENTER_VERTICAL);
        TextView nowLabel = new TextView(this);
        nowLabel.setText("NOW SPEAKING");
        nowLabel.setTextColor(INK);
        nowLabel.setTextSize(10);
        nowLabel.setLetterSpacing(0.25f);
        nowRow.addView(nowLabel, new LinearLayout.LayoutParams(
                0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        eq = new EqView(this);
        nowRow.addView(eq, new LinearLayout.LayoutParams(
                (int) (30 * density), (int) (14 * density)));
        LinearLayout.LayoutParams nlp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        nlp.topMargin = (int) (12 * density);
        root.addView(nowRow, nlp);
        nowLine = new TextView(this);
        nowLine.setTextColor(BODY);
        nowLine.setTextSize(14);
        nowLine.setMaxLines(2);
        nowLine.setEllipsize(TextUtils.TruncateAt.END);
        LinearLayout.LayoutParams hlp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        hlp.topMargin = (int) (5 * density);
        root.addView(nowLine, hlp);

        // ---- bottom readouts
        LinearLayout bottom = new LinearLayout(this);
        bottom.setOrientation(LinearLayout.HORIZONTAL);
        voiceCorner = corner("");
        bottom.addView(voiceCorner, new LinearLayout.LayoutParams(
                0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        dialCorner = corner("");
        dialCorner.setGravity(Gravity.RIGHT);
        bottom.addView(dialCorner, new LinearLayout.LayoutParams(
                0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        LinearLayout.LayoutParams btp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        btp.topMargin = (int) (14 * density);
        root.addView(bottom, btp);

        // the face lives in a frame so the SETUP drawer can
        // slide up over it (3.1)
        FrameLayout frame = new FrameLayout(this);
        frame.addView(root);
        setContentView(frame);
        setupDrawer = new SetupDrawer(this, frame);
        refreshFace();

        // 6.5: opening the app starts nothing. Off means
        // off — production begins at a press of play, and
        // not before (the 5.3 fill that opened with the
        // app is out, with the bare pipeline).
    }

    /** The drawer takes the back button while it is open
     *  (3.1 — one of its four ways away, with the backdrop,
     *  the handle and DONE). */
    @Override
    public void onBackPressed() {
        if (setupDrawer != null && setupDrawer.isOpen()) {
            setupDrawer.close();
            return;
        }
        super.onBackPressed();
    }

    /** The keys file picker's result (3.1): SETUP's drawer
     *  launched it from here; the result goes back to the
     *  drawer, which is still open behind the picker. */
    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode == REQ_KEYS_FILE && setupDrawer != null) {
            setupDrawer.onKeysFileResult(resultCode, data);
        }
    }

    private TextView corner(String text) {
        TextView tv = new TextView(this);
        tv.setText(text);
        tv.setTextColor(FAINT);
        tv.setTextSize(10);
        tv.setTypeface(Typeface.MONOSPACE);
        tv.setLetterSpacing(0.12f);
        return tv;
    }

    private TextView quietButton(String text) {
        TextView tv = new TextView(this);
        tv.setText(text);
        tv.setTextColor(FAINT);
        tv.setTextSize(10);
        tv.setLetterSpacing(0.25f);
        tv.setPadding(0, 8, 0, 8);
        return tv;
    }

    /** The bordered-button chrome from Ben's face design. */
    private void buttonChrome(TextView tv, int border, int bg, float density) {
        GradientDrawable d = new GradientDrawable();
        d.setCornerRadius(12 * density);
        d.setColor(bg);
        d.setStroke(Math.max(1, (int) density), border);
        tv.setBackground(d);
        tv.setPadding(0, (int) (13 * density), 0, (int) (13 * density));
    }

    /** The selected stop's box (Ben's design: the active channel
     *  sits in a tinted, bordered box). Rebuilt only on a change. */
    private GradientDrawable stopChrome(int strandColour, float density) {
        GradientDrawable d = new GradientDrawable();
        d.setCornerRadius(12 * density);
        d.setColor(Color.argb(26, Color.red(strandColour),
                Color.green(strandColour), Color.blue(strandColour)));
        d.setStroke(Math.max(1, (int) density), Color.argb(90,
                Color.red(strandColour), Color.green(strandColour),
                Color.blue(strandColour)));
        return d;
    }

    /** A stop's identity in the station's own terms: the
     *  strand name the registry, the boxes and the steer
     *  all key on — a built-in's strand key, a listener
     *  topic's own name. */
    private static String topicNameOf(Object key) {
        return key instanceof Integer
                ? Scout.STRANDS[((Integer) key).intValue()]
                : (String) key;
    }

    /** A stop's face label: the built-in's standing stop
     *  label, a listener topic's name in capitals. */
    private static String topicDisplayOf(Object key) {
        return key instanceof Integer
                ? StationState.TOPIC_STOPS[((Integer) key).intValue()]
                : ((String) key).toUpperCase();
    }

    private int topicColourOf(Object key) {
        return key instanceof Integer
                ? STRAND_COLOURS[((Integer) key).intValue()]
                : CUSTOM_COLOUR;
    }

    /** A topic's box (3.7): on, the topic feeds the stream
     *  and stands in the rotation. The same preference key
     *  the drawer's toggles wrote through 3.6
     *  ("strandEnabled:<name>", on by default) — the
     *  switch moved to the face, the key did not move. */
    private boolean boxOn(String name) {
        return getSharedPreferences("station", MODE_PRIVATE)
                .getBoolean("strandEnabled:" + name, true);
    }

    private void setBox(String name, boolean on) {
        getSharedPreferences("station", MODE_PRIVATE).edit()
                .putBoolean("strandEnabled:" + name, on).apply();
    }

    /**
     * (Re)build the stops row (3.7): the three built-in
     * topics in their standing order, then the listener's
     * own topics in shelf-file order — topics only; SYNC
     * is the radio and has no stop. Up to four stops the
     * row spreads across the face as it always has; past
     * that each stop takes its own width and the row
     * scrolls sideways. Each stop carries the two
     * controls: the BOX glyph at the stop's top-left —
     * a tap flips the topic's input switch and nothing
     * else; the stream is never interrupted by it — and
     * the stop itself, whose tap is a STEER: the service
     * is told the topic's name, and the stream turns to
     * it at the next story junction. A steer while the
     * engine is off is not recorded anywhere: there is
     * no stream to steer, and no lean to remember.
     */
    private void buildStops() {
        if (stopsRow == null) {
            return;
        }
        float density = getResources().getDisplayMetrics().density;
        stopsRow.removeAllViews();
        stopDots.clear();
        stopLabels.clear();
        stopBoxGlyphs.clear();
        stopCells.clear();
        stopKeys.clear();
        List<Object> keys = new ArrayList<Object>();
        // the built-in stops (5.0: the one built-in —
        // general news), then the listener's own topics
        for (int s = 0; s < Scout.STRANDS.length; s++) {
            keys.add(Integer.valueOf(s));
        }
        for (Topics.Topic t : Topics.load(this)) {
            keys.add(t.name);
        }
        boolean spread = keys.size() <= 4;
        for (Object key : keys) {
            final String name = topicNameOf(key);
            LinearLayout stop = new LinearLayout(this);
            stop.setOrientation(LinearLayout.VERTICAL);
            stop.setGravity(Gravity.CENTER);
            LinearLayout topRow = new LinearLayout(this);
            topRow.setOrientation(LinearLayout.HORIZONTAL);
            topRow.setGravity(Gravity.CENTER);
            TextView box = new TextView(this);
            box.setTextSize(13);
            box.setGravity(Gravity.CENTER);
            box.setPadding((int) (4 * density), 0,
                    (int) (4 * density), 0);
            box.setOnClickListener(new View.OnClickListener() {
                @Override
                public void onClick(View v) {
                    // the box: the input switch, flipped
                    // here and nowhere else — the service
                    // reads the same key on its next cycle,
                    // and the stream plays on either way
                    setBox(name, !boxOn(name));
                    refreshFace();
                }
            });
            topRow.addView(box);
            TextView dot = new TextView(this);
            dot.setText("\u25cf");
            dot.setTextSize(11);
            dot.setGravity(Gravity.CENTER);
            topRow.addView(dot);
            stop.addView(topRow);
            TextView label = new TextView(this);
            label.setText(topicDisplayOf(key));
            label.setTextSize(10);
            label.setGravity(Gravity.CENTER);
            label.setLetterSpacing(0.18f);
            label.setSingleLine(true);
            label.setEllipsize(TextUtils.TruncateAt.END);
            LinearLayout.LayoutParams llp = new LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT,
                    LinearLayout.LayoutParams.WRAP_CONTENT);
            llp.topMargin = (int) (6 * density);
            stop.addView(label, llp);
            stop.setOnClickListener(new View.OnClickListener() {
                @Override
                public void onClick(View v) {
                    // the button itself: a steer. The name
                    // is the topic's identity, for a built-in
                    // and a listener's topic alike.
                    if (StationState.running) {
                        Intent i = serviceIntent(StationState.ACTION_DIAL);
                        i.putExtra("topic", name);
                        startService(i);
                    }
                    refreshFace();
                }
            });
            stopsRow.addView(stop, spread
                    ? new LinearLayout.LayoutParams(
                            0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f)
                    : new LinearLayout.LayoutParams(
                            (int) (84 * density),
                            LinearLayout.LayoutParams.WRAP_CONTENT));
            stopDots.add(dot);
            stopLabels.add(label);
            stopBoxGlyphs.add(box);
            stopCells.add(stop);
            stopKeys.add(key);
        }
        // the chrome is repainted by the next refreshFace,
        // as it is whenever the playing topic changes
        lastPlayingKey = null;
    }

    /** The drawer's topics changed (3.2): a new topic's
     *  button — or a removal — lands on the face at once. */
    public void onTopicsChanged() {
        buildStops();
        refreshFace();
    }

    /** The corner's text (6.1): the service's live voice
     *  note — what is actually being listened to — read
     *  off StationState when the face is built and again
     *  at every refresh. While no note stands (at rest,
     *  before the service has published, and after a
     *  stop's reset) the corner says OFF AIR: nothing is
     *  being listened to. The engine preference is never
     *  consulted here — 6.0 painted the corner once from
     *  it and froze, so the corner read DEVICE VOICE
     *  while Harper spoke; Ben caught it by ear and
     *  ruled the fix (2026-12-19): "making the indicator
     *  show what's actually being listened to." A chosen
     *  engine that is loading, not ready, or fallen back
     *  shows the service's own note for exactly that. */
    private static String cornerVoiceText() {
        String v = orEmpty(StationState.voiceLine);
        return v.length() > 0 ? v : "OFF AIR";
    }

    private void refreshFace() {
        boolean playingNow = StationState.playing;
        // the topic whose block is playing, as the service
        // publishes it from the block machine (3.7): a
        // strand name, matched back to its stop here; a
        // name with no stop on the row (a topic removed
        // while its block plays out) lights nothing
        String playingName = orEmpty(StationState.playingTopic);
        Object playingKey = null;
        for (Object key : stopKeys) {
            if (topicNameOf(key).equals(playingName)) {
                playingKey = key;
                break;
            }
        }
        int colour = playingKey != null
                ? topicColourOf(playingKey) : HOME_COLOUR;
        String status = orEmpty(StationState.status);
        statusLine.setText((playingNow ? "\u25cf " : "\u25cb ")
                + (status.length() > 0 ? status
                        : (StationState.running ? "TUNING" : "OFF AIR")));
        statusLine.setTextColor(playingNow ? colour : FAINT);
        modeLine.setText(playingKey != null
                ? topicDisplayOf(playingKey) + " \u2014 NOW PLAYING"
                : "THE FULL MIX");
        nowLine.setText(orEmpty(StationState.headline));
        cap.setText(cornerVoiceText());
        String voice = orEmpty(StationState.voiceLine);
        voiceCorner.setText("VOICE \u2014 " + (voice.length() > 0 ? voice
                : ("phonon".equals(getSharedPreferences("voice", MODE_PRIVATE)
                        .getString("engine", "device")) ? "PHONON" : "DEVICE")));
        dialCorner.setText("PLAYING \u2014 " + (playingKey != null
                ? topicDisplayOf(playingKey) : "THE FULL MIX"));
        // the living dial (2.4): the face is up while the station
        // runs unpaused — he wakes at the play press and is the
        // pause; the arc runs fast while production works and
        // slow while he speaks; the mouth reads the voice level
        boolean faceUp = StationState.running && !"PAUSED".equals(status);
        boolean arcFast = "GATHERING".equals(status) || "WRITING".equals(status)
                || "WRITER WAITING".equals(status);
        ring.setState(StationState.running, faceUp, playingNow, arcFast,
                colour, StationState.voiceLevel);
        // a new headline is a story starting: the grin flash
        String hl = orEmpty(StationState.headline);
        if (faceUp && hl.length() > 0 && !hl.equals(lastHeadline)) {
            ring.flashHappy();
        }
        lastHeadline = hl;
        eq.setPlaying(playingNow);
        float density = getResources().getDisplayMetrics().density;
        for (int s = 0; s < stopKeys.size(); s++) {
            Object key = stopKeys.get(s);
            String name = topicNameOf(key);
            boolean active = key.equals(playingKey);
            int keyColour = topicColourOf(key);
            boolean on = boxOn(name);
            stopDots.get(s).setTextColor(active ? keyColour : DOT_OFF);
            stopDots.get(s).setShadowLayer(active ? 9 : 0, 0, 0,
                    active ? keyColour : 0);
            stopLabels.get(s).setTextColor(active ? INK
                    : (on ? LABEL_OFF : Color.rgb(56, 60, 66)));
            // the box glyph: the input switch's face —
            // ticked and lit in the topic's colour while
            // the topic feeds the stream, empty and quiet
            // while it is off
            TextView glyph = stopBoxGlyphs.get(s);
            glyph.setText(on ? "\u2611" : "\u2610");
            glyph.setTextColor(on ? keyColour : LABEL_OFF);
            if (!playingName.equals(lastPlayingKey)) {
                stopCells.get(s).setBackground(active
                        ? stopChrome(keyColour, density) : null);
                stopCells.get(s).setPadding((int) (6 * density),
                        (int) (10 * density), (int) (6 * density),
                        (int) (10 * density));
            }
        }
        lastPlayingKey = playingName;
    }

    @Override
    protected void onResume() {
        super.onResume();
        ring.setUiActive(true);
        eq.setUiActive(true);
        // the shelf's table may have moved while the face
        // was away (an edit in a file manager lands too)
        buildStops();
        if (setupDrawer != null) {
            setupDrawer.hostResumed();
        }
        refreshFace();
        ticker.postDelayed(tick, 200);
    }

    @Override
    protected void onPause() {
        ticker.removeCallbacks(tick);
        ring.setUiActive(false);
        eq.setUiActive(false);
        if (setupDrawer != null) {
            setupDrawer.hostPaused();
        }
        super.onPause();
    }

    /**
     * The NOW SPEAKING equaliser (Ben's face design): four small
     * bars beside the label, driven by the host's real voice
     * level — the same signal the mouth rides. At rest, or on
     * the device-TTS fallback where no level reaches the face,
     * the bars sit low and still. Its loop runs only while the
     * voice sounds and the UI is up.
     */
    private static class EqView extends android.view.View {
        private final Paint bp = new Paint(Paint.ANTI_ALIAS_FLAG);
        private final Handler h = new Handler(Looper.getMainLooper());
        private boolean playing = false;
        private boolean uiActive = false;
        private boolean loopOn = false;
        private final Runnable loop = new Runnable() {
            @Override
            public void run() {
                if (!loopOn) return;
                invalidate();
                h.postDelayed(this, 110);
            }
        };

        EqView(android.content.Context ctx) {
            super(ctx);
            bp.setColor(Color.rgb(167, 139, 250));
        }

        void setPlaying(boolean p) {
            playing = p;
            sync();
        }

        void setUiActive(boolean a) {
            uiActive = a;
            sync();
        }

        private void sync() {
            boolean want = playing && uiActive;
            if (want && !loopOn) {
                loopOn = true;
                h.post(loop);
            } else if (!want && loopOn) {
                loopOn = false;
                h.removeCallbacks(loop);
                invalidate();
            }
        }

        @Override
        protected void onDetachedFromWindow() {
            loopOn = false;
            h.removeCallbacks(loop);
            super.onDetachedFromWindow();
        }

        @Override
        protected void onDraw(Canvas canvas) {
            super.onDraw(canvas);
            float dp = getResources().getDisplayMetrics().density;
            float maxH = getHeight();
            float barW = 2.5f * dp, gap = 3f * dp;
            float total = 4 * barW + 3 * gap;
            float x = (getWidth() - total) / 2f;
            long now = android.os.SystemClock.uptimeMillis();
            float lvl = playing
                    ? Math.min(1f, StationState.voiceLevel * 3.0f) : 0f;
            for (int i = 0; i < 4; i++) {
                float frac = 0.14f;
                if (playing) {
                    double wob = 0.65 + 0.35 * Math.sin(now / 130.0 + i * 1.7);
                    frac = Math.max(0.14f, (float) (lvl * wob));
                }
                float bh = Math.max(2f * dp, maxH * frac);
                bp.setAlpha(playing ? 235 : 90);
                canvas.drawRoundRect(x, maxH - bh, x + barW, maxH,
                        1f * dp, 1f * dp, bp);
                x += barW + gap;
            }
        }
    }
}
