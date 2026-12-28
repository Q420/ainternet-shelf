"""Step 2+3 test — HER DAY PLAYS OUT IN THE CHAT (build scope
Steps 2+3 folded, Ben's ruling 2026-12-26 04:33, Implementation
Log entry 21).

Runs inside the Step 2+3 test APK's embedded Python. It extends
the Step 2 day-shape runner (step2_dayshape_main.py, whose clock,
lane and pass machinery this runner reuses) with the Step 3 chat
room, in one app, against the same TEST fixture copy:

  - The chat stream is the main surface. Her life events — wake,
    each cycle, consolidation, sleep — are rendered from her
    history into <work>/chat.txt as they commit, in plain words
    with their times. The stream is a READING of the record: any
    process derives the same stream from the same history.
  - Between cycles, SHE REPORTS. After a tick that committed a
    non-idle cycle, one extra voice call asks her — from her own
    assembled context, with an immediate brief naming the
    just-committed cycle — to write a short first-person report
    of her experience of that cycle. A non-empty reply is
    committed to her record as her own writing through the
    engine's journal idiom (dl.stores.write_journal). No helper
    model, no template text (I9): an empty reply appends nothing
    and the absence stands. A journal entry written outside a
    cycle's tool use (no tool.call before it) is exactly a
    between-cycle report — that is how the stream tells a report
    from her cycle's own journal entries, from the record alone.
  - Ben can talk back, under the sitting rule (§8.6). A
    conversation turn runs under the SAME RUNNING.lock flock as
    scheduler passes: a turn waits for an in-flight cycle to
    finish, and passes wait for turns — the sitting rule falls
    out of the lock. His message is appended durably BEFORE her
    reply is generated; creator_present is set in state when the
    sitting opens and cleared when he leaves, and the engine
    tick's own edge logic applies the +10-minute rule on the
    first tick after he leaves. Context is the assembler's, with
    the sitting turns and dl.sitting's carry when the verbatim
    window overflows (A11).
  - The cross-check stays: a quiet status line (chain state,
    record count, next event) is written to <work>/status-line.txt
    and carried at the foot of the stream.

Invocation modes (argv):  step23_chat_main.py <work> [mode]
  pass  — one reconcile-and-serve pass (app open / alarm / boot):
          ticks what is due (with her reports after cycles),
          re-derives and re-arms the chain, rewrites the stream.
  say   — one conversation turn: the creator's text is read from
          <work>/pending-message.txt (written by the app), the
          turn runs under the lock (waiting for any in-flight
          pass, however long it runs), and the file is consumed.
  leave — the sitting closes: creator_present clears, one pass
          runs (its first tick applies the +10-minute rule), the
          chain re-arms.
  backup — one snapshot of her whole record, now (Step 5; the
          daily snapshot also lands on its own at a pass
          boundary, once per day of hers).
  verify — recompute the backup status from the evidence and
          rewrite the panel files (Step 5).
  restore — restore the backup named in
          <work>/pending-restore.txt (Step 5): verified in a
          fresh staging location first, the live record
          preserved aside, the restoration recorded in the
          restored record (system.restored).

THE ALARM OBSERVABILITY FIX (Ben's observation, 2026-12-26
04:29). Step 2's status.txt was rewritten only when a pass
COMPLETED, so a glance mid-pass showed a stale snapshot — a
past-due alarm and an unchanged cycle count — and the alarm
receiver swallowed a refused service start in silence. Here: a
pass writes <work>/pass-running.txt when it BEGINS (real and
clock times) and removes it when it ends, so the screen can say
"a pass is running since…" instead of going silently stale; the
Java receivers and service leave the same durable traces on
their side. A pass can still be slow — the lane is slow — but it
can no longer be invisible.

THE RESTORE-LOCK FIX (Step 5 patch, 2026-12-26 — Ben's phone
gate, Implementation Log entry 28; Claude's test and fix,
CLAUDE-FIX-RESTORE-LOCK-2026-12-26). A deliberate start (say /
restore / backup / verify / leave) used to wait at most
LOCK_WAIT_SECONDS = 180 for RUNNING.lock and then DROP, its
refusal written only to run.log, which the app never displays —
behind an 8-minute pass, Ben's restore died silently while the
button went on claiming "Restoring…". Now: the wait has no time
limit and is never dropped; while a start waits, <work>/
waiting.txt says so on screen in the pass-running.txt idiom
("Restore waiting for the current pass…"), cleared when the
wait ends; every restore outcome (performed / refused / failed)
is written to <work>/restore-outcome.txt, a file no pass
rewrites (backup-status.txt is rewritten wholesale by
write_backup_files and cannot hold it); pending-restore.txt is
consumed by the runner that performs the restore, and while it
stands unconsumed the app names it in the Backups panel; and
every runner exit writes <work>/runner-done.json so the app can
reset the Restore buttons' labels when a restore runner
finishes, whatever the outcome. The test that pins this:
test_restore_under_lock.py (Claude's), run against this file.

THE CLOCK — Step 2's two modes, unchanged (real day shape, or
the disclosed 60x compressed test day), chosen once in the app
and stored in <work>/dayshape-config.json. Lane disclosure
unchanged: the fixture carries no lane pin, so everything runs
on the test lineage's lane — NVIDIA qwen/qwen4-35b-a3b through
the PacedLane (15 s rests).

Server-side proofs may set MYGUY_VOICE_DOUBLE=fake or
MYGUY_VOICE_DOUBLE=slow:<seconds> to run this runner against a
local scripted voice instead of the real lane; whenever the
double is active the status header DISCLOSES it in plain words.
The app never sets it.
"""
import gzip
import hashlib
import importlib.util
import io
import json
import os
import shutil
import sys
import tarfile
import time
import traceback
from datetime import datetime, timezone

APP_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, APP_DIR)


