"""Step 2 test — THE DAY SHAPE ON THIS PHONE (build scope Step 2,
as settled 2026-12-26).

Runs inside the Step 2 test APK's embedded Python. The Java side
starts this runner (a) when the app is opened, (b) when an alarm
fires, and (c) after a device boot. Each invocation is a
RECONCILE-AND-SERVE pass:

  1. Read the individual's durable state (state.json in the
     on-device copy of the TEST fixture).
  2. Ask dl.schedule.next_event what a tick would next change,
     and when.
  3. While an event is due, run engine.tick at the current clock
     (one tick does wake / one cycle / consolidation / sleep,
     exactly per §8) and re-derive.
  4. Write <work>/next_alarm.json — the next event and the REAL
     wall-clock moment the Java side must wake this runner again —
     and <work>/status.txt, the plain-words screen.

Alarms therefore reconcile from durable state on every launch,
restart and boot: nothing about the schedule lives only in the
alarm. If the phone was off across an event, the first pass after
it fires the tick late — a delayed wake — and the engine's own
§8.5 suspension events record the gap. Nothing is backfilled and
nothing is hidden.

THE CLOCK — two modes, chosen once by Ben in the app and stored
in <work>/dayshape-config.json:

  real — the real day shape: real clock, §8 times as they stand
         (wake 07:30 +/- 30m, cycles 08:00-22:30, consolidation
         22:30, sleep 23:00, local). The gate's letter.
  test — a compressed test day on a DISCLOSED TEST CLOCK:
         1 real second = 1 minute of the individual's day (60x).
         The virtual day is the fixture's day 2, beginning at
         06:55 local. The mapping (virtual start, real start,
         scale) is itself durable (<work>/current/clock.json), so
         a restart reconciles the clock as well as the alarms.
         The record's timestamps in this mode are test-clock
         times; the screen says so, in those words.

The individual's home for this test is <work>/current/individual
— a COPY of the bundled Juniper fixture, copied once and then
lived in; the bundled fixture and the original are never written.
This scheduler runs the TEST fixture only. It is not a standing
tick for any real individual.

Lane disclosure: as in Step 1, the fixture carries no lane pin,
so ticks run on the test lineage's lane — NVIDIA
qwen/qwen4-35b-a3b through the PacedLane (15 s rests, Ben's
pacing ruling). In test-clock mode those real-time rests pass as
test-clock minutes; that is a property of the test clock and it
is disclosed here and in the build report.

creator_present (§8.6): the engine honours the flag in state —
cycles never fire while it is set, and the first tick after it
clears schedules the next cycle 10 minutes later. dl.schedule
honours it the same way (no cycle candidate while present). The
flag itself is set by the conversation layer, which arrives at
Step 3; nothing in this test app sets it. Wired here, exercised
at Step 3.
"""
import json
import os
import shutil
import sys
import time
import traceback
from datetime import datetime, timedelta, timezone

APP_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, APP_DIR)

TEST_SCALE = 60          # 1 real second = 1 test-clock minute
TEST_DAY_START_HOUR = 6  # the virtual day begins at 06:55 local
TEST_DAY_START_MIN = 55


def _apply_ipv4_filter():
    import socket as _socket
    real = _socket.getaddrinfo

    def filtered(host, port, family=0, type=0, proto=0, flags=0):
        return real(host, port, _socket.AF_INET, type, proto, flags)

    _socket.getaddrinfo = filtered


# The lane check may indict the phone's default route (the lineage's
# IPv6 black hole). Step 1's mechanism, carried: the verdict is
# persisted (<work>/current/route.json) and applied by every later
# invocation of this runner.
if os.environ.get("MYGUY_FORCE_IPV4"):
    _apply_ipv4_filter()


class PacedLane:
    """Ben's pacing ruling: a 15-second rest between the END of
    one call and the START of the next. Pacing only."""

    GAP_SECONDS = 15

    def __init__(self, inner, gap=None):
        self.inner = inner
        self.gap = self.GAP_SECONDS if gap is None else gap
        self._last_end = None

    def chat(self, *args, **kwargs):
        if self._last_end is not None:
            wait = self.gap - (time.monotonic() - self._last_end)
            if wait > 0:
                time.sleep(wait)
        try:
            return self.inner.chat(*args, **kwargs)
        finally:
            self._last_end = time.monotonic()


