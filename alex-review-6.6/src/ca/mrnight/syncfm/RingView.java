package ca.mrnight.syncfm;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.RadialGradient;
import android.graphics.RectF;
import android.graphics.Shader;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.view.View;

/**
 * The living dial (sync fm 2.4, Item B — the port of Ben's
 * approved face mock-up, artifact sync-fm-face-mock-up, his
 * verdict 2026-12-17: "I love it.").
 *
 * The Instrument's dial, drawn whole: tick ring, strand track,
 * the rotating state arc (fast while gathering, slow on air),
 * the pulse ring and glow — all centred on the dial itself —
 * and the raised centre disc that is the toggle.
 *
 * The centre glyph is the state. Stopped or paused: the play
 * triangle. Playing: Ben's pause-face — the pause bars at his
 * v3 glyph proportions (flat ends, a whisper of radius) with
 * only the mouth added. No drawn circle around the face: the
 * button is the circle (Ben's correction, 2026-12-17).
 *
 * While he is up, he lives (all Ben's mechanics, from the
 * mock-up as corrected):
 *  - blink: the EYES only shrink, by 80%, ~140 ms, every few
 *    seconds; the mouth never moves in a blink;
 *  - glance: the whole face drifts left or right, slowly,
 *    now and then, never clipped;
 *  - talk: the mouth rides StationState.voiceLevel — the
 *    host's real audio (Item A's hook, bridged in 2.4) —
 *    through the mock-up's reduced range (max openness scaled
 *    20% down). Level 0 — silence, pause, hold music — and
 *    the mouth rests as the smile: he does not sing the
 *    hold music;
 *  - happy: at a story start (MainActivity calls flashHappy
 *    when the headline changes) the eyes squash to 55% and
 *    spread wider apart for ~950 ms — the squint-and-spread
 *    of a grin.
 *
 * The view animates on its own 90 ms loop, and ONLY while the
 * station is running and the UI is up: stopped, detached, or
 * backgrounded, the loop halts and the dial is a still
 * drawing. A radio face must not burn battery standing still
 * (the standing drain defect is watched; the face is not
 * allowed to become part of it).
 */
public class RingView extends View {

    private static final int INK = Color.rgb(242, 244, 247);

    // ---- state handed in by the face (MainActivity.refreshFace)
    private boolean running = false;
    private boolean faceUp = false;
    private boolean playing = false;
    private boolean arcFast = false;
    private int strand = Color.rgb(167, 139, 250);
    private float levelTarget = 0f;
    private boolean uiActive = false;

    // ---- animation state
    private float levelSmooth = 0f;
    private float arcAngle = -90f;
    private long lastFrameMs = 0;
    private long wakeStartMs = -1;
    private boolean wasFaceUp = false;
    private long nextBlinkMs = 0;
    private long blinkStartMs = -1;
    private long nextGlanceMs = 0;
    private long glanceStartMs = -1;
    private float glanceFrom = 0f, glanceTo = 0f, glanceDx = 0f;
    private long happyStartMs = -1;

    private final Paint p = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final RectF oval = new RectF();
    private final Path smilePath = new Path();
    private RadialGradient discGradient = null;
    private RadialGradient glowGradient = null;
    private float gradientKey = -1f;
    private int gradientStrand = -1;

    private final Handler anim = new Handler(Looper.getMainLooper());
    private boolean animRunning = false;
    private final Runnable animTick = new Runnable() {
        @Override
        public void run() {
            if (!animRunning) return;
            stepAnimations();
            invalidate();
            anim.postDelayed(this, 90);
        }
    };

    public RingView(Context ctx) {
        super(ctx);
    }

    public void setState(boolean runningNow, boolean faceUpNow,
                         boolean playingNow, boolean arcFastNow,
                         int strandColour, float voiceLevel) {
        running = runningNow;
        faceUp = faceUpNow;
        playing = playingNow;
        arcFast = arcFastNow;
        strand = strandColour;
        levelTarget = voiceLevel;
        if (faceUp && !wasFaceUp) {
            wakeStartMs = SystemClock.uptimeMillis();
            long now = wakeStartMs;
            nextBlinkMs = now + 1800;
            nextGlanceMs = now + 3200;
        }
        if (!faceUp) levelTarget = 0f;
        wasFaceUp = faceUp;
        syncAnimLoop();
        invalidate();
    }