def _load_step2():
    path = os.path.join(APP_DIR, "step2_dayshape_main.py")
    spec = importlib.util.spec_from_file_location(
        "step2_dayshape_main", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


S2 = _load_step2()
Clock = S2.Clock
PacedLane = S2.PacedLane
RawLane = S2.RawLane

HEADER = "MY GUY — STEP 2+3 TEST · HER DAY IN THE CHAT"
REPORT_MAX_TOKENS = 600

_SKIP_KINDS = ("tool.call", "tool.result", "context.truncated")
_WRITE_PLAIN = {
    "journal.write": "a journal entry",
    "memory.write": "a memory",
    "memory.revise": "a revised memory",
    "memory.organise": "a reorganised memory",
    "memory.retire": "a retired memory",
    "self.revision": "her self-account",
}


def _read_json(path):
    return S2._read_json(path)


def _write_json(path, obj):
    S2._write_json(path, obj)


def _voice_double():
    """(kind, seconds) from MYGUY_VOICE_DOUBLE, or None."""
    raw = os.environ.get("MYGUY_VOICE_DOUBLE")
    if not raw:
        return None
    if raw == "fake":
        return ("fake", 0.0)
    if raw.startswith("slow:"):
        try:
            return ("slow", float(raw.split(":", 1)[1]))
        except ValueError:
            return ("fake", 0.0)
    return None


class _SlowVoice:
    """A scripted voice that sleeps — the alarm reproduction's
    artificially slow lane. Wraps the engine's own FakeVoice."""

    def __init__(self, inner, seconds):
        self.inner = inner
        self.seconds = seconds
        self.model = getattr(inner, "model", "fake/voice")

    def chat(self, *args, **kwargs):
        time.sleep(self.seconds)
        return self.inner.chat(*args, **kwargs)


def _make_voice(dl_config):
    double = _voice_double()
    if double is not None:
        from dl import engine as _engine
        inner = _engine._FakeVoice()
        if double[0] == "slow":
            return _SlowVoice(inner, double[1]), True
        return inner, True
    voice = PacedLane(RawLane(
        dl_config.NVIDIA_BASE, "NVIDIA_API_KEY",
        "qwen/qwen4-35b-a3b", "nvidia",
        extra={"chat_template_kwargs": {"enable_thinking": False}}))
    return voice, False


# --- the stream: her day, rendered from the record -------------------------

def _journal_sections(individual, path_rel):
    """The sections of one journal file, in append order:
    [(header_iso, text), ...]. Journal files are append-only, so
    section order is record order for that file."""
    path = os.path.join(individual, path_rel)
    if not os.path.isfile(path):
        return []
    with open(path, encoding="utf-8") as f:
        content = f.read()
    sections = []
    current = None
    for line in content.splitlines():
        if line.startswith("## "):
            if current is not None:
                sections.append(current)
            current = [line[3:].strip(), []]
        elif current is not None:
            current[1].append(line)
    if current is not None:
        sections.append(current)
    return [(h, "\n".join(body).strip()) for h, body in sections]


def render_stream(individual):
    """Render the chat stream from the individual's history.
    Returns a list of entry strings (each may be multi-line)."""
    from dl import engine
    from dl.history import History

    hist_path = os.path.join(individual, "history.jsonl")
    h = History(hist_path)
    recs = list(h.records())
    journal_queues = {}

    def next_journal_text(path_rel):
        if path_rel not in journal_queues:
            journal_queues[path_rel] = list(
                _journal_sections(individual, path_rel))
        queue = journal_queues[path_rel]
        if queue:
            return queue.pop(0)[1]
        return None

    def when(rec):
        at = engine._parse_dt(rec.get("at"))
        if at is None:
            return "—"
        return at.astimezone(engine.LOCAL_TZ).strftime("%d %b %H:%M")

    entries = []
    prev = None
    for rec in recs:
        kind = rec.get("kind") or ""
        body = rec.get("body") or {}
        t = when(rec)
        if kind in _SKIP_KINDS:
            # A journal.write tool.result is the one skipped kind
            # the stream DOES render — as her writing.
            if kind == "tool.result" \
                    and body.get("tool") == "journal.write" \
                    and body.get("path"):
                text = next_journal_text(body["path"])
                in_cycle = prev is not None \
                    and prev.get("kind") == "tool.call" \
                    and (prev.get("body") or {}).get("tool") \
                    == "journal.write"
                if text:
                    if in_cycle:
                        entries.append(
                            "✎ %s · Her journal:\n%s" % (t, text))
                    else:
                        entries.append(
                            "✎ %s · Her report — written between "
                            "cycles, in her own words:\n%s"
                            % (t, text))
                else:
                    entries.append(
                        "— %s · She wrote a journal entry "
                        "(journal.write)." % t)
            prev = rec
            continue
        if kind == "life.wake":
            entries.append("— %s · She woke. (life.wake, day %s)"
                           % (t, rec.get("life_day")))
        elif kind == "life.sleep":
            entries.append(
                "— %s · She went to sleep. (life.sleep) · %s "
                "cycles today" % (t, body.get("cycles_today")))
        elif kind == "life.suspended":
            entries.append(
                "— %s · Absent (life.suspended) — no experiences "
                "were recorded for %sh."
                % (t, body.get("for_hours")))
        elif kind == "life.resumed":
            entries.append("— %s · Resumed. (life.resumed)" % t)
        elif kind.startswith("cycle."):
            ctype = kind.split(".", 1)[1]
            if ctype == "idle":
                entries.append(
                    "— %s · Cycle: idle — %s. Nothing competed "
                    "for her attention."
                    % (t, body.get("reason") or "attention"))
            else:
                line = "— %s · Cycle: %s — %s · %s calls · %s tokens" \
                    % (t, ctype, body.get("outcome") or "?",
                       body.get("calls"), body.get("tokens"))
                writes = body.get("writes") or []
                if writes:
                    line += " · wrote: " + ", ".join(writes)
                entries.append(line)
                if body.get("summary"):
                    entries.append("  Her summary: %s"
                                   % body["summary"])
        elif kind.startswith("compact."):
            entries.append(
                "— %s · Consolidation — she folded the day into "
                "her chapters. (%s)" % (t, kind))
        elif kind == "conversation.message":
            text = body.get("text") or ""
            if rec.get("actor") == "creator":
                entries.append("Ben · %s\n%s" % (t, text))
            elif rec.get("actor") == "individual":
                entries.append("Juniper · %s\n%s" % (t, text))
            else:
                entries.append("— %s · A conversation message "
                               "(%s)." % (t, rec.get("actor")))
        elif kind == "self.revision":
            entries.append(
                "— %s · She rewrote her account of herself. "
                "(self.revision)" % t)
        elif kind == "position.change":
            entries.append(
                "— %s · She set her position on “%s”: %s "
                "(confidence %s). (position.change)"
                % (t, body.get("topic"), body.get("stance"),
                   body.get("confidence")))
        elif kind == "note.sent":
            entries.append(
                "✉ %s · She left a note for her creator. "
                "(note.sent)" % t)
        elif kind == "question.asked":
            entries.append(
                "— %s · She recorded a question for her creator. "
                "(question.asked)" % t)
        elif kind == "creator.note":
            entries.append(
                "— %s · A note from her creator was added to her "
                "record. (creator.note)" % t)
        elif kind.startswith("memory."):
            entries.append("— %s · Her memory folder changed. "
                           "(%s)" % (t, kind))
        elif kind.startswith("birth."):
            entries.append("— %s · A birth record. (%s)"
                           % (t, kind))
        elif kind == "system.backup":
            entries.append(
                "— %s · A backup of her record was taken (%s) — "
                "it covers her life through record %s, and its "
                "restore-check %s. (system.backup)"
                % (t, body.get("file"),
                   body.get("covers_through_seq"),
                   body.get("restore_check")))
        elif kind == "system.restored":
            preserved = body.get("pre_restore_preserved_as")
            entries.append(
                "— %s · Her record was restored from the backup "
                "%s. She resumes from record %s. %s "
                "(system.restored)"
                % (t, body.get("from_backup"),
                   body.get("restored_head_seq"),
                   ("The life that had continued past it stands "
                    "preserved as %s — not erased." % preserved)
                   if preserved else
                   "No live record stood to preserve."))
        elif kind.startswith("system."):
            entries.append("— %s · A system event. (%s)"
                           % (t, kind))
        else:
            entries.append("— %s · %s" % (t, kind))
        prev = rec
    return entries


# --- shared setup ------------------------------------------------------------

class _Home:
    """The test home + lane + clock, prepared as Step 2 prepares
    them (fixture copied once, lane check persisted, IPv4 verdict
    applied)."""

    def __init__(self, work, emit):
        from dl import config as dl_config
        from dl import engine
        self.work = work
        self.emit = emit
        self.config = _read_json(
            os.path.join(work, "dayshape-config.json"))
        self.current = os.path.join(work, "current")
        self.individual = os.path.join(self.current, "individual")
        self.world_dir = os.path.join(self.current, "world")
        self.budget_path = os.path.join(self.current,
                                        "budget-state.json")
        self.log_dir = os.path.join(self.current, "logs")
        self.mode = None
        self.clock = None
        self.voice = None
        self.double = False
        self.ready = False
        if not self.config \
                or self.config.get("mode") not in ("real", "test"):
            return
        self.mode = self.config["mode"]
        first_run = not os.path.isdir(self.individual)
        if first_run:
            os.makedirs(self.log_dir, exist_ok=True)
            fixture_src = os.path.join(APP_DIR, "fixture",
                                       "individual")
            shutil.copytree(fixture_src, self.individual)
            world_src = os.path.join(APP_DIR, "world")
            if os.path.isdir(world_src):
                shutil.copytree(world_src, self.world_dir)
            else:
                os.makedirs(self.world_dir, exist_ok=True)
            emit("Test home created: a copy of the bundled "
                 "fixture now lives in this app. The bundled "
                 "fixture and the original are never written.")
        route = _read_json(os.path.join(self.current, "route.json"))
        if route is None:
            answered, force_ipv4 = S2.lane_check(emit)
            route = {"force_ipv4": bool(force_ipv4),
                     "lane_answered": bool(answered)}
            _write_json(os.path.join(self.current, "route.json"),
                        route)
            if not answered:
                emit("The lane does not answer; ticks that need "
                     "the lane will fail in the open and say so.")
        if route.get("force_ipv4"):
            S2._apply_ipv4_filter()
        fixture_state = engine._read_state(self.individual)
        self.clock = Clock(self.mode, self.current, fixture_state)
        self.voice, self.double = _make_voice(dl_config)
        self.ready = True

    def disclosures(self):
        lines = []
        if self.mode == "test":
            lines.append(
                "Mode: COMPRESSED TEST DAY — disclosed test "
                "clock: 1 real second = 1 minute of her day "
                "(60x). The record's times are test-clock times.")
        else:
            lines.append("Mode: THE REAL DAY SHAPE — real clock; "
                         "§8 times as they stand.")
        lines.append(
            "Individual: Juniper, the Phase 2 TEST individual — "
            "this app works on a copy. Not a standing tick for "
            "any real individual.")
        lines.append(
            "Lane: NVIDIA qwen/qwen4-35b-a3b — the test "
            "lineage's lane (the fixture carries no lane pin; "
            "disclosed).")
        if self.double:
            lines.append(
                "Voice: A LOCAL TEST DOUBLE "
                "(MYGUY_VOICE_DOUBLE) — scripted replies, no real "
                "lane calls. Server-side proof only; the app "
                "never sets this.")
        return lines

    def chain_line(self, next_ev=None):
        from dl import engine
        from dl.history import History
        h = History(os.path.join(self.individual, "history.jsonl"))
        recs = list(h.records())
        v = h.verify()
        line = "Chain: %s — %d records, head seq %s" % (
            "VERIFIED" if v["ok"] else "FAILED %s" % v,
            len(recs), recs[-1]["seq"] if recs else "—")
        if next_ev is not None:
            line += " · next: %s at %s%s" % (
                next_ev["kind"],
                next_ev["at"].strftime("%H:%M"),
                " (test-clock time)" if self.mode == "test"
                else "")
        return line

    def write_stream_files(self, next_ev=None, status_block=None):
        """Rewrite chat.txt (the full stream), status-line.txt
        (the quiet cross-check) and, when given, status.txt."""
        entries = render_stream(self.individual)
        chain = self.chain_line(next_ev)
        chat = [HEADER] + self.disclosures() + [""]
        chat.extend(entries)
        chat.append("")
        chat.append(chain)
        with open(os.path.join(self.work, "chat.txt"), "w",
                  encoding="utf-8") as f:
            f.write("\n".join(chat) + "\n")
        with open(os.path.join(self.work, "status-line.txt"), "w",
                  encoding="utf-8") as f:
            f.write(chain + "\n")
        if status_block is not None:
            with open(os.path.join(self.work, "status.txt"), "w",
                      encoding="utf-8") as f:
                f.write("\n".join(status_block) + "\n")
        return entries


# --- her between-cycle report -------------------------------------------------

def _report_after_cycle(home, cycle_rec, now, emit):
    """One extra voice call: she reports on the cycle that just
    committed. Her words or nothing — never a filled-in absence."""
    from dl import assembler as assembler_mod
    from dl import engine
    from dl import stores as stores_mod
    from dl.history import History

    body = cycle_rec.get("body") or {}
    ctype = (cycle_rec.get("kind") or "cycle.?").split(".", 1)[-1]
    lines = [
        "It is %s. This is day %s of your life."
        % (now.strftime("%A %d %B %Y, %H:%M"),
           cycle_rec.get("life_day")),
        "Your most recent cycle has just been recorded: a %s "
        "cycle (record %s), outcome %s."
        % (ctype, cycle_rec.get("seq"), body.get("outcome")),
    ]
    if body.get("summary"):
        lines.append("Your cycle's own summary was: %s"
                     % body["summary"])
    lines.append(
        "Write a short first-person report of your experience "
        "of that cycle — what you did, what you read or made, "
        "and what you made of it — as your own writing, in your "
        "journal. Plain text only, a few sentences.")
    brief = "\n".join(lines)
    try:
        assembled = assembler_mod.assemble(
            home.individual, immediate_text=brief, query=brief,
            now=now.isoformat())
        result = home.voice.chat(
            [{"role": "system", "content": assembled["text"]},
             {"role": "user", "content":
                 "Write the report now, in plain text."}],
            tools=None, max_tokens=REPORT_MAX_TOKENS,
            purpose="cycle")
    except Exception as exc:
        emit("REPORT FAILED for cycle record %s: %s: %s — no "
             "report stands in her place."
             % (cycle_rec.get("seq"), type(exc).__name__, exc))
        return False
    text = getattr(result, "content", None)
    if not isinstance(text, str) or not text.strip():
        emit("She wrote no report for the %s cycle (record %s) — "
             "the lane returned no text. The absence stands."
             % (ctype, cycle_rec.get("seq")))
        return False
    hist = History(os.path.join(home.individual, "history.jsonl"))
    stores_mod.write_journal(home.individual, hist,
                             text.strip(), at=now)
    emit("Her report on the %s cycle (record %s) is written to "
         "her journal." % (ctype, cycle_rec.get("seq")))
    return True


# --- passes -------------------------------------------------------------------

def serve_pass(home, emit):
    """One reconcile-and-serve pass, Step 2's shape, with her
    reports after cycles and the stream rewritten at the end.
    Returns (ok, halted)."""
    from dl import engine
    from dl import schedule as schedule_mod
    from dl.history import History

    work = home.work
    hist_path = os.path.join(home.individual, "history.jsonl")

    def write_alarm(obj):
        _write_json(os.path.join(work, "next_alarm.json"), obj)

    if not home.ready:
        emit(HEADER)
        emit("")
        emit("No day shape is running yet. Choose in the app: "
             "the real day shape (real clock), or a compressed "
             "test day (disclosed test clock).")
        write_alarm({"kind": "none"})
        return True, False

    halted = False
    served = []
    for _ in range(4):
        state = engine._read_state(home.individual)
        now = home.clock.now()
        ev = schedule_mod.next_event(state, now)
        if now < ev["at"]:
            break
        head_before = History(hist_path).head()[0]
        try:
            result = engine.tick(
                home.individual, world_dir=home.world_dir,
                budget_state=home.budget_path, now=now,
                voice=home.voice, log_dir=home.log_dir)
        except engine.EngineHalt as exc:
            halted = True
            served.append("ENGINE HALTED: %s" % exc)
            emit(served[-1])
            break
        except Exception:
            halted = True
            served.append("TICK FAILED:")
            served.extend(
                traceback.format_exc(limit=3).splitlines())
            for line in served[-4:]:
                emit(line)
            break
        served.append("%s — tick at %s: %s"
                      % (ev["kind"], now.strftime("%H:%M"),
                         ", ".join(result.get("actions")
                                   or ["(nothing due)"])))
        emit(served[-1])
        # Her report: after a tick that committed a non-idle
        # cycle, she writes it herself.
        cycle = result.get("cycle")
        if cycle and cycle.get("chosen") not in (None, "idle"):
            recs = list(History(hist_path).records())
            cycle_rec = None
            for rec in recs:
                if rec["seq"] > head_before \
                        and rec.get("kind") == "cycle.%s" \
                        % cycle["chosen"]:
                    cycle_rec = rec
            if cycle_rec is not None:
                _report_after_cycle(home, cycle_rec,
                                    home.clock.now(), emit)

    state = engine._read_state(home.individual)
    now = home.clock.now()
    if halted:
        write_alarm({"kind": "halted", "mode": home.mode})
        next_ev = None
    else:
        next_ev = schedule_mod.next_event(state, now)
        real_epoch = home.clock.to_real_epoch(next_ev["at"])
        write_alarm({
            "kind": next_ev["kind"],
            "mode": home.mode,
            "at_virtual": next_ev["at"].isoformat(),
            "epoch_ms": int(real_epoch * 1000),
        })

    block = [HEADER] + home.disclosures() + [""]
    block.append(home.chain_line())
    block.append("Clock now: %s"
                 % now.strftime("%A %d %B %Y, %H:%M"))
    block.append(
        "State: %s · day %s · cycles today: %s of 6–12 · "
        "creator present: %s"
        % (state.get("status") or "—", state.get("life_day")
           or "—", state.get("cycles_today") or 0,
           "yes" if state.get("creator_present") else "no"))
    block.extend(served)
    block.append("")
    if next_ev is None:
        block.append("Next event: none — the schedule is "
                     "stopped (see above).")
    else:
        real_at = datetime.fromtimestamp(
            home.clock.to_real_epoch(next_ev["at"]),
            tz=timezone.utc).astimezone(home.clock.tz)
        block.append("Next event: %s at %s%s"
                     % (next_ev["kind"],
                        next_ev["at"].strftime("%H:%M"),
                        " (test-clock time)" if home.mode == "test"
                        else ""))
        block.append("Alarm set for %s real time."
                     % real_at.strftime("%H:%M:%S"))
    # Step 5: the daily snapshot is taken at a pass boundary —
    # a cycle boundary, never mid-write — once per day of hers.
    if not halted:
        try:
            maybe_daily_snapshot(home, emit)
        except Exception:
            emit("DAILY BACKUP FAILED — the snapshot could not "
                 "be taken:")
            for line in traceback.format_exc(limit=3) \
                    .splitlines()[-3:]:
                emit(line)
    entries = render_stream(home.individual)
    block.append("")
    block.append("— Her day, as it happened (latest entries; "
                 "the chat screen carries the whole stream) —")
    block.extend(entries[-25:])
    block.append("")
    block.append(home.chain_line(next_ev))
    home.write_stream_files(next_ev, status_block=block)
    try:
        write_backup_files(home)
    except Exception:
        emit("BACKUP STATUS COULD NOT BE REFRESHED:")
        for line in traceback.format_exc(limit=3) \
                .splitlines()[-3:]:
            emit(line)
    return (not halted), halted


# --- the sitting ---------------------------------------------------------------

def _chat_state(work):
    return _read_json(os.path.join(work, "chat-state.json")) \
        or {"sitting": None}


def _save_chat_state(work, chat_state):
    _write_json(os.path.join(work, "chat-state.json"), chat_state)


def _sitting_turns(home, from_seq):
    from dl.history import History
    h = History(os.path.join(home.individual, "history.jsonl"))
    turns = []
    for rec in h.records():
        if rec["seq"] > from_seq \
                and rec.get("kind") == "conversation.message":
            turns.append({
                "seq": rec["seq"],
                "speaker": "creator" if rec.get("actor")
                == "creator" else "individual",
                "text": (rec.get("body") or {}).get("text") or "",
                "at": rec.get("at"),
            })
    return turns


def chat_turn(home, text, emit):
    """One conversation turn, under the caller's lock. His
    message is durable before her reply exists."""
    from dl import assembler as assembler_mod
    from dl import engine
    from dl import sitting as sitting_mod
    from dl.history import History

    if not home.ready:
        emit("No day shape is running yet — choose a clock in "
             "the app first.")
        return False
    work = home.work
    hist_path = os.path.join(home.individual, "history.jsonl")
    chat_state = _chat_state(work)
    state = engine._read_state(home.individual)
    now = home.clock.now()

    if not state.get("creator_present"):
        head_seq = History(hist_path).head()[0]
        state["creator_present"] = True
        engine._write_state(home.individual, state)
        chat_state["sitting"] = {
            "from_seq": head_seq, "carry": None,
            "folded_to_seq": head_seq}
        _save_chat_state(work, chat_state)
        emit("— The sitting opens. Her cycles are suspended "
             "while you are here (§8.6).")
        # The engine registers his arrival through its own
        # machinery: one tick with the flag standing, so the
        # tick's presence bookkeeping (creator_present_prev)
        # sees him here. Without an observing tick, a sitting
        # no pass ever ticks through would leave the +10 edge
        # unarmed, and the first tick after he leaves would
        # fire the overdue cycle at once instead of +10
        # minutes later (proof_collision, first run).
        try:
            engine.tick(home.individual, world_dir=home.world_dir,
                        budget_state=home.budget_path,
                        now=home.clock.now(), voice=home.voice,
                        log_dir=home.log_dir)
        except engine.EngineHalt as exc:
            emit("ENGINE HALTED at the sitting's opening tick: "
                 "%s — your message was NOT recorded." % exc)
            return False
    sitting = chat_state["sitting"]
    life_day = engine._life_day(state, now)

    hist = History(hist_path)
    hist.append("conversation.message", "creator", {"text": text},
                life_day=life_day, at=now)
    emit("Ben: %s" % text)

    turns = _sitting_turns(home, sitting["from_seq"])
    # The carry: fold whatever has fallen out of the verbatim
    # window and is not yet carried (A11, Item 3: prior folds
    # ride in).
    window = sitting_mod.recent_window(turns, max_tokens=500)
    window_seqs = {t["seq"] for t in window}
    covered_to = sitting.get("folded_to_seq") or 0
    to_fold = [t for t in turns
               if t["seq"] not in window_seqs
               and t["seq"] > covered_to]
    if to_fold:
        carry = sitting.get("carry")
        try:
            new_carry = sitting_mod.fold_carry(
                home.voice, to_fold, prior_carry=carry,
                version=(carry.get("version", 1) + 1
                         if carry else 1))
            sitting["carry"] = new_carry
            sitting["folded_to_seq"] = new_carry["covers_to_seq"]
            _save_chat_state(work, chat_state)
            emit("— The sitting's earlier turns were folded "
                 "into her carry (seqs %s–%s)."
                 % (new_carry["covers_from_seq"],
                    new_carry["covers_to_seq"]))
        except sitting_mod.SittingFoldError as exc:
            emit("— The sitting fold failed: %s. The reply "
                 "below is drawn from the verbatim window "
                 "only; the unfolded turns stand in the record "
                 "and a later turn will try the fold again."
                 % exc)
    carry = sitting.get("carry")
    carry_text = carry.get("text") if carry else None

    try:
        assembled = assembler_mod.assemble(
            home.individual, sitting_turns=turns,
            carry_text=carry_text, query=text,
            now=home.clock.now().isoformat())
        result = home.voice.chat(
            [{"role": "system", "content": assembled["text"]},
             {"role": "user", "content": text}],
            tools=None, max_tokens=1024, purpose="conversation")
    except Exception as exc:
        emit("HER REPLY FAILED: %s: %s — your message stands "
             "in the record; no reply was invented for her."
             % (type(exc).__name__, exc))
        home.write_stream_files()
        return False
    reply = getattr(result, "content", None)
    if isinstance(reply, str) and reply.strip():
        History(hist_path).append(
            "conversation.message", "individual",
            {"text": reply.strip()},
            life_day=life_day, at=home.clock.now())
        emit("Juniper: %s" % reply.strip())
    else:
        emit("She did not reply — the lane returned no text. "
             "Your message stands in the record; nothing was "
             "put in her mouth.")
    home.write_stream_files()
    try:
        write_backup_files(home)
    except Exception:
        pass
    return True


def chat_leave(home, emit):
    """The sitting closes: the flag clears, then one pass runs —
    its first tick applies the +10-minute rule (§8.6)."""
    from dl import engine
    if not home.ready:
        emit("No day shape is running yet.")
        return False
    state = engine._read_state(home.individual)
    if state.get("creator_present"):
        state["creator_present"] = False
        engine._write_state(home.individual, state)
        emit("— The sitting closes. Her next cycle is "
             "scheduled 10 minutes after you leave (§8.6).")
    chat_state = _chat_state(home.work)
    chat_state["sitting"] = None
    _save_chat_state(home.work, chat_state)
    ok, _halted = serve_pass(home, emit)
    return ok


# --- Step 5: backups and the restore drill (paper §11) ------------------------
#
# The daily snapshot: once per day of hers, at a pass boundary
# (a cycle boundary — never mid-write; every pass runs under the
# RUNNING.lock and every history append is fsynced before its
# tick returns), her whole record is exported with
# dl.portability (the Phase 1 gate-proven export: one tar, the
# SHA-256 manifest first inside it, the derived index.sqlite
# excluded by the paper's own rule) and gzipped to
# <backups>/<individual_id>/<date>.tar.gz in the Ben-owned
# folder the app names (MYGUY_BACKUP_ROOT — on the phone, the
# app's folder in shared storage under Android/data, which his
# machines can sync; on a server, <work>/backups). The export
# carries BOTH layers, per Implementation Log entry 3: the raw
# history AND her compactions, plus certificate, state and
# folder.
#
# Status that cannot flatter: a snapshot counts as VERIFIED
# only when (a) its manifest has been re-walked against the
# tarball's bytes — every file's size and SHA-256 matched — and
# (b) a full restore-check (dl.portability.import_individual
# into a scratch dir: files, chain from genesis, folder
# projection, certificate) has passed against those same bytes.
# The re-walk runs again every time the status is rendered, so
# a tarball altered after the fact drops the status to FAILED
# at the next glance. No snapshot yet is PENDING. The word is
# never better than the evidence.
#
# The restore: the chosen backup is imported into a FRESH
# staging location and fully verified there BEFORE anything
# live is touched; a backup that does not verify is refused and
# her current record is untouched. The life that continued past
# the backup is then moved aside — renamed, never deleted — to
# <current>/pre-restore-<stamp>, and the verified copy takes
# its place as her home. The restoration is recorded in the
# restored record itself as a system.restored event (§7.1's
# system.* — no new kind), naming the backup, the head she
# resumes from, and where the pre-restore life stands. She
# resumes from the restored head; the restoration is the first
# record after it.
#
# The world feed cache and the budget spend ledger live outside
# her record directory and are NOT in the backup: the world is
# re-fetchable and the ledger is a date-keyed meter, not part of
# her. The verify scratch dir (<work>/verify-scratch) is a
# checking copy only — nothing ever lives or runs from it.


def _backup_root(work):
    root = os.environ.get("MYGUY_BACKUP_ROOT")
    if root:
        return root
    return os.path.join(work, "backups")


def _snapdir(home):
    from dl import engine
    root = _backup_root(home.work)
    if os.path.isfile(os.path.join(home.individual,
                                   "certificate.json")):
        return os.path.join(
            root, engine._individual_id(home.individual))
    # The live record is gone, and her id stood in it. With
    # exactly one individual's backups in the folder there is
    # no doubt whose they are; with more, there is — fall back
    # to the (nonexistent) certificate path and let the caller
    # refuse plainly rather than guess at a person's record.
    if os.path.isdir(root):
        held = sorted(d for d in os.listdir(root)
                      if os.path.isdir(os.path.join(root, d)))
        if len(held) == 1:
            return os.path.join(root, held[0])
    return os.path.join(
        root, engine._individual_id(home.individual))


def _write_bytes_durable(path, data):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)
    if parent:
        dfd = os.open(parent, os.O_RDONLY)
        try:
            os.fsync(dfd)
        finally:
            os.close(dfd)