class RawLane:
    """One lane, raw — providers.chat with a voice-shaped .chat."""

    def __init__(self, base, key_name, model, provider, extra=None):
        self.base, self.key_name = base, key_name
        self.model, self.provider = model, provider
        self.extra = extra

    def chat(self, messages, tools=None, max_tokens=1024,
             purpose="conversation", temperature=None, tool_choice=None):
        from dl import config, providers
        return providers.chat(
            self.base, config.api_key(self.key_name), self.model,
            messages, tools=tools, max_tokens=max_tokens,
            temperature=temperature, provider=self.provider,
            tool_choice=tool_choice, extra_payload=self.extra,
            timeout=240)


def lane_check(emit):
    """Step 1's instrument, run once per test home: one timed raw
    call on the default route and one forcing IPv4. Persists the
    verdict to route.json. Returns True if the lane answered."""
    import socket as _s
    import urllib.request
    from dl import config as _cfg
    key = _cfg.api_key("NVIDIA_API_KEY")
    body = json.dumps({
        "model": "qwen/qwen4-35b-a3b",
        "messages": [{"role": "user", "content": "Reply: ok"}],
        "max_tokens": 8,
        "chat_template_kwargs": {"enable_thinking": False},
    }).encode()
    outcomes = {}
    for label, family in (("default route", None),
                          ("IPv4 forced", _s.AF_INET)):
        real = _s.getaddrinfo
        if family is not None:
            def forced(host, port, fam=0, type=0, proto=0,
                       flags=0, _real=real, _fam=family):
                return _real(host, port, _fam, type, proto, flags)
            _s.getaddrinfo = forced
        t0 = time.monotonic()
        try:
            req = urllib.request.Request(
                _cfg.NVIDIA_BASE + "/chat/completions", data=body,
                headers={"Authorization": "Bearer " + key,
                         "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=120) as resp:
                resp.read()
            outcomes[label] = time.monotonic() - t0
            emit("Lane check (%s): answered in %.1fs"
                 % (label, outcomes[label]))
        except Exception as e:
            outcomes[label] = None
            emit("Lane check (%s): FAILED after %.1fs — %s: %s"
                 % (label, time.monotonic() - t0,
                    type(e).__name__, getattr(e, "reason", e)))
        finally:
            _s.getaddrinfo = real
    force_ipv4 = outcomes.get("default route") is None \
        and outcomes.get("IPv4 forced") is not None
    if force_ipv4:
        emit("Verdict: the default route is a black hole; this "
             "test forces IPv4 (disclosed).")
    elif outcomes.get("default route") is None:
        emit("Verdict: the lane does not answer this phone "
             "tonight on either route.")
    return any(v is not None for v in outcomes.values()), force_ipv4


def _read_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def _write_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


class Clock:
    """The invocation's clock: real, or the disclosed test clock."""

    def __init__(self, mode, current_dir, fixture_state):
        from dl.engine import LOCAL_TZ
        self.mode = mode
        self.tz = LOCAL_TZ
        self.path = os.path.join(current_dir, "clock.json")
        self.mapping = None
        if mode == "test":
            self.mapping = _read_json(self.path)
            if not self.mapping:
                born = datetime.fromisoformat(
                    fixture_state["born_at"])
                born_local_date = born.astimezone(self.tz).date()
                day = born_local_date + timedelta(days=1)
                vstart = datetime(day.year, day.month, day.day,
                                  TEST_DAY_START_HOUR,
                                  TEST_DAY_START_MIN,
                                  tzinfo=self.tz)
                self.mapping = {
                    "virtual_start": vstart.isoformat(),
                    "real_start_epoch": time.time(),
                    "scale": TEST_SCALE,
                }
                _write_json(self.path, self.mapping)

    def now(self):
        if self.mode != "test":
            return datetime.now(self.tz)
        m = self.mapping
        vstart = datetime.fromisoformat(m["virtual_start"])
        elapsed_virtual = (time.time() - m["real_start_epoch"]) \
            * float(m["scale"])
        return vstart + timedelta(seconds=elapsed_virtual)

    def to_real_epoch(self, virtual_at):
        """The real wall-clock epoch (seconds) at which the test
        clock will read ``virtual_at``; identity in real mode."""
        if self.mode != "test":
            return virtual_at.timestamp()
        m = self.mapping
        vstart = datetime.fromisoformat(m["virtual_start"])
        delta = (virtual_at - vstart).total_seconds()
        return m["real_start_epoch"] + delta / float(m["scale"])


def serve(work, emit):
    """One reconcile-and-serve pass. Returns (ok, halted)."""
    from dl import config as dl_config
    from dl import engine
    from dl import schedule as schedule_mod
    from dl.history import History

    config = _read_json(os.path.join(work, "dayshape-config.json"))
    current = os.path.join(work, "current")
    individual = os.path.join(current, "individual")
    world_dir = os.path.join(current, "world")
    budget_path = os.path.join(current, "budget-state.json")
    log_dir = os.path.join(current, "logs")

    def write_alarm(obj):
        _write_json(os.path.join(work, "next_alarm.json"), obj)

    if not config or config.get("mode") not in ("real", "test"):
        emit("MY GUY — STEP 2 TEST · THE DAY SHAPE ON THIS PHONE")
        emit("")
        emit("No day shape is running yet. Choose in the app:")
        emit("the real day shape (real clock), or a compressed "
             "test day (disclosed test clock).")
        write_alarm({"kind": "none"})
        return True, False

    mode = config["mode"]
    first_run = not os.path.isdir(individual)
    if first_run:
        os.makedirs(log_dir, exist_ok=True)
        fixture_src = os.path.join(APP_DIR, "fixture", "individual")
        shutil.copytree(fixture_src, individual)
        world_src = os.path.join(APP_DIR, "world")
        if os.path.isdir(world_src):
            shutil.copytree(world_src, world_dir)
        else:
            os.makedirs(world_dir, exist_ok=True)
        emit("Test home created: a copy of the bundled fixture "
             "now lives in this app. The bundled fixture and the "
             "original are never written.")

    route = _read_json(os.path.join(current, "route.json"))
    if route is None:
        answered, force_ipv4 = lane_check(emit)
        route = {"force_ipv4": bool(force_ipv4),
                 "lane_answered": bool(answered)}
        _write_json(os.path.join(current, "route.json"), route)
        if not answered:
            emit("The lane does not answer; ticks that need the "
                 "lane will fail in the open and say so.")
    if route.get("force_ipv4"):
        _apply_ipv4_filter()

    fixture_state = engine._read_state(individual)
    clock = Clock(mode, current, fixture_state)
    voice = PacedLane(RawLane(
        dl_config.NVIDIA_BASE, "NVIDIA_API_KEY",
        "qwen/qwen4-35b-a3b", "nvidia",
        extra={"chat_template_kwargs": {"enable_thinking": False}}))

    hist_path = os.path.join(individual, "history.jsonl")

    def status_lines(next_ev, now, extra=()):
        state = engine._read_state(individual)
        h = History(hist_path)
        recs = list(h.records())
        v = h.verify()
        lines = []
        lines.append("MY GUY — STEP 2 TEST · THE DAY SHAPE ON "
                     "THIS PHONE")
        if mode == "test":
            lines.append("Mode: COMPRESSED TEST DAY — disclosed "
                         "test clock: 1 real second = 1 minute "
                         "of her day (60x). The record's times "
                         "are test-clock times.")
        else:
            lines.append("Mode: THE REAL DAY SHAPE — real clock; "
                         "§8 times as they stand.")
        lines.append("Individual: Juniper, the Phase 2 TEST "
                     "individual — this app works on a copy. "
                     "Not a standing tick for any real "
                     "individual.")
        lines.append("Lane: NVIDIA qwen/qwen4-35b-a3b — the "
                     "test lineage's lane (the fixture carries "
                     "no lane pin; disclosed).")
        lines.append("")
        lines.append("Chain: %s — %d records, head seq %s"
                     % ("VERIFIED" if v["ok"] else "FAILED %s" % v,
                        len(recs), recs[-1]["seq"] if recs else "—"))
        lines.append("Clock now: %s"
                     % now.strftime("%A %d %B %Y, %H:%M"))
        lines.append("State: %s · day %s · cycles today: %s of "
                     "6–12 · creator present: %s"
                     % (state.get("status") or "—",
                        state.get("life_day") or "—",
                        state.get("cycles_today") or 0,
                        "yes" if state.get("creator_present")
                        else "no"))
        lines.extend(extra)
        lines.append("")
        lines.append("Last committed events:")
        for r in recs[-8:]:
            at = engine._parse_dt(r.get("at"))
            when = at.astimezone(clock.tz).strftime("%d %b %H:%M") \
                if at else "—"
            lines.append("  %s  %s" % (when, r["kind"]))
        lines.append("")
        if next_ev is None:
            lines.append("Next event: none — the schedule is "
                         "stopped (see above).")
        else:
            real_at = datetime.fromtimestamp(
                clock.to_real_epoch(next_ev["at"]), tz=timezone.utc
            ).astimezone(clock.tz)
            lines.append("Next event: %s at %s%s"
                         % (next_ev["kind"],
                            next_ev["at"].strftime("%H:%M"),
                            " (test-clock time)" if mode == "test"
                            else ""))
            lines.append("Alarm set for %s real time."
                         % real_at.strftime("%H:%M:%S"))
        return lines

    halted = False
    served = []
    for _ in range(4):
        state = engine._read_state(individual)
        now = clock.now()
        ev = schedule_mod.next_event(state, now)
        if now < ev["at"]:
            break
        try:
            result = engine.tick(
                individual, world_dir=world_dir,
                budget_state=budget_path, now=now, voice=voice,
                log_dir=log_dir)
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
                      % (ev["kind"],
                         now.strftime("%H:%M"),
                         ", ".join(result.get("actions")
                                   or ["(nothing due)"])))
        emit(served[-1])

    state = engine._read_state(individual)
    now = clock.now()
    emit("")
    if halted:
        write_alarm({"kind": "halted", "mode": mode})
        for line in status_lines(None, now, extra=served):
            emit(line)
        return False, True

    ev = schedule_mod.next_event(state, now)
    real_epoch = clock.to_real_epoch(ev["at"])
    write_alarm({
        "kind": ev["kind"],
        "mode": mode,
        "at_virtual": ev["at"].isoformat(),
        "epoch_ms": int(real_epoch * 1000),
    })
    for line in status_lines(ev, now, extra=served):
        emit(line)
    return True, False


def main():
    work = sys.argv[1]
    os.makedirs(work, exist_ok=True)
    status_path = os.path.join(work, "status.txt")
    lines = []

    def emit(s):
        lines.append(s)
        print(s, flush=True)
        try:
            with open(os.path.join(work, "run.log"), "a") as fh:
                fh.write(s + "\n")
        except Exception:
            pass

    # One pass owns the schedule at a time. A second start (the
    # app reopened while a pass lives) never starts a second pass
    # into the same record: it reports and leaves.
    import fcntl
    lock_fh = open(os.path.join(work, "RUNNING.lock"), "w")
    try:
        fcntl.flock(lock_fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        emit("A pass is already running in this app — this start "
             "is leaving it to run.")
        return 0

    try:
        ok, _halted = serve(work, emit)
    except Exception:
        emit("STEP 2 RUNNER FAILED — unhandled error:")
        for line in traceback.format_exc(limit=3).splitlines():
            emit(line)
        ok = False
    # status.txt carries the LAST full status block: everything
    # from the final header line onward.
    try:
        idx = max(i for i, l in enumerate(lines)
                  if l.startswith("MY GUY — STEP 2 TEST"))
        with open(status_path, "w") as fh:
            fh.write("\n".join(lines[idx:]) + "\n")
    except Exception:
        pass
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
