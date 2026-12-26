"""Step 1 phone test — A BIRTH ON THE PHONE (Ben's tap, 2026-12-25
21:56: "Phone test runs a birth on the phone").

Runs inside the Step 1 test APK's embedded Python. One run:
  1. A full birth, on this device, by the embedded engine — a
     labelled TEST individual (scripted test creator CREATOR_A, the
     house fixture; the real birth at Step 7 has Ben present in the
     Birth room — this is machinery proof, not that birth).
  2. Chain verification of the newborn's record.
  3. One engine tick at the individual's own next_cycle_at + 1 min
     (a disclosed test clock).
  4. The retrieval contract (Implementation Log entry 1) exercised
     against the newborn's record.
Lane disclosure: NVIDIA qwen/qwen4-35b-a3b — the lane that sealed
the server fixture (Ariel). A test lane; the real birth's lane is a
separate question. The result is written to <work>/result.json;
reopening the app shows the saved result and never re-runs a birth.
"""
import json
import os
import sys
import traceback
from datetime import datetime, timedelta

APP_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, APP_DIR)

# The lane check (below) may indict the phone's default route —
# classically an IPv6 black hole, where every connect hangs the
# full timeout while IPv4 answers at once. When it does, the
# runner sets MYGUY_FORCE_IPV4 and every process that imports
# this module (the runner, the tick, each birth child) filters
# address resolution to IPv4 for the rest of the run. Disclosed
# on screen whenever it engages.
if os.environ.get("MYGUY_FORCE_IPV4"):
    import socket as _socket
    _real_getaddrinfo = _socket.getaddrinfo

    def _ipv4_getaddrinfo(host, port, family=0, type=0, proto=0,
                          flags=0):
        return _real_getaddrinfo(host, port, _socket.AF_INET, type,
                                 proto, flags)

    _socket.getaddrinfo = _ipv4_getaddrinfo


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