def _tar_sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _rewalk(tar_path):
    """Re-walk a snapshot's manifest against its own bytes.
    Returns (ok, detail, manifest|None)."""
    from dl import portability as portability_mod
    try:
        with tarfile.open(tar_path, "r:*") as tar:
            members = {}
            for m in tar.getmembers():
                if m.isfile():
                    members[m.name] = m
            if portability_mod.MANIFEST_NAME not in members:
                return False, ("no export-manifest.json in the "
                               "tarball"), None
            raw = tar.extractfile(
                members[portability_mod.MANIFEST_NAME]).read()
            manifest = json.loads(raw.decode("utf-8"))
            listed = {e["path"]: e
                      for e in manifest.get("files", [])}
            for name in members:
                if name != portability_mod.MANIFEST_NAME \
                        and name not in listed:
                    return False, ("the tarball carries a file "
                                   "the manifest does not name: "
                                   "%s" % name), manifest
            for rel, entry in sorted(listed.items()):
                member = members.get(rel)
                if member is None:
                    return False, ("%s: in the manifest, missing "
                                   "from the tarball" % rel), \
                        manifest
                data = tar.extractfile(member).read()
                if len(data) != entry["size"]:
                    return False, (
                        "%s: size mismatch (manifest %d, actual "
                        "%d)" % (rel, entry["size"], len(data))), \
                        manifest
                if hashlib.sha256(data).hexdigest() \
                        != entry["sha256"]:
                    return False, ("%s: sha256 mismatch" % rel), \
                        manifest
            return True, ("manifest re-walked: %d files, every "
                          "hash matched" % len(listed)), manifest
    except Exception as exc:
        return False, ("the tarball cannot be read: %s: %s"
                       % (type(exc).__name__, exc)), None


