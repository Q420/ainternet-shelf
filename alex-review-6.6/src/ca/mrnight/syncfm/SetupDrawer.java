package ca.mrnight.syncfm;

import android.animation.Animator;
import android.animation.AnimatorListenerAdapter;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.database.Cursor;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.net.Uri;
import android.provider.OpenableColumns;
import android.provider.Settings;
import android.os.Handler;
import android.os.Looper;
import android.text.InputType;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.view.animation.PathInterpolator;
import android.widget.AdapterView;
import android.widget.ArrayAdapter;
import android.widget.Button;
import android.widget.EditText;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.Spinner;
import android.widget.TextView;

import java.util.ArrayList;
import java.util.List;

/**
 * SETUP as the slide-up drawer (3.1, Ben's Live Synthesis
 * theme): a black scrim at 65% over the live face, a
 * #121218 panel sliding up from the bottom on his curve
 * (cubic-bezier 0.22, 1, 0.36, 1 — ~320 ms in, the scrim
 * fading over ~280 ms), 26 dp rounded top corners, the
 * 40x4 handle pill, DONE. The panel wraps its contents
 * up to ~85% of the screen and scrolls inside past that.
 * Backdrop, handle, DONE and the Android back button all
 * put it away; the station plays on behind it.
 *
 * 5.2 (2026-12-19): the drawer's INSIDE is rebuilt to
 * Ben's cleaned page (sync-fm-setup-page.html — his
 * redesign of the SETUP representation, sent 14:37 and
 * adopted at his word "Please use this"; the rebuild
 * ruled by his "Yep" of 14:38, confirmed 14:51). His
 * header (SYNC FM · SETUP, his subtitle, his intro
 * line), his numbered section cards — 01 · VOICE,
 * 02 · WRITER API KEYS, 03 · STATION TOPICS,
 * 04 · HISTORY & FILE ACCESS — each header carrying
 * its current-setting status line at the right, his
 * subheads, his rewritten copy throughout. The host
 * voices stand as a grouped grid by family; the guest
 * voice folds into VOICE as a nested dropdown (a
 * select: Same as host + the 28 voices, grouped),
 * no longer its own section of cards.
 *
 * FUNCTION IS NOT REDESIGNED: every control keeps its
 * 5.1 behaviour — the same SharedPreferences keys, the
 * same save-on-tap and applies-when rules, voice tap =
 * choose + fetch-if-needed + preview, the guest stored
 * as kokoroSid2 (-1 = same as host), the keys file
 * picker launching from MainActivity with its result
 * landing back here, the lane diagnostic, the shelf
 * grant flow, ADD TOPIC through Topics with its status
 * lines, topic removal, the register readout (count +
 * last 40, the app's format), the model/download state
 * lines, and the open/close behaviour above. Where his
 * page compresses a status line away, the 5.1 line
 * stands in the nearest equivalent place (named in the
 * 5.2 build report).
 *
 * 6.0 (2026-12-19): the engine is Phonon and the voice
 * is Harper — labelling and the voice area only, per
 * the scope paper's guardrail (no UI redesign). The
 * KOKORO button reads PHONON; the model line speaks
 * Phonon; the download is the 65 MB essentials; the
 * 28-voice grid stands down to one static Harper cell
 * (Phonon carries one voice — no picker); the guest
 * fold keeps its place with the single honest entry,
 * same as host, and its select retires. The stored
 * kokoroSid2 pick retires with the voices it chose
 * between; nothing reads it now.
 *
 * 6.2 (2026-12-19): the picker (SYNC-FM-6.2-SCOPE-
 * 2026-12-19 §1.3). The single Harper cell stands
 * down; the VOICE section carries Ben's picked 32 in
 * three groups — Female, Male, Characters — in the
 * grid shape of his page. A tap picks, and fetches
 * if the voice is not here yet (the 5.2 preview does
 * not return: the pick lands at the next segment the
 * engine renders, and that landing is the audition).
 * The guest fold offers the same 32 under "Same as
 * host"; the picks live in the "voice" preferences
 * as PhononVoices' catalogue ids (phononHost /
 * phononGuest), and the bulletin carries the guest
 * again in the service. The engine buttons, the
 * essentials download and every other section are
 * untouched.
 */
public class SetupDrawer {

    // Ben's tokens — the panel is #121218, fields sit on
    // #0f0f13, violet carries every pick; 5.2 adds his
    // cleaned page's own tokens: surface #191920, muted
    // #a1a1aa, and the white-9% hairline.
    private static final int BG = Color.rgb(9, 9, 11);           // obsidian #09090b
    private static final int PANEL = Color.rgb(18, 18, 24);      // drawer #121218
    private static final int SURFACE = Color.rgb(25, 25, 32);    // #191920
    private static final int ACCENT = Color.rgb(139, 92, 246);   // violet #8b5cf6
    private static final int GLOW = Color.rgb(167, 139, 250);    // violet glow #a78bfa
    private static final int DEEP = Color.rgb(91, 33, 182);      // violet deep #5b21b6
    private static final int INK = Color.rgb(244, 244, 245);     // text #f4f4f5
    private static final int FAINT = Color.rgb(163, 163, 173);   // zinc-400
    private static final int MUTED = Color.rgb(161, 161, 170);   // his --muted #a1a1aa
    private static final int DIM = Color.rgb(113, 113, 122);     // zinc-500
    private static final int FIELD_BG = Color.rgb(15, 15, 19);   // surface #0f0f13
    private static final int LINE = Color.argb(23, 255, 255, 255); // white 9%

    // the 28-voice tables stood here through 5.3
    // (names, grades, families): retired with Kokoro
    // at 6.0 — Phonon carries one voice, Harper, whose
    // id and name live in PhononFiles

    private final MainActivity host;
    private final float density;
    private final FrameLayout overlay;
    private final View scrim;
    private final LinearLayout panel;
    private final ScrollView scroll;
    private boolean open = false;
    private boolean animating = false;

    private EditText groqField;
    private EditText openrouterField;
    private EditText nvidiaField;
    private Button diagBtn;
    private TextView diagView;
    private StatusView keysFileLine;
    private Button keysFileBtn;
    private StatusView shelfLine;
    private Button shelfBtn;
    private Button deviceBtn;
    private Button phononBtn;
    private StatusView modelLine;
    private Button downloadBtn;
    /** The picker's cells (6.2): the 32 voices of
     *  PhononVoices, built once — the host cells in
     *  their three groups, the guest cells under the
     *  fold — and repainted by refreshVoiceRows on
     *  the drawer's tick. */
    private LinearLayout[] hostCells;
    private TextView[] hostCaps;
    private LinearLayout[] guestCells;
    private TextView[] guestCaps;
    private LinearLayout sameHostCell;
    /** The guest voice (6.2): a nested fold inside
     *  VOICE offering the same 32 under "Same as
     *  host" — the standing default. The pick rides
     *  the bulletin, the designated guest segment. */
    private TextView guestHeader;
    private LinearLayout guestBody;
    private boolean guestOpen = false;
    /** The listener's own topics (3.2): the add form's
     *  field and status line, and the box the custom
     *  list is rebuilt into on every refresh. */
    private EditText topicNameField;
    private TextView topicAddLine;
    private LinearLayout customTopicsBox;
    private TextView registerView;
    private Section secVoice;
    private Section secKeys;
    private Section secTopics;
    private Section secHistory;
    /** The two halves of the HISTORY & FILE ACCESS
     *  header line, kept by their own refreshes and
     *  joined by refreshHistoryMeta(). */
    private String registerMeta = "No stories told yet";
    private String shelfMeta = "shelf not linked";
    private final Handler ticker = new Handler(Looper.getMainLooper());
    private final Runnable tick = new Runnable() {
        @Override
        public void run() {
            refreshModelLine();
            refreshVoiceRows();
            refreshTopicRows();
            refreshCustomTopics();
            refreshKeysFileLine();
            refreshShelfLine();
            ticker.postDelayed(this, 1000);
        }
    };

