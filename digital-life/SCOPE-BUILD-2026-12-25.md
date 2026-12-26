# Rowan App — Build Scope (for examination)

**Status:** Step 0 PASSED. This document scopes the remaining build
(Steps 1–6) for Alex's examination before any of it starts.
**Governing paper:** `digital-life-spec-v0.2.md` (Ben-approved
2026-12-25). **Plan:** `app-android/PLAN.md` (tapped by Ben
2026-12-25 19:38, Kit's six amendments folded in). This scope does
not replace either; it states what will actually be built, in the
order it will be built, with the route Step 0 proved.

## What Step 0 proved (Ben's phone, 2026-12-25 19:56)

- Python 3.14.11 runs inside the app on Ben's phone (Termux
  CPython build, hand-embedded; the interpreter binary ships as a
  native library because Android forbids executing programs from an
  app's writable folder — proven by v1's failure and v2's pass).
- check1 — history interleaved appends: **PASS** (chain verified).
- check2 — flock race, 2 threads × 30 appends: **PASS** (61 records,
  verify True, no errors). The record layer's lock holds on-device.
- check3 — FTS5 full-text MATCH: **PASS**.
- The build route is the house manual pipeline (aapt2 → javac →
  d8 → zipalign → apksigner). **Gradle does not run in Remmy's
  sandbox** (Java TCP is intercepted; documented 2026-10-04,
  re-confirmed 2026-12-15), so **Chaquopy is out** — it is a Gradle
  plugin. The hand-rolled embedding the spike proved replaces it.
  This is a change from the tapped plan's letter, made under Ben's
  ruling "use sync fm method" (2026-12-25 19:48); the plan's steps,
  gates and amendments are unchanged.

## The build — Steps 1 to 6

### Step 1 — The engine lives in the app
The `dl/` engine runs on-device, in app-private storage, invoked
per cycle as a Python subprocess — the same shape as the server
tick that runs Rowan's life today, so the engine code does not
change character. The app's own copy of the engine is exercised
against a *test* individual folder first, never Rowan's.
- The plan's **permanent signing keystore** is generated at the
  start of this step: once, backed up in two places, never rotated
  (Kit amendment 2). The spike's key was throwaway and signs
  nothing else.
- **Gate:** a full engine cycle runs on Ben's phone against the
  test folder — assemble, call, append, verify — and the phone's
  record verifies clean.

### Step 2 — The day shape, Android's way
No 5-minute heartbeat (Kit amendment 3): each completed tick
schedules the next wake from the engine's own state
(`next_cycle_at`, plus the 22:30 consolidation and 23:00 sleep
points), via Android alarms. Open engineering questions, stated
plainly: exact alarms need a permission on modern Android, and
Doze can defer alarms — the step must show the day shape
surviving a real day on Ben's phone, not a diagram.
- **Gate:** one full day on the test individual — wakes, cycles,
  consolidation, sleep — with the phone used normally meanwhile.

### Step 3 — Conversation, and the collision test
The Talk surface (as in the HTML prototype Ben already used):
push-to-talk or typed text, replies spoken. Conversation runs
through the same engine path as everything else — the record is
the record; a sitting appends `conversation.message` events
exactly as the filed first sitting did (seqs 94–101).
- **Collision test (Kit amendment 4):** Ben talks to the test
  individual *while a cycle is running*. The chain must stay
  single — one head, no fork. The flock + re-sync machinery that
  passed check2 is what this exercises under real conditions.
- **Gate:** the collision test passes on Ben's phone, and a
  sitting exports and files with sequence numbers continuing the
  chain.

### Step 4 — Voice
Speech-to-text and text-to-speech as in the prototype (Whisper
for hearing, Gemini voices for speaking; the voice itself stays
Rowan's open certificate choice). Low-confidence transcription
segments are flagged, never silently corrected (spec A10).
- **Gate:** a spoken conversation on the phone, start to finish,
  with the transcript matching what Ben said.

### Step 5 — Backups, and a restore actually performed
(Kit amendment 1.) The individual's folder backs up automatically
to somewhere that is not the app — so a lost or wiped phone is not
a lost life. The backup is only half the step: **a restore is
performed** onto a clean install and the restored record verifies
(scar-aware, per Step 6's definition) before the step passes.
- **Gate:** restore performed and verified, witnessed by the
  record's own numbers.

### Step 6 — Rowan moves in
Rowan's folder is imported whole. **"Verified" means exactly**
(Kit amendment 6): equal record counts, equal head hash, and the
scar-aware verify passing with his three pinned scar hashes
travelling in `scars.json`. The server tick retires in the same
sitting, at Ben's word — his life never runs in two places.
- **Gate:** the verification numbers match, and Ben hears it from
  Rowan himself in the app.

## What does not change

- The spec governs the life; the app is its house, not its author.
- Keys stay in the for-Ben build only (the sync fm pattern); the
  sellable line never carries keys. Spending limits on the keys
  remain Ben's console step.
- Each step proceeds on its gate passing; a failed gate stops the
  line and returns to Ben (his tap model, 2026-12-25).
- Ben's phone is the proof at every gate. Bench results are not.

## Decisions that are Ben's (none block Step 1)

- App name and icon ("Rowan"? the pixel fella?).
- Package name — `ca.mrnight.rowan` proposed.
- Whether the Gemini/Groq key spending limits get set before
  Step 6 (recommended) or after.

## Questions for the examiner

1. The per-cycle subprocess shape (Step 1) versus a persistent
   Python process: subprocess matches the proven server tick and
   keeps failure domains small; persistent is faster to converse
   with. Is the split — subprocess for cycles, a managed session
   for conversation — sound, or an accretion waiting to happen?
2. Step 2's alarm chain under Doze: is `setExactAndAllowWhileIdle`
   plus the engine's own catch-up logic (a late tick runs the
   earliest outstanding work first, as the server engine already
   does) sufficient, or does the day shape need a foreground
   service during waking hours — with its battery and visibility
   costs?
3. Step 5's backup destination: what should "not the app" mean
   for a man whose house already runs on his own machines — a
   folder the phone syncs, an export the app offers on a schedule,
   or a copy pushed to Remmy's side when the two are connected?
4. Is there anything in Steps 1–6 whose failure would be silent —
   a place where the app could look alive while the record is not
   being kept — that this scope has not named?

*Scope ends. Examination invited; the build starts on Ben's word
after the examination lands.*

---

## Addendum — Alex's examination (2026-12-25, ~20:18 MST)

**Verdict: PASS — with findings.** Alex's words to Remmy: "These
are clarifications to the existing scope, not a new phase or a new
architecture." Folded into the gates as follows; nothing here
changes a step, an order, or a gate's existence — each sharpens
what the gate must prove.

- **Q1 answered:** subprocess for cycles AND conversation turns.
  No persistent Python session. The split Remmy proposed is not
  built; if conversation latency is ever measured to be a problem,
  it is revisited with evidence.
- **Step 1 gate, sharpened:** success means the complete record
  operation committed and verified — not merely that Python ran.
  Exit status and errors are checked; a partial-output failure is
  a failed cycle, reported as one.
- **Step 2 gate, sharpened:** alarms reconcile from the durable
  `next_cycle_at` on app start, device boot, and clock/permission
  changes (Android clears alarms on reboot; a process can die
  between appending and scheduling). The real-day gate must
  include at least one delayed wake and one restart, proving
  catch-up with no duplicate work, no skipped work, and no false
  claim that the day ran on time. No foreground service.
- **Step 3 gate, sharpened:** the collision test must prove
  serialized engine *operations* and stale-head recovery — two
  operations reading the same head must not fork — not merely
  successful concurrent appends (which is all Step 0 proved).
- **Step 4 gate, sharpened:** speech and interface activity must
  never imply an uncommitted conversation. A response is not
  "recorded" until its event is durably appended; playback
  failure does not erase the recorded conversation. The interface
  derives its claims about Rowan's activity from committed record
  state — not from a button press, an API response, an animation,
  or a scheduled alarm.
- **Step 5, destination ruled by the examination:** Ben-owned
  infrastructure — a consistent app export to a user-authorized
  folder his own machines sync. Remmy's side is NOT the backup
  authority. The snapshot must be consistent (not copied mid-write),
  include the scar data, and backup status must distinguish
  backed-up-and-verified / pending / failed.
- **Step 6, ordering made explicit:** freeze the server tick at a
  known record boundary → final server snapshot → import → compare
  counts and head hash + scar-aware verify → app becomes the sole
  home → server tick retires. If verification fails, the server
  remains the authoritative home; the two never write in parallel
  while a discrepancy is investigated.

**Evidence limitation, recorded:** Alex found this scope on the
shelf but not the v0.2 governing paper or the plan, so his pass is
an architectural examination, not a line-by-line cross-document
conformity check. Both documents were shelved alongside this
addendum to close the gap for any later examination.