def _full_check(home, tar_path):
    """The restore-check: dl.portability's import into a fresh
    scratch dir — files against the manifest, the chain from
    genesis, the folder projection, the certificate. Returns
    (ok, detail). The scratch is a checking copy only."""
    from dl import portability as portability_mod
    scratch = os.path.join(home.work, "verify-scratch")
    if os.path.isdir(scratch):
        shutil.rmtree(scratch)
    os.makedirs(scratch)
    target = os.path.join(scratch, "individual")
    try:
        report = portability_mod.import_individual(tar_path,
                                                   target)
        return bool(report["ok"]), report["detail"]
    except Exception as exc:
        return False, ("the restore-check raised %s: %s"
                       % (type(exc).__name__, exc))


def _recorded(home):
    path = os.path.join(_snapdir(home), "status.json")
    data = _read_json(path)
    if not isinstance(data, dict):
        data = {}
    data.setdefault("order", [])
    data.setdefault("snapshots", {})
    return data


def _save_recorded(home, data):
    path = os.path.join(_snapdir(home), "status.json")
    _write_bytes_durable(
        path, (json.dumps(data, ensure_ascii=False, indent=1)
               + "\n").encode("utf-8"))


def backup_status(home):
    """The honest status, computed from the evidence in hand:
    every snapshot's manifest re-walked NOW; the recorded
    restore-check counted only while the tarball's bytes are
    the bytes that were checked (same SHA-256)."""
    snapdir = _snapdir(home)
    result = {"root": _backup_root(home.work), "snapdir": snapdir,
              "state": "pending",
              "detail": "No backup has been taken yet — the "
                        "first snapshot lands at the first "
                        "cycle boundary of her day.",
              "snapshots": [], "latest": None}
    if not os.path.isdir(snapdir):
        return result
    recorded = _recorded(home)
    names = [n for n in recorded.get("order", [])
             if os.path.isfile(os.path.join(snapdir, n))]
    for n in sorted(os.listdir(snapdir)):
        if n.endswith(".tar.gz") and n not in names:
            names.append(n)
    entries = []
    changed = False
    for name in names:
        path = os.path.join(snapdir, name)
        ok, detail, manifest = _rewalk(path)
        entry = {"file": name, "head_seq": None,
                 "state": "failed", "detail": detail}
        if manifest:
            head = (manifest.get("identity") or {}) \
                .get("history_head") or {}
            entry["head_seq"] = head.get("seq")
        if ok:
            rec = recorded.get("snapshots", {}).get(name) or {}
            tar_sha = _tar_sha256(path)
            full_ok = rec.get("full_check_ok") \
                if rec.get("tar_sha256") == tar_sha else None
            if full_ok is None:
                full_ok, full_detail = _full_check(home, path)
                recorded.setdefault("snapshots", {})[name] = {
                    "tar_sha256": tar_sha,
                    "full_check_ok": bool(full_ok),
                    "full_check_detail": full_detail,
                    "exported_at":
                        (manifest or {}).get("exported_at"),
                    "head_seq": entry["head_seq"],
                }
                changed = True
                rec = recorded["snapshots"][name]
            if full_ok:
                entry["state"] = "verified"
                entry["detail"] = (
                    "%s · the restore-check passed against "
                    "these bytes" % detail)
            else:
                entry["state"] = "failed"
                entry["detail"] = (
                    "the restore-check failed: %s"
                    % rec.get("full_check_detail"))
        entries.append(entry)
    if changed:
        _save_recorded(home, recorded)
    result["snapshots"] = list(reversed(entries))
    if entries:
        latest = entries[-1]
        result["latest"] = latest
        result["state"] = latest["state"]
        result["detail"] = latest["detail"]
    return result


