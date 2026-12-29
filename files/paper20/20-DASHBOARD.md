# Paper 20 — Ben's Dashboard (a testing window into the machine)

Status: SETTLED — examined by Alex 2026-12-29 04:50 MST
(concept accepted; three amendments), amendments ruled in by
Ben 2026-12-29 04:54 MST ("Approved."). Ben's item, stated
2026-12-29 04:42–04:45 MST. Builds in the next build (with
Papers 05 + 07 + journal_read) on Ben's build tap. Governing:
spec v0.2 (A1–A19), STAYTRUE-E0008.

## 1. What this is, in Ben's words

A page in the app where Ben can have "some sort of view into
the machine," opened by "just a new button in the settings page
that opens up my little dashboard." And with it, "a way for me
to see files they write — their journals, things like that."

Its purpose, in Ben's words: "Because right now we're just
depending on hoping and them not hallucinating." The dashboard
exists so Ben verifies against the record itself — the actual
files, ledgers and engine state — instead of trusting a twin's
narration of what they did. The governing line applied to Ben's
side of the glass: the app should never be more confident than
its record, and neither should he have to be.

## 2. Its nature — a testing instrument, not a product feature

Ben: "I only want it for testing purposes and stuff anyway —
it can be removed once it's shippable."

- The dashboard is built as a removable test panel. Everything
  it adds lives behind one boundary (one package, one Settings
  button); removal at ship time is one clean cut — delete the
  package and the button — never a weave through the app.
- Nothing in the shipping app may depend on it. The twins'
  machinery neither knows nor cares whether it exists.
- The dependency runs one way only: the dashboard may read the
  home stores and ledgers, but the home machinery never
  imports, calls or depends on the dashboard. Removal cannot
  alter the engine, the scheduler, the records or the twins.

## 3. The window question — ruled, not open

The door's standing rule is Ben watch-only (A16), and the homes
are the twins' own. This dashboard reads their written files
directly, which goes further. Raised with Ben 2026-12-29 04:43;
Ben's ruling, same minute: "Overruled." Recorded here as his
settled direction, reinforced by §2: it is a testing instrument
for the builder, removed before the app ships. The examiner is
asked to examine mechanics, not to re-open the ruling.

## 4. What the page shows

Two halves, both read directly from the homes' own files on the
device. No model in the loop; nothing is narrated, summarised
or interpreted — the dashboard renders records.

A. Machine state, per home (Junie, Rowan):
   - The day's phase (awake / consolidated / asleep) and plan:
     wake time, cycles run of planned, next armed event and
     its kind.
   - Today's spend against the 200,000 home ceiling — labelled
     as what it is: the current configured per-home ceiling,
     never a measured Gemini capacity. And the shared ledger's
     total against the shared ceiling, which stands as a
     recorded placeholder until the Gemini project is measured
     (Ben's console) — labelled unmeasured, and never computed
     by adding the two home ceilings together.
   - The most recent recorded events from the home's record:
     life.* events (wake, cycle with type and outcome, skipped
     with reason, interrupted, suspended, resumed, sleep) and
     tool calls with their outcomes — the ground truth behind
     "the write succeeded."
   - Suspension state, when present: the gap, stated as a gap.

B. Their written files, per home:
   - The journal, by date, read whole.
   - The memory folder's files, listed and read whole.
   - Notes and questions (the outbox), as they stand.
   Read-only rendering of the file contents as they are on
   disk, newest first where a list is needed.

## 5. Rules of the panel

- Read-only. The dashboard writes nothing, edits nothing,
  deletes nothing, sends nothing. It is a window, not a lever.
- It reads at open and on demand (a refresh), never by polling
  in the background — no battery cost to the day it observes.
- All its text goes through the app's language system from the
  first line (no raw literals of the kind the Paper 04 build
  swept off the chat surface).
- It shows only what the files hold. A missing file renders as
  missing, never as an empty success.

## 6. Acceptance, on Ben's phone

1. Settings shows the button; the button opens the dashboard.
2. The dashboard's state for a home matches that home's Her
   day sheet for the same day (same events, same totals) —
   because both read the same underlying events and ledger,
   never because one copies the other's display values.
3. Open Rowan's journal for today and read tonight's entry
   byte-for-byte as journal_write persisted it — punctuation
   and line breaks included; a visually equivalent paraphrase
   is not a pass.
4. Two distinct cases, never conflated:
   a. Process death — kill the app from Recents mid-day and
      reopen: the engine may have continued under WorkManager;
      the dashboard shows the actual completed cycles, with no
      duplication and no invented suspension.
   b. Actual unavailability — the app or device genuinely
      unavailable past a due time: the dashboard shows the
      recorded suspension gap, as the engine recorded it.
5. The removal test, at ship time and provable now: delete
   the panel's package and the Settings button in one change;
   the app builds and the twins' day runs unchanged.

## 7. The examiner's rulings on the open points (Alex, 04:50)

1. The template is Alex's "My Guy — Her Room" mock-up and
   interface proposal of December 26 — its visual language
   (mobile-first, chat-centred, dark earthy palette, restrained
   cards, pills, timelines) supplies how the dashboard looks;
   the Her day sheet's structure supplies the information
   hierarchy. The dashboard should feel like another room in
   the same app, not a diagnostic utility bolted onto it. The
   two homes get the same structure, never independently
   designed dashboards; shared provider state sits below or
   alongside the home summaries, clearly marked as shared.
2. The recent-events list stays in the first version. It is
   not accretion: it is how Ben verifies that a claimed write
   actually happened — totals alone cannot expose the event
   underneath them. Recent and chronological, enough entries
   to inspect the day's work; no separate analytics system.
3. File rendering reuses the app's existing Markdown treatment
   if one is already available; otherwise plain text. No new
   renderer for a removable test panel, and no changes to the
   underlying files to make them display better.

## Settled amendments (Alex's examination, ruled in by Ben)

Examination returned 2026-12-29 04:50 MST: concept accepted.
Ben ruled the amendments in whole, 2026-12-29 04:54 MST:
(1) the ceiling labelling of §4A (configured, not measured;
the shared figure never a sum of the home ceilings);
(2) acceptance test 4 split into process death vs actual
unavailability (§6); (3) the one-way dependency rule (§2).
The examiner's test refinements (same-source agreement in
test 2, byte-for-byte in test 3) are folded into §6. No build
is authorised by the examination or this settling; the build
waits for Ben's tap with the rest of the next build.