    private int dp(float v) {
        return (int) (v * density);
    }

    public SetupDrawer(MainActivity host, FrameLayout parent) {
        this.host = host;
        density = host.getResources().getDisplayMetrics().density;
        SharedPreferences lanes = host.getSharedPreferences("lanes", Context.MODE_PRIVATE);

        // ---- the overlay: scrim + panel over the live face
        overlay = new FrameLayout(host);
        overlay.setVisibility(View.GONE);
        scrim = new View(host);
        scrim.setBackgroundColor(Color.argb(166, 0, 0, 0));   // black 65%
        scrim.setAlpha(0f);
        overlay.addView(scrim, new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT,
                FrameLayout.LayoutParams.MATCH_PARENT));
        scrim.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                close();
            }
        });

        panel = new LinearLayout(host);
        panel.setOrientation(LinearLayout.VERTICAL);
        GradientDrawable panelBg = new GradientDrawable();
        panelBg.setColor(PANEL);
        float r26 = 26 * density;
        panelBg.setCornerRadii(new float[]{
                r26, r26, r26, r26, 0, 0, 0, 0});
        panel.setBackground(panelBg);
        panel.setElevation(24 * density);
        FrameLayout.LayoutParams plp = new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT,
                FrameLayout.LayoutParams.WRAP_CONTENT);
        plp.gravity = Gravity.BOTTOM;
        overlay.addView(panel, plp);

        // the top border, at white 10% — a hairline riding
        // just under the rounded corners
        View topEdge = new View(host);
        topEdge.setBackgroundColor(Color.argb(26, 255, 255, 255));
        LinearLayout.LayoutParams tep = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, Math.max(1, (int) density));
        tep.leftMargin = (int) (26 * density);
        tep.rightMargin = (int) (26 * density);
        panel.addView(topEdge, tep);

        scroll = new ScrollView(host);
        scroll.setFillViewport(false);
        panel.addView(scroll, new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT));

        LinearLayout content = new LinearLayout(host);
        content.setOrientation(LinearLayout.VERTICAL);
        content.setPadding(dp(20), dp(20), dp(20), dp(36));
        scroll.addView(content);

        // ---- the handle (his 40x4 pill; a tap puts the drawer away)
        TextView handle = new TextView(host);
        GradientDrawable handleBg = new GradientDrawable();
        handleBg.setColor(Color.argb(38, 255, 255, 255));   // white 15%
        handleBg.setCornerRadius(999f);
        handle.setBackground(handleBg);
        LinearLayout.LayoutParams hnp = new LinearLayout.LayoutParams(
                dp(40), dp(4));
        hnp.gravity = Gravity.CENTER_HORIZONTAL;
        hnp.bottomMargin = dp(22);
        content.addView(handle, hnp);
        handle.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                close();
            }
        });

        // ---- his header (5.2): the eyebrow, his subtitle, DONE
        LinearLayout header = new LinearLayout(host);
        header.setOrientation(LinearLayout.HORIZONTAL);
        header.setGravity(Gravity.TOP);
        LinearLayout titleCol = new LinearLayout(host);
        titleCol.setOrientation(LinearLayout.VERTICAL);
        TextView title = new TextView(host);
        title.setText("SYNC FM · SETUP");
        title.setTextColor(INK);
        title.setTextSize(10);
        title.setTypeface(Typeface.MONOSPACE, Typeface.BOLD);
        title.setLetterSpacing(0.15f);
        titleCol.addView(title);
        TextView subtitle = new TextView(host);
        subtitle.setText("Configure the station's voice, writing and content.");
        subtitle.setTextColor(DIM);
        subtitle.setTextSize(12);
        LinearLayout.LayoutParams sbp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.WRAP_CONTENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        sbp.topMargin = dp(3);
        titleCol.addView(subtitle, sbp);
        header.addView(titleCol, new LinearLayout.LayoutParams(
                0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        Button done = new Button(host);
        done.setText("DONE");
        done.setTextSize(10);
        done.setTypeface(Typeface.MONOSPACE, Typeface.BOLD);
        done.setLetterSpacing(0.12f);
        done.setTextColor(FAINT);
        GradientDrawable doneBg = new GradientDrawable();
        doneBg.setColor(Color.argb(5, 255, 255, 255));
        doneBg.setCornerRadius(8 * density);
        doneBg.setStroke(Math.max(1, (int) density), LINE);
        done.setBackground(doneBg);
        done.setPadding(dp(12), dp(7), dp(12), dp(7));
        header.addView(done, new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.WRAP_CONTENT,
                LinearLayout.LayoutParams.WRAP_CONTENT));
        done.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                close();
            }
        });
        content.addView(header);

        // ---- his intro line
        TextView intro = new TextView(host);
        intro.setText("Your station is already configured. Open a section "
                + "to change a setting; the short status lines show what "
                + "is currently in use.");
        intro.setTextColor(MUTED);
        intro.setTextSize(13);
        LinearLayout.LayoutParams inp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        inp.topMargin = dp(20);
        inp.bottomMargin = dp(6);
        content.addView(intro, inp);

        // ---------------- his four section cards (5.2)
        secVoice = addSection(content, "01 · VOICE", true);
        secKeys = addSection(content, "02 · WRITER API KEYS", true);
        secTopics = addSection(content, "03 · STATION TOPICS", true);
        secHistory = addSection(content, "04 · HISTORY & FILE ACCESS", false);
        LinearLayout voiceBody = secVoice.body;
        LinearLayout keysBody = secKeys.body;
        LinearLayout topicBody = secTopics.body;
        LinearLayout histBody = secHistory.body;

        // ================= 01 · VOICE
        voiceBody.addView(note("Choose which speech engine reads the "
                + "station. Phonon speaks in the voice picked "
                + "below; the guest voice folds in at the end of "
                + "this section."));

        LinearLayout engineRow = new LinearLayout(host);
        engineRow.setOrientation(LinearLayout.HORIZONTAL);
        deviceBtn = engineButton("DEVICE VOICE");
        phononBtn = engineButton("PHONON");
        LinearLayout.LayoutParams half = new LinearLayout.LayoutParams(
                0, dp(48), 1f);
        half.rightMargin = dp(5);
        engineRow.addView(deviceBtn, half);
        LinearLayout.LayoutParams half2 = new LinearLayout.LayoutParams(
                0, dp(48), 1f);
        half2.leftMargin = dp(5);
        engineRow.addView(phononBtn, half2);
        LinearLayout.LayoutParams erp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        erp.topMargin = dp(12);
        erp.bottomMargin = dp(12);
        voiceBody.addView(engineRow, erp);
        deviceBtn.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                setEngine("device");
            }
        });
        phononBtn.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                setEngine("phonon");
            }
        });

        modelLine = statusLine();
        voiceBody.addView(modelLine.root);

        voiceBody.addView(note("The engine choice takes effect the next "
                + "time the station starts. If Phonon fails, the device "
                + "voice carries the programme and the face reports "
                + "the fallback."));

        downloadBtn = actionButton("DOWNLOAD ESSENTIALS · 65 MB", true);
        voiceBody.addView(downloadBtn);
        downloadBtn.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                PhononVoice.startDownload(host);
                refreshModelLine();
            }
        });

        voiceBody.addView(subhead("Host voice"));
        voiceBody.addView(note("Thirty-two voices stand in the "
                + "catalogue — ten women, ten men, and the "
                + "character bench. In this build every one of "
                + "them rides inside the app — a pick is taken "
                + "from the build itself, speaks from the next "
                + "segment the station renders, and lives "
                + "on the shelf from then on."));

        // ---- the picker (6.2): the 32 in three groups,
        // two cells to a row in his page's grid shape —
        // the name over the voice's standing state. The
        // cells are built once here and repainted by
        // refreshVoiceRows on the tick.
        hostCells = new LinearLayout[PhononVoices.ROSTER.length];
        hostCaps = new TextView[PhononVoices.ROSTER.length];
        int group = -1;
        LinearLayout cellRow = null;
        for (int i = 0; i < PhononVoices.ROSTER.length; i++) {
            int g = Integer.parseInt(PhononVoices.ROSTER[i][2]);
            if (g != group) {
                group = g;
                voiceBody.addView(subhead(
                        PhononVoices.GROUP_LABELS[g]));
                cellRow = null;
            }
            if (cellRow == null) {
                cellRow = new LinearLayout(host);
                cellRow.setOrientation(LinearLayout.HORIZONTAL);
                LinearLayout.LayoutParams crp = new LinearLayout.LayoutParams(
                        LinearLayout.LayoutParams.MATCH_PARENT,
                        LinearLayout.LayoutParams.WRAP_CONTENT);
                crp.topMargin = dp(6);
                voiceBody.addView(cellRow, crp);
            }
            LinearLayout.LayoutParams clp = new LinearLayout.LayoutParams(
                    0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
            if (cellRow.getChildCount() > 0) {
                clp.leftMargin = dp(3);
            }
            cellRow.addView(voiceCell(i, true), clp);
            if (cellRow.getChildCount() == 2) {
                cellRow = null;
            }
        }
        if (cellRow != null && cellRow.getChildCount() == 1) {
            // an odd tail keeps the grid's shape, as the
            // single Harper cell's spacer did at 6.0
            LinearLayout.LayoutParams spp = new LinearLayout.LayoutParams(
                    0, 1, 1f);
            spp.leftMargin = dp(3);
            cellRow.addView(new View(host), spp);
        }

        // ---- the guest voice, folded into VOICE (6.2):
        // "Same as host" standing first — the standing
        // default — then the same 32, one to a row. The
        // pick rides the bulletin, the designated guest
        // segment, as it did through 5.3.
        LinearLayout guestWrap = new LinearLayout(host);
        guestWrap.setOrientation(LinearLayout.VERTICAL);
        LinearLayout.LayoutParams gwp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        gwp.topMargin = dp(12);
        voiceBody.addView(guestWrap, gwp);
        View guestRule = new View(host);
        guestRule.setBackgroundColor(LINE);
        guestWrap.addView(guestRule, new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, Math.max(1, (int) density)));
        guestHeader = new TextView(host);
        guestHeader.setTextColor(MUTED);
        guestHeader.setTextSize(12);
        guestHeader.setPadding(0, dp(11), 0, dp(2));
        guestWrap.addView(guestHeader);
        guestHeader.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                guestOpen = !guestOpen;
                paintGuest();
            }
        });
        guestBody = new LinearLayout(host);
        guestBody.setOrientation(LinearLayout.VERTICAL);
        guestWrap.addView(guestBody);
        guestBody.addView(note("The bulletin — the station's "
                + "short news segment — speaks in the guest "
                + "voice. Same as host is the standing default; "
                + "a pick that is not here yet fetches in the "
                + "tap, as a host pick does."));
        sameHostCell = new LinearLayout(host);
        sameHostCell.setOrientation(LinearLayout.VERTICAL);
        sameHostCell.setPadding(dp(9), dp(9), dp(9), dp(9));
        sameHostCell.setBackground(cardChrome(true));
        TextView sameName = new TextView(host);
        sameName.setText("Same as host");
        sameName.setTextColor(INK);
        sameName.setTextSize(11);
        sameName.setTypeface(Typeface.MONOSPACE, Typeface.BOLD);
        sameHostCell.addView(sameName);
        TextView sameCap = new TextView(host);
        sameCap.setText("The bulletin speaks in the host's voice");
        sameCap.setTextColor(DIM);
        sameCap.setTextSize(10);
        LinearLayout.LayoutParams scp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        scp.topMargin = dp(3);
        sameHostCell.addView(sameCap, scp);
        LinearLayout.LayoutParams shp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        shp.topMargin = dp(6);
        guestBody.addView(sameHostCell, shp);
        sameHostCell.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                PhononVoices.setGuestPick(host, "");
                refreshVoiceRows();
                paintGuest();
            }
        });
        guestCells = new LinearLayout[PhononVoices.ROSTER.length];
        guestCaps = new TextView[PhononVoices.ROSTER.length];
        for (int i = 0; i < PhononVoices.ROSTER.length; i++) {
            LinearLayout.LayoutParams grp = new LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT,
                    LinearLayout.LayoutParams.WRAP_CONTENT);
            grp.topMargin = dp(6);
            guestBody.addView(voiceCell(i, false), grp);
        }
        paintGuest();

        // ================= 02 · WRITER API KEYS
        keysBody.addView(note("The Writer needs at least one provider "
                + "key. Groq is enough to run; OpenRouter and NVIDIA "
                + "are optional standby lanes."));

        keysBody.addView(subhead("Keys file · optional"));
        keysBody.addView(note("Link one Markdown file containing a "
                + "labelled line for each provider, for example "
                + "Groq: \u2026, OpenRouter: \u2026 and NVIDIA: \u2026. The station "
                + "reads the keys from that file, and later edits are "
                + "picked up automatically."));

        keysFileBtn = actionButton("LINK KEYS FILE", false);
        keysBody.addView(keysFileBtn);
        keysFileBtn.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                Intent i = new Intent(Intent.ACTION_OPEN_DOCUMENT);
                i.addCategory(Intent.CATEGORY_OPENABLE);
                i.setType("*/*");
                i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION
                        | Intent.FLAG_GRANT_PERSISTABLE_URI_PERMISSION);
                host.startActivityForResult(i, MainActivity.REQ_KEYS_FILE);
            }
        });

        keysFileLine = statusLine();
        keysBody.addView(keysFileLine.root);

        keysBody.addView(subhead("Pasted keys · stored on this phone"));
        keysBody.addView(note("Leave a field blank to keep its saved "
                + "key. Enter a value only when adding or replacing a "
                + "key. A key in the linked file takes priority over "
                + "the pasted value."));

        groqField = addField(keysBody, "GROQ · REQUIRED LANE",
                lanes.contains("groq"));
        openrouterField = addField(keysBody, "OPENROUTER · OPTIONAL",
                lanes.contains("openrouter"));
        nvidiaField = addField(keysBody, "NVIDIA · OPTIONAL",
                lanes.contains("nvidia"));

        Button save = actionButton("SAVE KEYS", true);
        LinearLayout.LayoutParams svp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, dp(44));
        svp.topMargin = dp(18);
        keysBody.addView(save, svp);
        save.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                SharedPreferences.Editor e =
                        host.getSharedPreferences("lanes", Context.MODE_PRIVATE).edit();
                putIfTyped(e, "groq", groqField);
                putIfTyped(e, "openrouter", openrouterField);
                putIfTyped(e, "nvidia", nvidiaField);
                e.apply();
                close();
            }
        });

        keysBody.addView(subhead("Connection check"));
        keysBody.addView(note("Runs one traced call to the NVIDIA "
                + "lane. The readout reports only technical metadata: "
                + "key lengths, timings, counts and the call result. "
                + "It never displays a key, prompt or answer text."));

        diagBtn = actionButton("TEST NVIDIA LANE", false);
        keysBody.addView(diagBtn);
        diagBtn.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                runLaneDiagnostic();
            }
        });

        diagView = new TextView(host);
        diagView.setTextColor(FAINT);
        diagView.setTextSize(13);
        diagView.setTypeface(Typeface.MONOSPACE);
        LinearLayout.LayoutParams dgv = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        dgv.topMargin = dp(10);
        keysBody.addView(diagView, dgv);

        // ================= 03 · STATION TOPICS
        topicBody.addView(note("Topics determine what stories enter "
                + "the station's single stream. Their on/off switches "
                + "are on the station face."));

        topicBody.addView(infoBlock("Switch a topic on or off",
                "On: the topic contributes stories and takes its "
                + "turns. Off: it leaves the rotation. The stream "
                + "keeps playing either way."));
        topicBody.addView(infoBlock("Tap a topic's stop on the face",
                "The current story finishes, then that topic's block "
                + "plays. Afterward, the normal rotation resumes."));

        topicBody.addView(subhead("Add a topic"));
        topicBody.addView(note("Enter a name only. The station "
                + "gathers stories from its verified catalogue, using "
                + "the same sources as its built-in strands. You can "
                + "also add a feed link manually in topics.txt; topics "
                + "with their own feeds use those feeds."));

        // his add row: the name field and ADD side by side
        LinearLayout addRow = new LinearLayout(host);
        addRow.setOrientation(LinearLayout.HORIZONTAL);
        topicNameField = new EditText(host);
        topicNameField.setSingleLine(true);
        topicNameField.setInputType(InputType.TYPE_CLASS_TEXT
                | InputType.TYPE_TEXT_FLAG_NO_SUGGESTIONS);
        topicNameField.setTextColor(INK);
        topicNameField.setHintTextColor(DIM);
        topicNameField.setHint("e.g. Okanagan wildfires");
        topicNameField.setTextSize(14);
        GradientDrawable topicBg = new GradientDrawable();
        topicBg.setColor(FIELD_BG);
        topicBg.setCornerRadius(dp(9));
        topicBg.setStroke(Math.max(1, (int) density), DEEP);
        topicNameField.setBackground(topicBg);
        topicNameField.setPadding(dp(12), 0, dp(12), 0);
        LinearLayout.LayoutParams tfp = new LinearLayout.LayoutParams(
                0, dp(46), 1f);
        tfp.rightMargin = dp(7);
        addRow.addView(topicNameField, tfp);
        Button addTopicBtn = new Button(host);
        addTopicBtn.setText("ADD");
        addTopicBtn.setTextSize(10);
        addTopicBtn.setTypeface(Typeface.MONOSPACE, Typeface.BOLD);
        addTopicBtn.setLetterSpacing(0.07f);
        addTopicBtn.setTextColor(INK);
        addTopicBtn.setBackground(actionChrome(false));
        addTopicBtn.setPadding(dp(12), 0, dp(12), 0);
        addRow.addView(addTopicBtn, new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.WRAP_CONTENT, dp(46)));
        LinearLayout.LayoutParams arp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        arp.topMargin = dp(8);
        arp.bottomMargin = dp(6);
        topicBody.addView(addRow, arp);
        addTopicBtn.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                onAddTopic();
            }
        });

        // the add form's status line — every refusal and
        // confirmation from onAddTopic lands here, as it
        // did in 5.1 (his page has no slot for it; this is
        // its nearest equivalent place, under the form)
        topicAddLine = new TextView(host);
        topicAddLine.setTextColor(FAINT);
        topicAddLine.setTextSize(13);
        topicAddLine.setTypeface(Typeface.MONOSPACE);
        LinearLayout.LayoutParams tal = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        tal.topMargin = dp(4);
        topicBody.addView(topicAddLine, tal);

        topicBody.addView(subhead("Your topics"));
        customTopicsBox = new LinearLayout(host);
        customTopicsBox.setOrientation(LinearLayout.VERTICAL);
        topicBody.addView(customTopicsBox, new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT));

        // ================= 04 · HISTORY & FILE ACCESS
        histBody.addView(subheadFirst("Shared voice storage"));
        histBody.addView(note("Voice files can be stored in the "
                + Shelf.SHELF_FOLDER + " folder, visible in your "
                + "file manager. Download them once and future "
                + "installations of sync fm can find them there, even "
                + "if the app is deleted."));
        histBody.addView(note("Grant file access before downloading "
                + "voices. Without access, voice files stay inside "
                + "the app and are removed when the app is deleted."));

        shelfBtn = actionButton("GRANT FILE ACCESS", false);
        histBody.addView(shelfBtn);
        shelfBtn.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                try {
                    Intent i = new Intent(
                            Settings.ACTION_MANAGE_APP_ALL_FILES_ACCESS_PERMISSION);
                    i.setData(Uri.parse("package:" + host.getPackageName()));
                    host.startActivity(i);
                } catch (Exception e) {
                    try {
                        host.startActivity(new Intent(
                                Settings.ACTION_MANAGE_ALL_FILES_ACCESS_PERMISSION));
                    } catch (Exception ignored) {}
                }
            }
        });

        shelfLine = statusLine();
        histBody.addView(shelfLine.root);

        histBody.addView(subhead("Story history"));
        histBody.addView(note("The station keeps a numbered record of "
                + "stories it has told. A story in this history is "
                + "not told again."));
        registerView = new TextView(host);
        registerView.setTextColor(MUTED);
        registerView.setTextSize(12);
        registerView.setTypeface(Typeface.MONOSPACE);
        registerView.setLineSpacing(0f, 1.6f);
        GradientDrawable storyBg = new GradientDrawable();
        storyBg.setColor(FIELD_BG);
        storyBg.setCornerRadius(dp(9));
        storyBg.setStroke(Math.max(1, (int) density), LINE);
        registerView.setBackground(storyBg);
        registerView.setPadding(dp(11), dp(11), dp(11), dp(11));
        LinearLayout.LayoutParams rgp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        rgp.topMargin = dp(10);
        histBody.addView(registerView, rgp);

        // ---------------- his footer: the credit, the build line
        TextView credit = new TextView(host);
        credit.setText("Hold music while the station gathers and "
                + "writes: \u201CAirport Lounge\u201D by Kevin MacLeod, "
                + "licensed under CC-BY 4.0.");
        credit.setTextColor(DIM);
        credit.setTextSize(11);
        LinearLayout.LayoutParams crp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        crp.topMargin = dp(22);
        crp.leftMargin = dp(2);
        crp.rightMargin = dp(2);
        content.addView(credit, crp);

        TextView buildLine = new TextView(host);
        buildLine.setText("BUILD 6.6 · VERSION 6.6.0");
        buildLine.setTextColor(Color.rgb(82, 82, 91));
        buildLine.setTextSize(10);
        buildLine.setTypeface(Typeface.MONOSPACE, Typeface.BOLD);
        buildLine.setLetterSpacing(0.15f);
        LinearLayout.LayoutParams blp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        blp.topMargin = dp(15);
        blp.leftMargin = dp(2);
        blp.rightMargin = dp(2);
        content.addView(buildLine, blp);

        parent.addView(overlay);
        // cap the panel at ~85% of the screen once measured;
        // below that it wraps its contents, as his page does
        final int maxPanel = (int) (0.85f
                * host.getResources().getDisplayMetrics().heightPixels);
        scroll.getViewTreeObserver().addOnGlobalLayoutListener(
                new android.view.ViewTreeObserver.OnGlobalLayoutListener() {
                    @Override
                    public void onGlobalLayout() {
                        if (scroll.getHeight() > maxPanel) {
                            ViewGroup.LayoutParams lp = scroll.getLayoutParams();
                            lp.height = maxPanel;
                            scroll.setLayoutParams(lp);
                        }
                    }
                });
        refreshEngineButtons();
        refreshVoiceRows();
        refreshTopicRows();
        refreshCustomTopics();
        refreshRegister();
        refreshModelLine();
        refreshKeysFileLine();
        refreshShelfLine();
    }

    /** Slide the drawer up over the face (his curve, ~320 ms;
     *  the scrim fades over ~280 ms). The station plays on. */
    public void open() {
        if (open || animating) {
            return;
        }
        // the listener file's template is written here, on the
        // settings surface — file work belongs in SETUP, never
        // in the service's doorway (wake lean, 2026-12-16)
        Prefs.ensureTemplate(host);
        open = true;
        animating = true;
        overlay.setVisibility(View.VISIBLE);
        panel.post(new Runnable() {
            @Override
            public void run() {
                panel.setTranslationY(panel.getHeight());
                panel.animate()
                        .translationY(0f)
                        .setDuration(320)
                        .setInterpolator(new PathInterpolator(0.22f, 1f, 0.36f, 1f))
                        .setListener(new AnimatorListenerAdapter() {
                            @Override
                            public void onAnimationEnd(Animator a) {
                                animating = false;
                            }
                        })
                        .start();
                scrim.animate().alpha(1f).setDuration(280).start();
            }
        });
        refreshModelLine();
        refreshShelfLine();
        refreshRegister();
        refreshCustomTopics();
        ticker.postDelayed(tick, 1000);
    }

    /** Put the drawer away — backdrop, handle, DONE and the
     *  Android back button all land here. */
    public void close() {
        if (!open || animating) {
            return;
        }
        open = false;
        animating = true;
        ticker.removeCallbacks(tick);
        scrim.animate().alpha(0f).setDuration(240).start();
        panel.animate()
                .translationY(panel.getHeight())
                .setDuration(300)
                .setInterpolator(new PathInterpolator(0.22f, 1f, 0.36f, 1f))
                .setListener(new AnimatorListenerAdapter() {
                    @Override
                    public void onAnimationEnd(Animator a) {
                        animating = false;
                        overlay.setVisibility(View.GONE);
                    }
                })
                .start();
    }

    public boolean isOpen() {
        return open;
    }

    /** The host is leaving the foreground: the drawer's
     *  ticker rests, as the page's did on pause. */
    public void hostPaused() {
        ticker.removeCallbacks(tick);
    }

    public void hostResumed() {
        if (open) {
            refreshModelLine();
            refreshShelfLine();
            refreshRegister();
            ticker.postDelayed(tick, 1000);
        }
    }

    /** The keys file picker's result, carried from
     *  MainActivity's onActivityResult: the link is taken
     *  exactly as the page took it, and the drawer — still
     *  open behind the picker — shows the result line. */
    public void onKeysFileResult(int resultCode, Intent data) {
        if (resultCode == android.app.Activity.RESULT_OK
                && data != null && data.getData() != null) {
            Uri uri = data.getData();
            try {
                host.getContentResolver().takePersistableUriPermission(uri,
                        Intent.FLAG_GRANT_READ_URI_PERMISSION);
            } catch (Exception ignored) {}
            host.getSharedPreferences(LaneKeys.PREFS, Context.MODE_PRIVATE).edit()
                    .putString(LaneKeys.PREF_URI, uri.toString()).apply();
            refreshKeysFileLine();
        }
    }

    /**
     * The lane diagnostic (2.8): the key shapes land in the
     * readout at once; the traced call runs on its own thread —
     * it makes its own connection and touches no station state —
     * and the readout fills in when it returns.
     */
    private void runLaneDiagnostic() {
        diagBtn.setEnabled(false);
        StringBuilder sb = new StringBuilder("LANE KEYS (shape only)");
        for (String line : LaneDiagnostic.keyShapeLines(LaneKeys.load(host))) {
            sb.append('\n').append(line);
        }
        sb.append("\n\nNVIDIA LANE TEST\ncall: running…");
        diagView.setText(sb.toString());
        new Thread(new Runnable() {
            @Override
            public void run() {
                final String report =
                        LaneDiagnostic.runDiagnostic(host);
                host.runOnUiThread(new Runnable() {
                    @Override
                    public void run() {
                        diagView.setText(report);
                        diagBtn.setEnabled(true);
                    }
                });
            }
        }, "syncfm-diagnostic").start();
    }

    private void refreshShelfLine() {
        if (shelfLine == null) {
            return;
        }
        if (Shelf.shelfGranted()) {
            shelfLine.text.setText("Shelf linked · "
                    + Shelf.shelfDir().getAbsolutePath());
            shelfMeta = "shelf linked";
            shelfBtn.setVisibility(View.GONE);
        } else {
            shelfLine.text.setText("Shelf not linked · the voice will "
                    + "live inside this app and be deleted with it.");
            shelfMeta = "shelf not linked";
            shelfBtn.setVisibility(View.VISIBLE);
        }
        refreshHistoryMeta();
    }

    private void refreshKeysFileLine() {
        if (keysFileLine == null) {
            return;
        }
        if (!LaneKeys.isLinked(host)) {
            keysFileLine.text.setText("No keys file linked. The pasted "
                    + "keys below are in use.");
            setSummary(secKeys, "Pasted keys in use");
            keysFileBtn.setText("LINK KEYS FILE");
            return;
        }
        keysFileBtn.setText("CHANGE KEYS FILE");
        String name = "keys file";
        try {
            String uri = host.getSharedPreferences(LaneKeys.PREFS, Context.MODE_PRIVATE)
                    .getString(LaneKeys.PREF_URI, "");
            Cursor c = host.getContentResolver().query(Uri.parse(uri),
                    null, null, null, null);
            if (c != null) {
                int idx = c.getColumnIndex(OpenableColumns.DISPLAY_NAME);
                if (idx >= 0 && c.moveToFirst()) {
                    name = c.getString(idx);
                }
                c.close();
            }
        } catch (Exception ignored) {}
        String[] src = LaneKeys.sources(host);
        String[] labels = {"Groq", "OpenRouter", "NVIDIA"};
        StringBuilder sb = new StringBuilder("Linked: ").append(name).append(" — ");
        for (int i = 0; i < 3; i++) {
            if (i > 0) {
                sb.append(" · ");
            }
            sb.append(labels[i]).append(": ");
            sb.append("file".equals(src[i]) ? "from file"
                    : "saved".equals(src[i]) ? "saved below" : "missing");
        }
        keysFileLine.text.setText(sb.toString());
        setSummary(secKeys, "Keys file linked");
    }

    /** The HISTORY & FILE ACCESS header line (his page:
     *  "158 stories told · shelf linked") — the register
     *  count and the shelf state, joined. */
    private void refreshHistoryMeta() {
        setSummary(secHistory, registerMeta + " · " + shelfMeta);
    }

    /** A collapsible section card in his page's shape: a
     *  bordered card whose header carries the numbered
     *  title at the left, the current-setting status line
     *  at the right, and his +/− fold mark; the body sits
     *  under a hairline while the card stands open. VOICE,
     *  WRITER API KEYS and STATION TOPICS open with the
     *  page; HISTORY & FILE ACCESS starts folded, as his
     *  page has it. */
    private class Section {
        TextView metaView;
        TextView indicator;
        View hairline;
        LinearLayout body;
        String title;
        String meta = "";
        boolean open;

        Section(String title, boolean open) {
            this.title = title;
            this.open = open;
        }
    }

    private Section addSection(LinearLayout parent, String title,
            boolean open) {
        final Section s = new Section(title, open);
        LinearLayout card = new LinearLayout(host);
        card.setOrientation(LinearLayout.VERTICAL);
        card.setBackground(sectionChrome());
        LinearLayout.LayoutParams clp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        clp.topMargin = dp(10);
        parent.addView(card, clp);

        LinearLayout header = new LinearLayout(host);
        header.setOrientation(LinearLayout.HORIZONTAL);
        header.setGravity(Gravity.CENTER_VERTICAL);
        header.setPadding(dp(14), dp(15), dp(14), dp(15));
        card.addView(header);
        TextView titleView = new TextView(host);
        titleView.setText(title);
        titleView.setTextSize(11);
        titleView.setTextColor(INK);
        titleView.setTypeface(Typeface.MONOSPACE, Typeface.BOLD);
        titleView.setLetterSpacing(0.12f);
        header.addView(titleView, new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.WRAP_CONTENT,
                LinearLayout.LayoutParams.WRAP_CONTENT));
        s.metaView = new TextView(host);
        s.metaView.setTextSize(11);
        s.metaView.setTextColor(DIM);
        s.metaView.setGravity(Gravity.RIGHT);
        LinearLayout.LayoutParams mlp = new LinearLayout.LayoutParams(
                0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f);
        mlp.leftMargin = dp(12);
        header.addView(s.metaView, mlp);
        s.indicator = new TextView(host);
        s.indicator.setTextSize(17);
        s.indicator.setTextColor(DIM);
        LinearLayout.LayoutParams ilp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.WRAP_CONTENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        ilp.leftMargin = dp(12);
        header.addView(s.indicator, ilp);
        header.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                s.open = !s.open;
                paintSection(s);
            }
        });

        s.hairline = new View(host);
        s.hairline.setBackgroundColor(LINE);
        card.addView(s.hairline, new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                Math.max(1, (int) density)));

        s.body = new LinearLayout(host);
        s.body.setOrientation(LinearLayout.VERTICAL);
        s.body.setPadding(dp(14), dp(14), dp(14), dp(14));
        card.addView(s.body);
        paintSection(s);
        return s;
    }

    private void paintSection(Section s) {
        if (s == null) {
            return;
        }
        s.body.setVisibility(s.open ? View.VISIBLE : View.GONE);
        s.hairline.setVisibility(s.open ? View.VISIBLE : View.GONE);
        s.indicator.setText(s.open ? "\u2212" : "\uFF0B");
    }

    private void setSummary(Section s, String meta) {
        if (s == null || meta.equals(s.meta)) {
            return;
        }
        s.meta = meta;
        s.metaView.setText(meta);
    }

    /** His section card: white at 2% under a white-9%
     *  hairline border, 14 dp corners. */
    private GradientDrawable sectionChrome() {
        GradientDrawable d = new GradientDrawable();
        d.setColor(Color.argb(5, 255, 255, 255));
        d.setStroke(Math.max(1, (int) density), LINE);
        d.setCornerRadius(dp(14));
        return d;
    }

    /** His option card, at his cleaned page's own alphas:
     *  the picked one wears violet — border #8b5cf6 at
     *  50%, fill at 13%, white text; unpicked, his surface
     *  fill and hairline border. */
    private GradientDrawable cardChrome(boolean selected) {
        GradientDrawable d = new GradientDrawable();
        if (selected) {
            d.setColor(Color.argb(33, 139, 92, 246));
            d.setStroke(Math.max(1, (int) density), Color.argb(128, 139, 92, 246));
        } else {
            d.setColor(SURFACE);
            d.setStroke(Math.max(1, (int) density), LINE);
        }
        d.setCornerRadius(dp(10));
        return d;
    }

    /** His action button: surface fill, hairline border,
     *  10 dp corners; the primary wears his accent-soft
     *  fill and the 40% violet border. */
    private GradientDrawable actionChrome(boolean primary) {
        GradientDrawable d = new GradientDrawable();
        if (primary) {
            d.setColor(Color.argb(33, 139, 92, 246));
            d.setStroke(Math.max(1, (int) density), Color.argb(102, 139, 92, 246));
        } else {
            d.setColor(SURFACE);
            d.setStroke(Math.max(1, (int) density), LINE);
        }
        d.setCornerRadius(dp(10));
        return d;
    }

    private Button actionButton(String text, boolean primary) {
        Button b = new Button(host);
        b.setText(text);
        b.setTextSize(10);
        b.setTypeface(Typeface.MONOSPACE, Typeface.BOLD);
        b.setLetterSpacing(0.10f);
        b.setTextColor(INK);
        b.setBackground(actionChrome(primary));
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, dp(44));
        lp.topMargin = dp(9);
        b.setLayoutParams(lp);
        return b;
    }

    /** His status line: a violet dot and the standing
     *  state, on white at 6%, 9 dp corners. */
    private static class StatusView {
        final LinearLayout root;
        final TextView text;

        StatusView(LinearLayout root, TextView text) {
            this.root = root;
            this.text = text;
        }
    }

    private StatusView statusLine() {
        LinearLayout row = new LinearLayout(host);
        row.setOrientation(LinearLayout.HORIZONTAL);
        row.setGravity(Gravity.CENTER_VERTICAL);
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(Color.argb(15, 255, 255, 255));
        bg.setCornerRadius(dp(9));
        row.setBackground(bg);
        row.setPadding(dp(11), dp(10), dp(11), dp(10));
        View dot = new View(host);
        GradientDrawable dotBg = new GradientDrawable();
        dotBg.setShape(GradientDrawable.OVAL);
        dotBg.setColor(GLOW);
        dot.setBackground(dotBg);
        LinearLayout.LayoutParams dlp = new LinearLayout.LayoutParams(
                dp(7), dp(7));
        dlp.rightMargin = dp(8);
        row.addView(dot, dlp);
        TextView tv = new TextView(host);
        tv.setTextColor(MUTED);
        tv.setTextSize(12);
        row.addView(tv, new LinearLayout.LayoutParams(
                0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        lp.topMargin = dp(10);
        lp.bottomMargin = dp(10);
        row.setLayoutParams(lp);
        return new StatusView(row, tv);
    }

    /** His subhead: mono, letterspaced, muted, standing
     *  18 dp over what it names. */
    private TextView subhead(String text) {
        TextView tv = new TextView(host);
        tv.setText(text);
        tv.setTextColor(MUTED);
        tv.setTextSize(10);
        tv.setTypeface(Typeface.MONOSPACE, Typeface.BOLD);
        tv.setLetterSpacing(0.12f);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        lp.topMargin = dp(18);
        lp.bottomMargin = dp(8);
        tv.setLayoutParams(lp);
        return tv;
    }

    /** A subhead that opens a section body sits closer
     *  to the card's head (his first subhead in HISTORY
     *  & FILE ACCESS). */
    private TextView subheadFirst(String text) {
        TextView tv = subhead(text);
        LinearLayout.LayoutParams lp =
                (LinearLayout.LayoutParams) tv.getLayoutParams();
        lp.topMargin = dp(2);
        tv.setLayoutParams(lp);
        return tv;
    }

    private TextView note(String text) {
        TextView tv = new TextView(host);
        tv.setText(text);
        tv.setTextColor(MUTED);
        tv.setTextSize(13);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        lp.bottomMargin = dp(12);
        tv.setLayoutParams(lp);
        return tv;
    }

    /** His info block: a violet-ruled panel — a bold
     *  one-line head over a short plain explanation. */
    private LinearLayout infoBlock(String title, String body) {
        LinearLayout wrap = new LinearLayout(host);
        wrap.setOrientation(LinearLayout.HORIZONTAL);
        GradientDrawable bg = new GradientDrawable();
        bg.setColor(Color.argb(13, 255, 255, 255));
        bg.setCornerRadius(dp(8));
        wrap.setBackground(bg);
        View bar = new View(host);
        bar.setBackgroundColor(Color.argb(128, 139, 92, 246));
        wrap.addView(bar, new LinearLayout.LayoutParams(
                dp(2), LinearLayout.LayoutParams.MATCH_PARENT));
        LinearLayout col = new LinearLayout(host);
        col.setOrientation(LinearLayout.VERTICAL);
        col.setPadding(dp(11), dp(10), dp(11), dp(10));
        TextView head = new TextView(host);
        head.setText(title);
        head.setTextColor(INK);
        head.setTextSize(12);
        head.setTypeface(Typeface.DEFAULT_BOLD);
        col.addView(head);
        TextView p = new TextView(host);
        p.setText(body);
        p.setTextColor(MUTED);
        p.setTextSize(12);
        LinearLayout.LayoutParams pp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        pp.topMargin = dp(3);
        col.addView(p, pp);
        wrap.addView(col, new LinearLayout.LayoutParams(
                0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        lp.topMargin = dp(10);
        wrap.setLayoutParams(lp);
        return wrap;
    }

    private Button engineButton(String text) {
        Button b = new Button(host);
        b.setText(text);
        b.setTextSize(11);
        b.setTypeface(Typeface.MONOSPACE, Typeface.BOLD);
        b.setLetterSpacing(0.08f);
        return b;
    }

    private void setEngine(String engine) {
        host.getSharedPreferences("voice", Context.MODE_PRIVATE).edit()
                .putString("engine", engine).apply();
        refreshEngineButtons();
    }

    private void refreshEngineButtons() {
        String engine = host.getSharedPreferences("voice", Context.MODE_PRIVATE)
                .getString("engine", "device");
        paintEngineButton(deviceBtn, "device".equals(engine));
        paintEngineButton(phononBtn, "phonon".equals(engine));
        refreshVoiceMeta();
    }

    private void paintEngineButton(Button b, boolean selected) {
        b.setBackground(cardChrome(selected));
        b.setTextColor(INK);
    }

    /** The VOICE header line — the standing engine and
     *  voice: "Phonon · Harper", or the device voice. */
    private void refreshVoiceMeta() {
        if (secVoice == null) {
            return;
        }
        String engine = host.getSharedPreferences(
                "voice", Context.MODE_PRIVATE)
                .getString("engine", "device");
        setSummary(secVoice, "phonon".equals(engine)
                ? "Phonon · " + PhononVoices.nameOf(
                        PhononVoices.hostPick(host))
                : "Device voice");
    }

    /** One voice's cell in the picker (6.2): the name
     *  over its standing state, in the chrome the
     *  Harper cell wore. A tap picks the voice — and
     *  starts its fetch in the same tap when the voice
     *  is not here yet (Ben's law: download the voice
     *  he's trying to use, as he tries to use it). */
    private LinearLayout voiceCell(final int idx,
                                   final boolean hostSide) {
        final String id = PhononVoices.ROSTER[idx][1];
        LinearLayout cell = new LinearLayout(host);
        cell.setOrientation(LinearLayout.VERTICAL);
        cell.setPadding(dp(9), dp(9), dp(9), dp(9));
        cell.setBackground(cardChrome(false));
        TextView name = new TextView(host);
        name.setText(PhononVoices.ROSTER[idx][0]);
        name.setTextColor(INK);
        name.setTextSize(11);
        name.setTypeface(Typeface.MONOSPACE, Typeface.BOLD);
        cell.addView(name);
        TextView cap = new TextView(host);
        cap.setTextColor(DIM);
        cap.setTextSize(10);
        LinearLayout.LayoutParams cp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        cp.topMargin = dp(3);
        cell.addView(cap, cp);
        cell.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                if (hostSide) {
                    PhononVoices.setHostPick(host, id);
                } else {
                    PhononVoices.setGuestPick(host, id);
                }
                // the pick is set at once; a voice not
                // yet here starts its fetch in this tap
                PhononVoices.fetch(host, id);
                refreshVoiceRows();
                paintGuest();
            }
        });
        if (hostSide) {
            hostCells[idx] = cell;
            hostCaps[idx] = cap;
        } else {
            guestCells[idx] = cell;
            guestCaps[idx] = cap;
        }
        return cell;
    }

    /** One voice's standing state, in plain words —
     *  the same line on the host cells and the guest
     *  rows. */
    private String voiceStateLine(String id, boolean picked) {
        if (PhononVoices.isFetching(id)) {
            return "Fetching…";
        }
        if (PhononVoices.present(host, id)) {
            return picked ? "Picked · on the shelf"
                    : "On the shelf";
        }
        if (PhononVoices.assetStands(host, id)) {
            // 6.4 (Amendment 2): the voice rides in
            // this build — it stands ready before it
            // is ever picked and is adopted from the
            // payload at the tap; there is no
            // tap-to-download state for a roster voice
            return picked ? "Picked · ready in this build"
                    : "Ready in this build";
        }
        if (PhononVoices.fetchFailed(id)) {
            return "Fetch failed — tap to retry";
        }
        return "Not fetched — tap to fetch";
    }

    /** The picker's standing states (6.2), repainted
     *  on the drawer's tick from the live picks and
     *  the shelf: the picked voice wears the picked
     *  chrome on each side, and every caption says
     *  where its voice stands. */
    private void refreshVoiceRows() {
        if (hostCells != null) {
            String pick = PhononVoices.hostPick(host);
            for (int i = 0; i < PhononVoices.ROSTER.length; i++) {
                String id = PhononVoices.ROSTER[i][1];
                boolean picked = id.equals(pick);
                hostCells[i].setBackground(cardChrome(picked));
                hostCaps[i].setText(voiceStateLine(id, picked));
            }
        }
        if (guestCells != null) {
            String guest = PhononVoices.guestPick(host);
            sameHostCell.setBackground(cardChrome(guest.isEmpty()));
            for (int i = 0; i < PhononVoices.ROSTER.length; i++) {
                String id = PhononVoices.ROSTER[i][1];
                boolean picked = id.equals(guest);
                guestCells[i].setBackground(cardChrome(picked));
                guestCaps[i].setText(voiceStateLine(id, picked));
            }
        }
        refreshVoiceMeta();
    }

    /** The guest fold's face (6.2): the header names
     *  the standing guest — same as host, or the
     *  picked voice. */
    private void paintGuest() {
        if (guestHeader == null) {
            return;
        }
        String guest = PhononVoices.guestPick(host);
        guestHeader.setText((guestOpen ? "▾ " : "▸ ")
                + "Guest voice · currently "
                + (guest.isEmpty() ? "same as host"
                        : PhononVoices.nameOf(guest)));
        guestBody.setVisibility(guestOpen ? View.VISIBLE : View.GONE);
    }

    /** The STATION TOPICS header line (his page: "10
     *  topics configured") — the count of the listener's
     *  own topics standing in the list below. */
    private void refreshTopicRows() {
        int customs = Topics.load(host).size();
        setSummary(secTopics, customs == 0
                ? "No topics configured"
                : customs + (customs == 1 ? " topic configured"
                        : " topics configured"));
    }

    /** ADD TOPIC (3.3 — name-only; Ben's ruling, 2026-12-18
     *  14:12: "Name only would be ideal"): the name alone
     *  goes onto the shelf's topics.txt as a bare line, and
     *  the topic registers with the verified catalogue as
     *  its table and its name as the filter (3.5).
     *  A name that already exists is a no-op, said plainly
     *  in the status line; every refusal is said there too.
     *  Nothing is half-added. */
    private void onAddTopic() {
        // 6.4: no grant gate stands here anymore — the
        // add writes to the live home (the shelf when
        // granted, the private store when not), as
        // Topics rules it; the pilgrimage step is gone
        String clean = Topics.cleanName(
                topicNameField.getText().toString());
        if (clean.isEmpty()) {
            topicAddLine.setText("Give the topic a name first.");
            return;
        }
        if (Topics.nameClashes(clean)) {
            topicAddLine.setText("That name belongs to a built-in "
                    + "stop — pick another.");
            return;
        }
        if (Topics.findIn(Topics.load(host), clean) != null) {
            topicAddLine.setText(clean + " is already one of your "
                    + "topics — nothing added.");
            return;
        }
        if (Topics.addNameOnly(host, clean)) {
            topicAddLine.setText("Added: " + clean + " — it gathers "
                    + "from the verified catalogue, keeping the "
                    + "stories that carry its name. Its stop is "
                    + "on the face, with its own box beside it.");
            topicNameField.setText("");
            refreshCustomTopics();
            refreshTopicRows();
            host.onTopicsChanged();
        } else {
            topicAddLine.setText("The shelf would not take that — "
                    + "check the shelf grant.");
        }
    }

    /** How a topic's source reads in its list row (his
     *  page: "From catalogue"; a feed count for a topic
     *  with feeds of its own — a mixed topic registers
     *  its feeds, so the count is its source line, as
     *  the Identity Plan's §2 rules it). */
    private static String topicSourceLine(Topics.Topic t) {
        if (!t.feeds.isEmpty()) {
            return t.feeds.size() + (t.feeds.size() == 1
                    ? " feed" : " feeds");
        }
        return t.nameOnly ? "From catalogue" : "";
    }

    /** The custom list, rebuilt whole on every refresh:
     *  one row per topic in his page's list shape — the
     *  name, its source, and a Remove button — the rows
     *  divided by hairlines. The card here is a listing,
     *  not a control (3.7: a topic's switch is its box
     *  on the face). Removing a topic whose block is
     *  playing lets the block play out: the service's
     *  rotation drops its standing block on its next
     *  cycle, and a story being told is never cut. */
    private void refreshCustomTopics() {
        if (customTopicsBox == null) {
            return;
        }
        customTopicsBox.removeAllViews();
        // 6.4: the list reads the live home — the shelf
        // when granted, the private store when not; the
        // unlinked state this list used to report no
        // longer exists
        List<Topics.Topic> topics = Topics.load(host);
        if (topics.isEmpty()) {
            TextView line = new TextView(host);
            line.setText("None yet — yours will stand here.");
            line.setTextColor(FAINT);
            line.setTextSize(13);
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT,
                    LinearLayout.LayoutParams.WRAP_CONTENT);
            lp.topMargin = dp(10);
            customTopicsBox.addView(line, lp);
            return;
        }
        for (final Topics.Topic t : topics) {
            View rule = new View(host);
            rule.setBackgroundColor(LINE);
            customTopicsBox.addView(rule, new LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT,
                    Math.max(1, (int) density)));
            LinearLayout rowLine = new LinearLayout(host);
            rowLine.setOrientation(LinearLayout.HORIZONTAL);
            rowLine.setGravity(Gravity.CENTER_VERTICAL);
            rowLine.setPadding(0, dp(10), 0, dp(10));
            TextView name = new TextView(host);
            name.setText(t.name);
            name.setTextSize(13);
            name.setTextColor(INK);
            rowLine.addView(name, new LinearLayout.LayoutParams(
                    0, LinearLayout.LayoutParams.WRAP_CONTENT, 1f));
            TextView source = new TextView(host);
            source.setText(topicSourceLine(t));
            source.setTextSize(10);
            source.setTextColor(DIM);
            LinearLayout.LayoutParams sop = new LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.WRAP_CONTENT,
                    LinearLayout.LayoutParams.WRAP_CONTENT);
            sop.rightMargin = dp(9);
            rowLine.addView(source, sop);
            TextView remove = new TextView(host);
            remove.setText("Remove");
            remove.setTextSize(10);
            remove.setTypeface(Typeface.MONOSPACE, Typeface.BOLD);
            remove.setLetterSpacing(0.07f);
            remove.setTextColor(MUTED);
            remove.setGravity(Gravity.CENTER);
            remove.setBackground(actionChrome(false));
            remove.setPadding(dp(12), 0, dp(12), 0);
            rowLine.addView(remove, new LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.WRAP_CONTENT, dp(30)));
            remove.setOnClickListener(new View.OnClickListener() {
                @Override
                public void onClick(View v) {
                    if (Topics.removeTopic(host, t.name)) {
                        host.getSharedPreferences(
                                "station", Context.MODE_PRIVATE).edit()
                                .remove("strandEnabled:" + t.name)
                                .apply();
                        topicAddLine.setText("Removed: " + t.name + ".");
                        refreshCustomTopics();
                        refreshTopicRows();
                        host.onTopicsChanged();
                    } else {
                        topicAddLine.setText("The shelf would not "
                                + "take that removal.");
                    }
                }
            });
            customTopicsBox.addView(rowLine, new LinearLayout.LayoutParams(
                    LinearLayout.LayoutParams.MATCH_PARENT,
                    LinearLayout.LayoutParams.WRAP_CONTENT));
        }
    }

    private void refreshRegister() {
        if (registerView == null) {
            return;
        }
        List<String[]> told;
        try {
            told = new Producer(host).toldList();
        } catch (Throwable t) {
            // the readout is a settings-screen extra; a register
            // fault shows as an empty book, never a dead app
            told = new java.util.ArrayList<String[]>();
        }
        if (told.isEmpty()) {
            registerView.setText("Nothing told yet — the book is empty.");
            registerMeta = "No stories told yet";
            refreshHistoryMeta();
            return;
        }
        StringBuilder sb = new StringBuilder();
        sb.append(told.size()).append(
                told.size() == 1 ? " story told." : " stories told.");
        int from = Math.max(0, told.size() - 40);
        if (from > 0) {
            sb.append(" The last ").append(told.size() - from).append(":");
        }
        for (int i = from; i < told.size(); i++) {
            sb.append("\n").append(told.get(i)[0])
                    .append(" · ").append(told.get(i)[1]);
            String toldDate = told.get(i)[2];
            if (toldDate != null && !toldDate.isEmpty()) {
                sb.append(" · ").append(toldDate);
            }
        }
        registerView.setText(sb.toString());
        registerMeta = told.size()
                + (told.size() == 1 ? " story told" : " stories told");
        refreshHistoryMeta();
    }

    private void refreshModelLine() {
        boolean ready = PhononVoice.isModelReady(host);
        if (PhononVoice.downloading) {
            long pct = PhononVoice.essentialsPresentBytes(host) * 100
                    / PhononFiles.TOTAL_BYTES;
            modelLine.text.setText("Phonon: downloading the essentials… "
                    + pct + "% — several lanes at once. Keep this app "
                    + "open; it resumes where it left off.");
            downloadBtn.setVisibility(View.GONE);
        } else if (ready) {
            modelLine.text.setText("Phonon voice: downloaded and ready.");
            downloadBtn.setVisibility(View.GONE);
        } else if (PhononVoice.assetStands(host, "model.q8.gguf")) {
            // 6.4 (Amendment 2): the essentials ride in
            // this build — they are adopted from inside
            // the app at first start, and there is no
            // download to wait for or to tap
            modelLine.text.setText("Phonon: the essentials ride in "
                    + "this build — they are set up from inside the "
                    + "app at first start; nothing to download.");
            downloadBtn.setVisibility(View.GONE);
        } else if (PhononVoice.dlError.length() > 0) {
            modelLine.text.setText("Phonon: " + PhononVoice.dlError);
            downloadBtn.setText("DOWNLOAD ESSENTIALS · 65 MB");
            downloadBtn.setVisibility(View.VISIBLE);
        } else {
            long have = PhononVoice.essentialsPresentBytes(host);
            if (have > 0) {
                modelLine.text.setText("Phonon: partly downloaded ("
                        + (have / 1000000) + " of 65 MB) — the download "
                        + "resumes where it left off.");
            } else {
                modelLine.text.setText("Phonon: not downloaded yet. The "
                        + "essentials are 65 MB — the model and Harper's "
                        + "voice together.");
            }
            downloadBtn.setText("DOWNLOAD ESSENTIALS · 65 MB");
            downloadBtn.setVisibility(View.VISIBLE);
        }
    }

    /** A key field in his page's shape: his field label
     *  (mono, letterspaced, muted) over a field on
     *  #0f0f13 with the deep-violet border. The value is
     *  typed as a password; the hint says whether a key
     *  already stands saved. */
    private EditText addField(LinearLayout root, String label, boolean saved) {
        TextView tv = new TextView(host);
        tv.setText(label);
        tv.setTextColor(MUTED);
        tv.setTextSize(10);
        tv.setTypeface(Typeface.MONOSPACE, Typeface.BOLD);
        tv.setLetterSpacing(0.10f);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT,
                LinearLayout.LayoutParams.WRAP_CONTENT);
        lp.topMargin = dp(16);
        lp.bottomMargin = dp(6);
        root.addView(tv, lp);

        EditText et = new EditText(host);
        et.setSingleLine(true);
        et.setInputType(InputType.TYPE_CLASS_TEXT
                | InputType.TYPE_TEXT_VARIATION_PASSWORD
                | InputType.TYPE_TEXT_FLAG_NO_SUGGESTIONS);
        et.setTextColor(INK);
        et.setHintTextColor(DIM);
        GradientDrawable fieldBg = new GradientDrawable();
        fieldBg.setColor(FIELD_BG);
        fieldBg.setCornerRadius(dp(9));
        fieldBg.setStroke(Math.max(1, (int) density), DEEP);
        et.setBackground(fieldBg);
        et.setHint(saved ? "Saved — type to replace" : "Paste key");
        int p = dp(11);
        et.setPadding(p, p, p, p);
        root.addView(et);
        return et;
    }

    private void putIfTyped(SharedPreferences.Editor e, String name, EditText field) {
        String v = field.getText().toString().trim();
        if (v.length() > 0) {
            e.putString(name, v);
        }
    }

}