    /** A story just started: the grin flash (~950 ms). */
    public void flashHappy() {
        if (!faceUp) return;
        happyStartMs = SystemClock.uptimeMillis();
    }

    /** MainActivity's onResume/onPause: the face only animates
     *  while it can be seen. */
    public void setUiActive(boolean active) {
        uiActive = active;
        syncAnimLoop();
    }

    private void syncAnimLoop() {
        boolean want = running && uiActive;
        if (want && !animRunning) {
            animRunning = true;
            lastFrameMs = SystemClock.uptimeMillis();
            anim.post(animTick);
        } else if (!want && animRunning) {
            animRunning = false;
            anim.removeCallbacks(animTick);
        }
    }

    @Override
    protected void onDetachedFromWindow() {
        animRunning = false;
        anim.removeCallbacks(animTick);
        super.onDetachedFromWindow();
    }

    // ------------------------------------------------------------ anim

    private void stepAnimations() {
        long now = SystemClock.uptimeMillis();
        float dt = Math.min(0.25f, (now - lastFrameMs) / 1000f);
        lastFrameMs = now;

        // the mouth reads the voice level on the face's own
        // 90 ms clock, straight from the shared state (2.5
        // mouth-sync fix) — not via the face's 200 ms refresh,
        // whose staleness trailed the voice
        if (faceUp) levelTarget = StationState.voiceLevel;

        // the arc: a revolution per 2.2 s gathering, per 9 s on air
        float revPerSec = arcFast ? (360f / 2.2f) : (360f / 9f);
        arcAngle = (arcAngle + revPerSec * dt) % 360f;

        // the mouth chases the host's level (mock-up lerp)
        levelSmooth += (levelTarget - levelSmooth) * 0.45f;
        if (levelSmooth < 0.001f && levelTarget == 0f) levelSmooth = 0f;

        if (faceUp) {
            // blink scheduling
            if (blinkStartMs < 0 && now >= nextBlinkMs) blinkStartMs = now;
            if (blinkStartMs > 0 && now - blinkStartMs > 300) {
                blinkStartMs = -1;
                nextBlinkMs = now + 2400 + (long) (Math.random() * 2600);
            }
            // glance scheduling: out ~1.1 s, hold, back ~0.9 s
            if (glanceStartMs < 0 && now >= nextGlanceMs) {
                glanceStartMs = now;
                glanceFrom = glanceDx;
                float mag = (float) (0.05 + Math.random() * 0.0375);
                glanceTo = (Math.random() < 0.5 ? -1 : 1) * mag;
            }
            if (glanceStartMs > 0) {
                float t = (now - glanceStartMs) / 1000f;
                if (t < 1.1f) {
                    glanceDx = lerp(glanceFrom, glanceTo, easeInOut(t / 1.1f));
                } else if (t < 2.0f) {
                    glanceDx = glanceTo;
                } else if (t < 2.9f) {
                    glanceDx = lerp(glanceTo, 0f, easeInOut((t - 2.0f) / 0.9f));
                } else {
                    glanceDx = 0f;
                    glanceStartMs = -1;
                    nextGlanceMs = now + 3800 + (long) (Math.random() * 3400);
                }
            }
            if (happyStartMs > 0 && now - happyStartMs > 950) happyStartMs = -1;
        }
    }

    private static float lerp(float a, float b, float t) {
        return a + (b - a) * t;
    }

    private static float easeInOut(float t) {
        return t < 0.5f ? 2 * t * t : 1 - (float) Math.pow(-2 * t + 2, 2) / 2;
    }

    /** Blink curve: 1 → 0.2 → 1 across ~300 ms (an 80% shrink). */
    private float blinkScale(long now) {
        if (blinkStartMs < 0) return 1f;
        float t = (now - blinkStartMs) / 300f;
        if (t >= 1f) return 1f;
        float depth = t < 0.4f ? (t / 0.4f) : (1f - (t - 0.4f) / 0.6f);
        return 1f - 0.8f * depth;
    }