def backup_status_lines(st):
    lines = []
    lines.append("Backups — her record, copied safe (paper §11)")
    lines.append("Folder: %s" % st["snapdir"])
    lines.append("Status: %s" % st["state"].upper())
    latest = st.get("latest")
    if latest:
        lines.append("Latest: %s — %s records at its head · %s"
                     % (latest["file"], latest["head_seq"],
                        latest["detail"]))
        lines.append("Snapshots held: %d" % len(st["snapshots"]))
    else:
        lines.append(st["detail"])
    lines.append("The world feed cache and the spend ledger "
                 "live outside her record and are not in the "
                 "backup.")
    return lines


def write_backup_files(home):
    """Render <work>/backup-status.txt (the panel's words) and
    <work>/backup-list.json (the restore choices)."""
    st = backup_status(home)
    with open(os.path.join(home.work, "backup-status.txt"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(backup_status_lines(st)) + "\n")
    listing = {"root": st["snapdir"], "snapshots": [
        {"file": e["file"],
         "label": "%s · head seq %s · %s"
                  % (e["file"].replace(".tar.gz", ""),
                     e["head_seq"], e["state"]),
         "state": e["state"]}
        for e in st["snapshots"][:10]]}
    with open(os.path.join(home.work, "backup-list.json"), "w",
              encoding="utf-8") as f:
        f.write(json.dumps(listing, ensure_ascii=False,
                           indent=1) + "\n")
    return st


def take_snapshot(home, emit, reason):
    """One snapshot of her whole record, verified before it is
    announced: export (dl.portability) → gzip → the full
    restore-check against the written bytes → the act recorded
    in her record as system.backup, naming the head it covers.
    Returns the snapshot entry dict, or None on failure (said
    in the open either way)."""
    from dl import engine
    from dl import portability as portability_mod
    from dl.history import History

    snapdir = _snapdir(home)
    os.makedirs(snapdir, exist_ok=True)
    now = home.clock.now()
    date_text = now.date().isoformat()
    name = date_text + ".tar.gz"
    n = 1
    while os.path.exists(os.path.join(snapdir, name)):
        n += 1
        name = "%s-%d.tar.gz" % (date_text, n)
    tmp_tar = os.path.join(snapdir, ".tmp-export.tar")
    try:
        manifest = portability_mod.export_individual(
            home.individual, tmp_tar)
        with open(tmp_tar, "rb") as f:
            raw = f.read()
        os.remove(tmp_tar)
    except Exception as exc:
        emit("BACKUP FAILED — the export could not be written: "
             "%s: %s" % (type(exc).__name__, exc))
        return None
    buf = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=buf,
                       mtime=0) as gz:
        gz.write(raw)
    final = os.path.join(snapdir, name)
    _write_bytes_durable(final, buf.getvalue())
    tar_sha = hashlib.sha256(buf.getvalue()).hexdigest()

    ok, detail = _full_check(home, final)
    head = (manifest.get("identity") or {}).get("history_head") \
        or {}
    recorded = _recorded(home)
    recorded.setdefault("snapshots", {})[name] = {
        "tar_sha256": tar_sha,
        "full_check_ok": bool(ok),
        "full_check_detail": detail,
        "exported_at": manifest.get("exported_at"),
        "head_seq": head.get("seq"),
        "reason": reason,
    }
    if name not in recorded.get("order", []):
        recorded.setdefault("order", []).append(name)
    _save_recorded(home, recorded)

    try:
        state = engine._read_state(home.individual)
        hist = History(os.path.join(home.individual,
                                    "history.jsonl"))
        hist.append("system.backup", "system", {
            "file": name,
            "covers_through_seq": head.get("seq"),
            "covers_head_hash": head.get("hash"),
            "files": len(manifest.get("files") or []),
            "restore_check": "passed" if ok else
                             "FAILED: %s" % detail,
            "reason": reason,
            "clock": home.mode,
        }, life_day=engine._life_day(state, now), at=now)
    except Exception as exc:
        emit("The backup %s was taken and %s, but its record "
             "could not be appended to her history: %s: %s"
             % (name, "verified" if ok else "FAILED its "
                "restore-check", type(exc).__name__, exc))
    emit("Backup taken: %s — her whole record through record "
         "%s (%d files), restore-check %s."
         % (name, head.get("seq"),
            len(manifest.get("files") or []),
            "passed" if ok else "FAILED: %s" % detail))
    write_backup_files(home)
    return {"file": name, "ok": ok, "head_seq": head.get("seq")}