def main():
    work = sys.argv[1]
    os.makedirs(work, exist_ok=True)
    result_path = os.path.join(work, "result.json")
    if os.path.exists(result_path):
        saved = json.load(open(result_path))
        if saved.get("ok"):
            for line in saved["lines"]:
                print(line)
            print("(saved result — no second birth was run)")
            return 0
        # A saved FAILURE never locks the test: it is shown once,
        # then the test runs again. Only a seal is final.
        print("Previous run failed; its last lines:")
        for line in saved["lines"][-3:]:
            print("  " + line)
        print("")

    lines = []

    def emit(s):
        lines.append(s)
        print(s, flush=True)

    def finish(ok):
        json.dump({"ok": ok, "lines": lines},
                  open(result_path, "w"), indent=1)
        return 0 if ok else 1

    emit("STEP 1 TEST — a birth on this phone")
    emit("Lane: NVIDIA qwen/qwen4-35b-a3b (test lane, disclosed)")
    emit("Creator: scripted test fixture (not Ben)")
    emit("")

    from dl import birth as birth_mod
    from dl import birth_fixtures, config, engine, retrieval
    from dl.history import History

    def lane_check():
        import socket as _s
        import time as _time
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
            t0 = _time.monotonic()
            try:
                req = urllib.request.Request(
                    _cfg.NVIDIA_BASE + "/chat/completions", data=body,
                    headers={"Authorization": "Bearer " + key,
                             "Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=120) as resp:
                    resp.read()
                dt = _time.monotonic() - t0
                emit("Lane check (%s): answered in %.1fs" % (label, dt))
                outcomes[label] = dt
            except Exception as e:
                dt = _time.monotonic() - t0
                reason = getattr(e, "reason", e)
                emit("Lane check (%s): FAILED after %.1fs — %s: %s"
                     % (label, dt, type(e).__name__, reason))
                outcomes[label] = None
            finally:
                _s.getaddrinfo = real
        if outcomes.get("default route") is None \
                and outcomes.get("IPv4 forced") is not None:
            os.environ["MYGUY_FORCE_IPV4"] = "1"
            emit("Verdict: the default route is a black hole; "
                 "this run forces IPv4 (disclosed).")
        elif outcomes.get("default route") is None:
            emit("Verdict: the lane does not answer this phone "
                 "tonight on either route.")
        return outcomes

    emit("Lane check first — one timed call, both routes…")
    lane_check()
    emit("")

    voice = RawLane(config.NVIDIA_BASE, "NVIDIA_API_KEY",
                    "qwen/qwen4-35b-a3b", "nvidia",
                    extra={"chat_template_kwargs":
                           {"enable_thinking": False}})

    # The lane's known wobble (measured 2026-12-25): Qwen4's
    # sitting-fold carry sometimes lands over the paper's 350-token
    # limit — attempt 6 died at 444, Ariel sealed, the server smoke
    # test died at 459. A test harness may re-roll the BIRTH (never
    # the fold, never the limit): up to 3 attempts, each on a fresh
    # folder, every attempt's outcome shown on screen. The first
    # seal wins; three failures is the lane's verdict, reported as
    # failure, not retried into a pass.
    #
    # Each attempt runs as a child process (birth_once.py) so this
    # runner can watch the record grow and report it as it lands:
    # a wait that shows its state, in the record's own terms.
    import subprocess
    import time

    def run_attempt(attempt, individual, budget_path):
        hist_path = os.path.join(individual, "history.jsonl")
        emit("Birth attempt %d of 3 — six stages, a few minutes…"
             % attempt)
        out_path = os.path.join(os.path.dirname(individual),
                                "birth_once.out")
        out_fh = open(out_path, "w")
        child = subprocess.Popen(
            [sys.executable,
             os.path.join(APP_DIR, "birth_once.py"),
             individual, budget_path],
            stdout=out_fh, stderr=subprocess.STDOUT,
            text=True)
        started = time.monotonic()
        seen = 0
        while child.poll() is None:
            time.sleep(4)
            try:
                with open(hist_path) as fh:
                    recs = [json.loads(l) for l in fh if l.strip()]
            except Exception:
                recs = []
            if len(recs) > seen:
                seen = len(recs)
                mins, secs = divmod(int(time.monotonic() - started), 60)
                emit("  …%d records · latest: %s · %dm%02ds in"
                     % (seen, recs[-1].get("kind", "?"), mins, secs))
        out_fh.close()
        out = open(out_path).read() if os.path.exists(out_path) else ""
        for line in out.splitlines():
            if line.startswith("SEALED "):
                return json.loads(line[len("SEALED "):])
            if line.startswith("FAILED "):
                emit("Attempt %d failed: %s"
                     % (attempt, line[len("FAILED "):][:200]))
                return None
        emit("Attempt %d ended without a verdict (exit %s)"
             % (attempt, child.returncode))
        return None

    summary = None
    individual = None
    budget_path = None
    for attempt in (1, 2, 3):
        individual = os.path.join(work, "attempt-%d" % attempt,
                                  "individual")
        budget_path = os.path.join(work, "attempt-%d" % attempt,
                                   "budget-state.json")
        os.makedirs(os.path.dirname(individual), exist_ok=True)
        summary = run_attempt(attempt, individual, budget_path)
        if summary is not None:
            emit("BIRTH SEALED — %s (%s)" % (summary.get("name"),
                                             summary.get("individual_id")))
            emit("  certificate sha256:%s…"
                 % summary["certificate_hash"][7:19])
            break
    if summary is None:
        emit("BIRTH FAILED on all 3 attempts — the lane's verdict.")
        return finish(False)

    try:
        h = History(os.path.join(individual, "history.jsonl"))
        recs = list(h.records())
        v = h.verify()
        assert v["ok"], v
        emit("CHAIN VERIFIED — %d records, head seq %s" % (len(recs),
                                                           recs[-1]["seq"]))
    except Exception:
        emit("VERIFY FAILED")
        emit(traceback.format_exc(limit=3))
        return finish(False)

    try:
        state = json.load(open(os.path.join(individual, "state.json")))
        if state.get("next_cycle_at"):
            nxt = datetime.fromisoformat(state["next_cycle_at"])
            tick_now = nxt + timedelta(minutes=1)
        else:
            # A just-sealed state carries no next_cycle_at yet —
            # the engine writes it on its first pass. Tick on the
            # disclosed test clock: born_at + 35 minutes.
            born = datetime.fromisoformat(state["born_at"])
            tick_now = born + timedelta(minutes=35)
        result = engine.tick(individual, budget_state=budget_path,
                             now=tick_now, voice=voice)
        emit("FIRST TICK RAN — actions: %s" % ", ".join(
            result.get("actions") or ["(none)"]))
    except Exception:
        emit("TICK FAILED")
        emit(traceback.format_exc(limit=3))
        return finish(False)

    try:
        r = retrieval.recall_memory(individual, seq=2)
        emit("RETRIEVAL — memory (seq 2, %s) in full; %d records of "
             "its hour kept; trim %s" % (r["memory"]["kind"],
                                         len(r["window"]),
                                         "applied" if r["trim"]["applied"]
                                         else "not needed"))
    except Exception:
        emit("RETRIEVAL FAILED")
        emit(traceback.format_exc(limit=3))
        return finish(False)

    emit("")
    emit("STEP 1 ON-PHONE BIRTH: PASS")
    return finish(True)


if __name__ == "__main__":
    sys.exit(main())