    /** Happy envelope: 0 → 1 → 0 across the 950 ms flash. */
    private float happyEnv(long now) {
        if (happyStartMs < 0) return 0f;
        float t = (now - happyStartMs) / 950f;
        if (t >= 1f) return 0f;
        return (float) Math.sin(Math.PI * Math.min(1f, t));
    }

    /** Wake pop: 0.6 → 1.08 → 1 across 550 ms. */
    private float wakeScale(long now) {
        if (wakeStartMs < 0) return 1f;
        float t = (now - wakeStartMs) / 550f;
        if (t >= 1f) return 1f;
        if (t < 0.6f) return lerp(0.6f, 1.08f, easeInOut(t / 0.6f));
        return lerp(1.08f, 1f, (t - 0.6f) / 0.4f);
    }

    // ------------------------------------------------------------ draw

    @Override
    protected void onDraw(Canvas c) {
        super.onDraw(c);
        long now = SystemClock.uptimeMillis();
        float dp = getResources().getDisplayMetrics().density;
        float S = Math.min(getWidth(), getHeight());
        float cx = getWidth() / 2f, cy = getHeight() / 2f;
        int sr = Color.red(strand), sg = Color.green(strand), sb = Color.blue(strand);

        if (gradientKey != S || gradientStrand != strand) {
            gradientKey = S;
            gradientStrand = strand;
            discGradient = new RadialGradient(cx, cy - 0.12f * S, 0.42f * S,
                    new int[]{Color.rgb(26, 26, 34), Color.rgb(16, 16, 21),
                            Color.rgb(11, 11, 15)},
                    new float[]{0f, 0.58f, 1f}, Shader.TileMode.CLAMP);
            glowGradient = new RadialGradient(cx, cy, 0.54f * S,
                    new int[]{Color.argb(64, sr, sg, sb), Color.argb(0, sr, sg, sb)},
                    new float[]{0f, 1f}, Shader.TileMode.CLAMP);
        }

        // ---- glow (the mock-up's ambient wash, centred on the dial)
        p.setStyle(Paint.Style.FILL);
        p.setShader(glowGradient);
        p.setAlpha(faceUp ? 255 : 90);
        c.drawCircle(cx, cy, 0.54f * S, p);
        p.setShader(null);
        p.setAlpha(255);

        // ---- pulse ring (alive only; breathes on a 2.6 s cycle)
        if (faceUp) {
            double ph = (now % 2600) / 2600.0 * Math.PI * 2;
            float pulseR = 0.487f * S * (1f + 0.03f * (float) Math.sin(ph));
            p.setStyle(Paint.Style.STROKE);
            p.setStrokeWidth(1f * dp);
            p.setColor(Color.argb(40 + (int) (30 * (0.5 + 0.5 * Math.sin(ph))),
                    sr, sg, sb));
            c.drawCircle(cx, cy, pulseR, p);
        }

        // ---- bezel hairline + tick ring (60 ticks, major every 5)
        p.setStyle(Paint.Style.STROKE);
        p.setStrokeWidth(1f * dp);
        p.setColor(Color.argb(20, 255, 255, 255));
        c.drawCircle(cx, cy, 0.49f * S, p);
        for (int i = 0; i < 60; i++) {
            boolean major = i % 5 == 0;
            double a = Math.toRadians(i * 6 - 90);
            float r1 = (major ? 0.455f : 0.465f) * S;
            float r2 = 0.485f * S;
            p.setStrokeWidth((major ? 1.3f : 0.9f) * dp);
            p.setColor(major ? Color.argb(110, sr, sg, sb)
                    : Color.argb(30, 255, 255, 255));
            c.drawLine(cx + (float) Math.cos(a) * r1, cy + (float) Math.sin(a) * r1,
                    cx + (float) Math.cos(a) * r2, cy + (float) Math.sin(a) * r2, p);
        }

        // ---- strand track ring
        p.setStrokeWidth(1.5f * dp);
        p.setColor(Color.argb(70, sr, sg, sb));
        c.drawCircle(cx, cy, 0.425f * S, p);

        // ---- the active arc (while the station is up)
        if (running && faceUp) {
            oval.set(cx - 0.425f * S, cy - 0.425f * S,
                    cx + 0.425f * S, cy + 0.425f * S);
            p.setStrokeWidth(2.5f * dp);
            p.setStrokeCap(Paint.Cap.ROUND);
            p.setColor(Color.argb(235, sr, sg, sb));
            c.drawArc(oval, arcAngle, 87f, false, p);
            p.setStrokeCap(Paint.Cap.BUTT);
        }

        // ---- the disc (the button itself)
        float discR = 0.405f * S;
        p.setStyle(Paint.Style.FILL);
        p.setShader(discGradient);
        c.drawCircle(cx, cy, discR, p);
        p.setShader(null);
        p.setStyle(Paint.Style.STROKE);
        p.setStrokeWidth(1f * dp);
        p.setColor(Color.argb(38, 255, 255, 255));
        c.drawCircle(cx, cy, discR, p);
        p.setColor(Color.argb(16, 255, 255, 255));
        c.drawCircle(cx, cy, discR - 9 * dp, p);

        // ---- the glyph
        // the face box: the mock-up's 80-on-184, carried to the disc
        float faceBox = discR * 2 * (80f / 184f);
        float u = faceBox / 36f;
        p.setStyle(Paint.Style.FILL);
        p.setColor(INK);

        if (!faceUp) {
            // the play triangle (mock-up path proportions)
            float triBox = discR * 2 * (52f / 184f);
            float tw = 18.7f / 36f * triBox;
            float th = 23f / 36f * triBox;
            Path tri = new Path();
            float x0 = cx - tw / 2 + 0.008f * S; // optical centring
            tri.moveTo(x0, cy - th / 2);
            tri.lineTo(x0, cy + th / 2);
            tri.lineTo(x0 + tw, cy);
            tri.close();
            c.drawPath(tri, p);
            return;
        }

        // ---- the pause-face
        c.save();
        c.translate(glanceDx * faceBox, 0);
        float ws = wakeScale(now);
        c.scale(ws, ws, cx, cy);

        float eyeCy = cy - 3.5f * u;
        float eyeScaleY = blinkScale(now) * (1f - 0.45f * happyEnv(now));
        float spread = 2.2f * u * happyEnv(now);
        float barW = 3.6f * u, barH = 12.5f * u, barRx = 0.5f * u;
        float gapHalf = 2.7f * u;

        // eyes: the pause bars — blink and happy act here, and
        // only here; the mouth is never in this transform
        c.save();
        c.scale(1f, eyeScaleY, cx, eyeCy);
        p.setStyle(Paint.Style.FILL);
        p.setColor(INK);
        c.drawRoundRect(cx - gapHalf - barW - spread, eyeCy - barH / 2,
                cx - gapHalf - spread, eyeCy + barH / 2, barRx, barRx, p);
        c.drawRoundRect(cx + gapHalf + spread, eyeCy - barH / 2,
                cx + gapHalf + barW + spread, eyeCy + barH / 2, barRx, barRx, p);
        c.restore();

        // the mouth: the talking ellipse over the resting smile.
        // The range is the mock-up's, with its max scaled 20%
        // down (Ben): ry runs 0.8u (rest) to 4.96u (full).
        // The gain maps conversational speech RMS (~0.1–0.3)
        // onto that range; tune on the phone, not here.
        float open = Math.min(1f, levelSmooth * 3.2f);
        float ry = (0.8f + open * (4.96f - 0.8f)) * u;
        boolean talking = ry > 1.4f * u;
        smilePath.reset();
        smilePath.moveTo(cx - 5.8f * u, cy + 6.2f * u);
        smilePath.quadTo(cx, cy + 11.8f * u, cx + 5.8f * u, cy + 6.2f * u);
        p.setStyle(Paint.Style.STROKE);
        p.setStrokeWidth(1.7f * u);
        p.setStrokeCap(Paint.Cap.BUTT);
        p.setColor(INK);
        p.setAlpha(talking ? 38 : 255);
        c.drawPath(smilePath, p);
        if (talking) {
            p.setStyle(Paint.Style.FILL);
            p.setAlpha(255);
            oval.set(cx - 4.2f * u, cy + 6.9f * u - ry,
                    cx + 4.2f * u, cy + 6.9f * u + ry);
            c.drawOval(oval, p);
        }
        p.setAlpha(255);
        c.restore();
    }
}