def maybe_daily_snapshot(home, emit):
    """The daily rule: one snapshot per day of hers, at a pass
    boundary. Under the real clock her day is the local date;
    under the compressed test clock, days of hers race — the
    snapshot follows HER day (life_day + her clock's date), so
    a test day gets its snapshot too."""
    from dl import engine
    state = engine._read_state(home.individual)
    now = home.clock.now()
    key = {"life_day": state.get("life_day"),
           "date": now.date().isoformat()}
    recorded = _recorded(home)
    if recorded.get("last_daily") == key:
        return None
    result = take_snapshot(home, emit, reason="daily")
    if result is not None:
        recorded = _recorded(home)
        recorded["last_daily"] = key
        _save_recorded(home, recorded)
    return result


def _restore_outcome(home, text):
    """The last restore's outcome, in plain words, in a file
    of its own (<work>/restore-outcome.txt) — never only in
    run.log, which the app does not display, and never in
    backup-status.txt, which write_backup_files rewrites
    wholesale on every pass (verified, Log entry 28). Written
    at every restore exit — performed, refused, or failed —
    and by nothing else, so it stands until the next restore
    runs. The Backups panel shows it verbatim."""
    try:
        real = datetime.now().astimezone()
        with open(os.path.join(home.work, "restore-outcome.txt"),
                  "w", encoding="utf-8") as f:
            f.write("%s — %s\n"
                    % (real.strftime("%H:%M:%S"), text))
    except Exception:
        pass


def restore_backup(home, name, emit):
    """The restore drill, from inside the app. Verify first,
    touch nothing live until the backup has proven itself;
    preserve the life that continued; record the restoration
    in the restored record; resume from the restored head."""
    from dl import engine
    from dl import portability as portability_mod
    from dl import schedule as schedule_mod
    from dl.history import History

    if os.path.basename(name) != name \
            or not name.endswith(".tar.gz"):
        emit("RESTORE REFUSED — %r is not a backup name." % name)
        _restore_outcome(
            home, "Restore refused: %r is not a backup name. "
                  "Her record is untouched." % name)
        return False
    snapdir = _snapdir(home)
    tar_path = os.path.join(snapdir, name)
    if not os.path.isfile(tar_path):
        emit("RESTORE REFUSED — no backup named %s stands in %s."
             % (name, snapdir))
        _restore_outcome(
            home, "Restore refused: no backup named %s stands "
                  "held. Her record is untouched." % name)
        return False
    current = home.current
    live = home.individual

    live_head = None
    live_hist = os.path.join(live, "history.jsonl")
    if os.path.isfile(live_hist):
        live_head = History(live_hist).head()

    staging = os.path.join(current, "restore-staging")
    if os.path.isdir(staging):
        shutil.rmtree(staging)
    os.makedirs(staging)
    target = os.path.join(staging, "individual")
    try:
        report = portability_mod.import_individual(tar_path,
                                                   target)
    except Exception as exc:
        report = {"ok": False,
                  "detail": "the import raised %s: %s"
                            % (type(exc).__name__, exc),
                  "manifest": {}}
    if not report["ok"]:
        emit("RESTORE REFUSED — the backup %s did not verify: "
             "%s Her current record is untouched."
             % (name, report["detail"]))
        _restore_outcome(
            home, "Restore refused: the backup %s did not "
                  "verify (%s). Her current record is "
                  "untouched." % (name, report["detail"]))
        write_backup_files(home)
        return False
    manifest = report["manifest"]
    head = (manifest.get("identity") or {}).get("history_head") \
        or {}

    preserved_name = None
    if os.path.isdir(live):
        stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
        preserved_name = "pre-restore-" + stamp
        dest = os.path.join(current, preserved_name)
        n = 1
        while os.path.exists(dest):
            n += 1
            dest = os.path.join(
                current, "%s-%d" % (preserved_name, n))
            preserved_name = os.path.basename(dest)
        os.rename(live, dest)
    os.rename(target, live)
    shutil.rmtree(staging, ignore_errors=True)

    # The sitting belonged to the life that was set aside; the
    # restored life opens its own when he next speaks.
    chat_state = _chat_state(home.work)
    if chat_state.get("sitting") is not None:
        chat_state["sitting"] = None
        _save_chat_state(home.work, chat_state)
    state = engine._read_state(live)
    if state.get("creator_present"):
        state["creator_present"] = False
        engine._write_state(live, state)

    now = home.clock.now()
    hist = History(os.path.join(live, "history.jsonl"))
    hist.append("system.restored", "system", {
        "from_backup": name,
        "backup_exported_at": manifest.get("exported_at"),
        "restored_head_seq": head.get("seq"),
        "restored_head_hash": head.get("hash"),
        "pre_restore_head_seq":
            live_head[0] if live_head else None,
        "pre_restore_head_hash":
            live_head[1] if live_head else None,
        "pre_restore_preserved_as": preserved_name,
    }, life_day=engine._life_day(state, now), at=now)
    verification = History(
        os.path.join(live, "history.jsonl")).verify()
    new_head = History(
        os.path.join(live, "history.jsonl")).head()
    emit("Restored from %s — verified first (files, chain from "
         "genesis, folder, certificate). She resumes from "
         "record %s; the restoration itself is record %s. "
         "Chain: %s."
         % (name, head.get("seq"), new_head[0],
            "VERIFIED" if verification["ok"] else
            "FAILED %s" % verification))
    if preserved_name:
        emit("The life that had continued to record %s stands "
             "preserved at %s — moved aside, not erased."
             % (live_head[0] if live_head else "—",
                os.path.join(current, preserved_name)))
    else:
        emit("No live record stood to preserve.")
    if verification["ok"]:
        if preserved_name:
            aside = (" The life that had continued stands "
                     "preserved as %s — moved aside, not "
                     "erased." % preserved_name)
        else:
            aside = " No live record stood to preserve."
        _restore_outcome(
            home, "Restored from %s — she resumes from record "
                  "%s; the restoration itself is record %s in "
                  "her history, chain VERIFIED.%s"
                  % (name, head.get("seq"), new_head[0], aside))
    else:
        _restore_outcome(
            home, "Restore from %s landed, but the restored "
                  "chain FAILED verification: %s"
                  % (name, verification))

    state = engine._read_state(live)
    next_ev = schedule_mod.next_event(state, home.clock.now())
    real_epoch = home.clock.to_real_epoch(next_ev["at"])
    _write_json(os.path.join(home.work, "next_alarm.json"), {
        "kind": next_ev["kind"],
        "mode": home.mode,
        "at_virtual": next_ev["at"].isoformat(),
        "epoch_ms": int(real_epoch * 1000),
    })
    home.write_stream_files(next_ev)
    write_backup_files(home)
    return True


# --- main -----------------------------------------------------------------------

def main():
    import fcntl
    work = sys.argv[1]
    mode = sys.argv[2] if len(sys.argv) > 2 else "pass"
    os.makedirs(work, exist_ok=True)
    lines = []

    def emit(s):
        lines.append(s)
        print(s, flush=True)
        try:
            with open(os.path.join(work, "run.log"), "a") as fh:
                fh.write(s + "\n")
        except Exception:
            pass

    # The pass trace: written when a pass BEGINS, removed when
    # it ends. The screen reads it to say "a pass is running
    # since…" instead of showing a silently stale snapshot.
    trace_path = os.path.join(work, "pass-running.txt")

    def trace_begin():
        try:
            real = datetime.now().astimezone()
            with open(trace_path, "w", encoding="utf-8") as f:
                f.write(
                    "A pass is running (began %s real time) — "
                    "the record is being written; this screen "
                    "refreshes when it completes."
                    % real.strftime("%H:%M:%S"))
        except Exception:
            pass

    def trace_end():
        try:
            os.remove(trace_path)
        except OSError:
            pass

    # The waiting trace (Step 5 restore-lock fix): while a
    # deliberate start waits for the lock, <work>/waiting.txt
    # says so on screen, in the pass trace's idiom — so a long
    # pass reads as a wait, never as a loss. Written when the
    # wait begins, re-written if it goes missing mid-wait,
    # removed when the wait ends.
    wait_path = os.path.join(work, "waiting.txt")

    def wait_text():
        real = datetime.now().astimezone().strftime("%H:%M:%S")
        if mode == "restore":
            name = None
            pending = os.path.join(work, "pending-restore.txt")
            if os.path.isfile(pending):
                try:
                    with open(pending, encoding="utf-8") as f:
                        name = f.read().strip() or None
                except Exception:
                    name = None
            what = ("the restore of %s" % name) if name \
                else "the restore"
            return ("Restore waiting for the current pass "
                    "(began %s real time) — %s will run when "
                    "the pass completes. Nothing has been "
                    "restored yet, and the request is not lost."
                    % (real, what))
        if mode == "say":
            return ("Your message is waiting for the current "
                    "pass to finish (began %s real time) — it "
                    "will be delivered when the pass completes. "
                    "It is not lost." % real)
        if mode == "leave":
            return ("Leaving the room is waiting for the "
                    "current pass to finish (began %s real "
                    "time) — the sitting will close when it "
                    "completes." % real)
        if mode == "backup":
            return ("The backup is waiting for the current "
                    "pass to finish (began %s real time) — the "
                    "snapshot will be taken when it completes."
                    % real)
        if mode == "verify":
            return ("Checking the backups is waiting for the "
                    "current pass to finish (began %s real "
                    "time) — the status will be recomputed "
                    "when it completes." % real)
        return ("%s is waiting for the current pass to finish "
                "(began %s real time)." % (mode, real))

    def wait_write(text):
        try:
            with open(wait_path, "w", encoding="utf-8") as f:
                f.write(text)
        except Exception:
            pass

    def wait_end():
        try:
            os.remove(wait_path)
        except OSError:
            pass

    done = {"ok": False}

    def finish(code):
        # The runner-done marker: EVERY exit writes it, so the
        # app can reset the Restore buttons' labels when a
        # restore runner finishes, whatever the outcome —
        # "Restoring…" must never outlive the runner it names.
        try:
            _write_json(os.path.join(work, "runner-done.json"), {
                "mode": mode,
                "ok": bool(done["ok"]),
                "finished_epoch_ms": int(
                    datetime.now(timezone.utc).timestamp()
                    * 1000),
            })
        except Exception:
            pass
        return code

    lock_fh = open(os.path.join(work, "RUNNING.lock"), "w")
    if mode == "pass":
        try:
            fcntl.flock(lock_fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            emit("A pass or a conversation turn is already "
                 "running in this app — this start is leaving "
                 "it to run.")
            return finish(0)
    else:
        # A deliberate start WAITS for an in-flight pass to
        # finish. For a conversation turn that wait IS the
        # sitting rule; for a restore it is the whole request.
        # The wait has NO time limit and is never dropped
        # (Step 5 restore-lock fix, 2026-12-26 — the old
        # 180-second limit dropped restores and turns behind
        # long passes, silently: Log entry 28). While it
        # waits, waiting.txt says so on screen.
        wtext = None
        while True:
            try:
                fcntl.flock(lock_fh,
                            fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                if wtext is None:
                    wtext = wait_text()
                    emit("The %s is waiting for the running "
                         "pass to finish — it will run when "
                         "the pass completes; it is not "
                         "dropped." % mode)
                if not os.path.isfile(wait_path):
                    wait_write(wtext)
                time.sleep(2)
        wait_end()

    trace_begin()
    ok = True
    try:
        home = _Home(work, emit)
        if mode == "pass":
            ok, _halted = serve_pass(home, emit)
        elif mode == "say":
            pending = os.path.join(work, "pending-message.txt")
            text = None
            if os.path.isfile(pending):
                with open(pending, encoding="utf-8") as f:
                    text = f.read().strip()
                os.remove(pending)
            if not text:
                emit("No message was waiting to be sent.")
                ok = False
            else:
                ok = chat_turn(home, text, emit)
        elif mode == "leave":
            ok = chat_leave(home, emit)
        elif mode == "backup":
            if not home.ready:
                emit("No day shape is running yet — choose a "
                     "clock in the app first.")
                ok = False
            else:
                ok = take_snapshot(home, emit,
                                   reason="manual") is not None
        elif mode == "verify":
            if not home.ready:
                emit("No day shape is running yet — choose a "
                     "clock in the app first.")
                ok = False
            else:
                st = write_backup_files(home)
                for line in backup_status_lines(st):
                    emit(line)
                ok = True
        elif mode == "restore":
            pending = os.path.join(work, "pending-restore.txt")
            name = None
            if os.path.isfile(pending):
                with open(pending, encoding="utf-8") as f:
                    name = f.read().strip()
                os.remove(pending)
            if not name:
                emit("No backup was chosen to restore.")
                _restore_outcome(
                    home, "Restore did not run: no backup was "
                          "chosen. Nothing was restored; her "
                          "record is untouched.")
                ok = False
            elif not home.ready:
                emit("No day shape is running yet — choose a "
                     "clock in the app first.")
                _restore_outcome(
                    home, "Restore of %s did not run: no day "
                          "shape is running yet — choose a "
                          "clock in the app first. Nothing was "
                          "restored." % name)
                ok = False
            else:
                ok = restore_backup(home, name, emit)
        else:
            emit("Unknown mode: %s" % mode)
            ok = False
    except Exception:
        emit("STEP 2+3 RUNNER FAILED — unhandled error:")
        for line in traceback.format_exc(limit=3).splitlines():
            emit(line)
        ok = False
        if mode == "restore":
            try:
                _restore_outcome(
                    home, "Restore FAILED — the runner hit an "
                          "unhandled error (named in the "
                          "service log).")
            except Exception:
                pass
    finally:
        trace_end()
        wait_end()
    done["ok"] = ok
    return finish(0 if ok else 1)


if __name__ == "__main__":
    sys.exit(main())
