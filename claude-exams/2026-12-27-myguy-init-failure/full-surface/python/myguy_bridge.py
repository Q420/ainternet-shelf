"""Chaquopy bridge for the native PaperButterfly My Guy app.

The record engine remains the authority. Room is a chat projection only.
"""
import contextlib
import fcntl
import hashlib
import io
import json
import os
import shutil
import sys
import time
from datetime import datetime, timezone

_ASSET_ROOT = None
_KEYS = {}
_ACTIVE = {}
_HOMES = {}
_LAST_OUTPUT = ""
_LAST_NATIVE_CALL_END = {}

SPECS = {
    "junie": {"slot":"junie","label":"Junie","dir":"home-a",
              "individual_id":"ind_198219f93dcf",
              "lane":{"provider":"nvidia","model":"qwen/qwen4-35b-a3b"}},
    "rowan": {"slot":"rowan","label":"Rowan","dir":"home-b",
              "individual_id":"ind_164b3e9228f1",
              "lane":{"provider":"gemini","model":"gemini-3.5-flash-lite"}},
}

def _configure_paths(work):
    from dl import config
    os.makedirs(os.path.join(work, "logs"), exist_ok=True)
    config.BASE_DIR = work
    config.ENV_PATH = os.path.join(work, ".env")
    config.LOG_DIR = os.path.join(work, "logs")
    config.EVENT_LOG = os.path.join(work, "logs", "events.jsonl")
    config.BUDGET_STATE = os.path.join(work, "logs", "budget-state.json")
    config.PROBE_RESULTS = os.path.join(work, "logs", "probe-results.json")
    for key, value in _KEYS.items():
        if value:
            os.environ[key] = value

def configure_keys(nvidia, gemini):
    global _KEYS
    _KEYS = {"NVIDIA_API_KEY": nvidia or "", "GEMINI_API_KEY": gemini or ""}
    for key, value in _KEYS.items():
        if value:
            os.environ[key] = value

def initialize(work, asset_root, nvidia="", gemini=""):
    global _ASSET_ROOT
    _ASSET_ROOT = asset_root
    configure_keys(nvidia, gemini)
    os.makedirs(work, exist_ok=True)
    _configure_paths(work)
    config_path = os.path.join(work, "dayshape-config.json")
    if not os.path.exists(config_path):
        _write_json(config_path, {"mode":"real"})
    result = run_action(work, "pass")
    # A process death must not leave creator presence stuck on. The
    # app restores to Life, not into a half-open sitting.
    from dl import engine
    for slot in SPECS:
        home, _runner, _s23, _s2 = _home(work, slot)
        if engine._read_state(home.individual).get("creator_present"):
            close_sitting(work, slot)
    return result

def _write_json(path, value):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, indent=1)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)

def _runtime(work):
    _configure_paths(work)
    if not _ASSET_ROOT:
        raise RuntimeError("Digital Life seed assets have not been installed.")
    import step6_main as runner
    import step23_chat_main as s23
    import step2_dayshape_main as s2
    runner.APP_DIR = _ASSET_ROOT
    runner.S2.APP_DIR = _ASSET_ROOT
    s23.APP_DIR = _ASSET_ROOT
    s23.S2.APP_DIR = _ASSET_ROOT
    s2.APP_DIR = _ASSET_ROOT
    return runner, s23, s2

def _home(work, slot):
    runner, s23, s2 = _runtime(work)
    if slot not in SPECS:
        raise ValueError("Unknown Digital Life home.")
    key = (os.path.abspath(work), slot)
    if key not in _HOMES:
        _HOMES[key] = runner.Home(work, SPECS[slot], "real", lambda _line: None)
    return _HOMES[key], runner, s23, s2

def _write_pending(work, action, slot, payload):
    if payload is None:
        return
    if isinstance(payload, str) and action in ("react", "tablereact"):
        payload = json.loads(payload)
    home_dir = SPECS.get(slot, {}).get("dir")
    if action == "table":
        path, content = os.path.join(work, "pending-table.txt"), str(payload)
    elif action == "react" and home_dir:
        path, content = os.path.join(work, home_dir, "pending-reaction.json"), json.dumps(payload)
    elif action == "tablereact" and home_dir:
        path, content = os.path.join(work, home_dir, "pending-table-reaction.json"), json.dumps(payload)
    elif action == "restore" and home_dir:
        path, content = os.path.join(work, home_dir, "pending-restore.txt"), str(payload)
    else:
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def run_action(work, action="refresh", slot=None, payload=None):
    global _LAST_OUTPUT
    runner, s23, s2 = _runtime(work)
    _write_pending(work, action, slot, payload)
    argv = sys.argv
    output = io.StringIO()
    try:
        sys.argv = [os.path.join(_ASSET_ROOT, "step6_main.py"), work, action]
        if slot:
            sys.argv.append(slot)
        with contextlib.redirect_stdout(output):
            code = runner.main()
    finally:
        sys.argv = argv
    _LAST_OUTPUT = output.getvalue()
    return json.dumps({"ok": code == 0, "code": code, "output": _LAST_OUTPUT})

def _attachment_descriptors(home, attachment_json):
    if not attachment_json:
        return [], ""
    try:
        rows = json.loads(attachment_json)
    except Exception:
        return [], ""
    if not isinstance(rows, list):
        return [], ""
    out, file_text = [], []
    store = os.path.join(home.work, "attachments")
    os.makedirs(store, exist_ok=True)
    for row in rows:
        src = row.get("fileURL") or row.get("file_url")
        if not src or not os.path.isfile(src):
            continue
        with open(src, "rb") as f:
            data = f.read()
        digest = hashlib.sha256(data).hexdigest()
        mime = row.get("mimeType") or row.get("mime_type") or "application/octet-stream"
        is_image = mime.startswith("image/")
        ext = {"image/png":".png","image/jpeg":".jpg","image/webp":".webp","image/gif":".gif"}.get(mime, ".bin")
        target = os.path.join(store, digest + ext)
        if not os.path.exists(target):
            with open(target, "wb") as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
        descriptor = {
            "kind":"image" if is_image else "file",
            "name":os.path.basename(src), "mime":mime,
            "sha256":"sha256:"+digest, "size_bytes":len(data),
            "stored":"attachments/"+digest+ext, "provenance":"ben-sent"
        }
        out.append(descriptor)
        if not is_image:
            file_text.append("[Attached file: %s]\n%s" % (
                descriptor["name"], data.decode("utf-8", "replace")))
    return out, "\n\n".join(file_text)


def _write_next_alarm(home):
    from dl import engine, schedule
    state = engine._read_state(home.individual)
    event = schedule.next_event(state, home.clock.now())
    _write_json(os.path.join(home.work, "next_alarm.json"), {
        "kind":event["kind"], "at":event["at"].isoformat(),
        "epoch_ms":int(home.clock.to_real_epoch(event["at"]) * 1000)
    })

def open_sitting(work, slot):
    """Mark a creator sitting open when the native chat surface is entered."""
    from dl import engine
    from dl.history import History
    import fcntl
    home, runner, s23, s2 = _home(work, slot)
    lock = open(os.path.join(work, "RUNNING.lock"), "a+")
    fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
    try:
        if runner._pause503_standing(home):
            raise RuntimeError("This home is in its 503 pause.")
        state = engine._read_state(home.individual)
        if state.get("paused"):
            raise RuntimeError("This home is paused.")
        chat_state = s23._chat_state(home.work)
        if not state.get("creator_present") or not chat_state.get("sitting"):
            head_seq = History(os.path.join(home.individual, "history.jsonl")).head()[0]
            state["creator_present"] = True
            engine._write_state(home.individual, state)
            chat_state["sitting"] = {
                "from_seq":head_seq, "carry":None, "folded_to_seq":head_seq
            }
            s23._save_chat_state(home.work, chat_state)
            try:
                engine.tick(home.individual, world_dir=home.world_dir,
                            budget_state=home.budget_path, now=home.clock.now(),
                            voice=home.voice, log_dir=home.log_dir)
            except engine.EngineHalt as exc:
                state = engine._read_state(home.individual)
                state["creator_present"] = False
                engine._write_state(home.individual, state)
                chat_state["sitting"] = None
                s23._save_chat_state(home.work, chat_state)
                home.write_stream_files()
                raise RuntimeError("Engine halted while opening the sitting: %s" % exc)
        home.write_stream_files()
        _write_next_alarm(home)
    finally:
        fcntl.flock(lock.fileno(), fcntl.LOCK_UN)
        lock.close()


def close_sitting(work, slot):
    """Close a creator sitting and wait for any in-flight turn to settle."""
    import fcntl
    from dl import engine
    home, runner, s23, s2 = _home(work, slot)
    lock = open(os.path.join(work, "RUNNING.lock"), "a+")
    fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
    try:
        state = engine._read_state(home.individual)
        if state.get("creator_present"):
            state["creator_present"] = False
            engine._write_state(home.individual, state)
        chat_state = s23._chat_state(home.work)
        chat_state["sitting"] = None
        s23._save_chat_state(home.work, chat_state)
        if not state.get("paused"):
            s23.serve_pass(home, lambda _line: None)
        else:
            _write_json(os.path.join(home.work, "next_alarm.json"), {"kind":"paused"})
        home.write_stream_files()
        peer_slot = "rowan" if slot == "junie" else "junie"
        peer, _runner, _s23, _s2 = _home(work, peer_slot)
        ordered = [home, peer] if slot == "junie" else [peer, home]
        runner.write_ui_state(work, ordered, "real")
    finally:
        fcntl.flock(lock.fileno(), fcntl.LOCK_UN)
        lock.close()

def prepare_turn(work, slot, text, attachment_json=""):
    """Append the creator's message and return the record-assembled prompt.

    The RUNNING.lock is held until commit_turn/abort_turn, serialising
    a sitting with scheduler/table/backup actions.
    """
    import fcntl
    from dl import assembler, engine, sitting
    from dl.history import History
    home, runner, s23, s2 = _home(work, slot)
    lock_path = os.path.join(work, "RUNNING.lock")
    os.makedirs(work, exist_ok=True)
    lock = open(lock_path, "a+")
    fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
    try:
        if runner._pause503_standing(home):
            raise RuntimeError("This home is in its 503 pause; no new input is accepted.")
        state = engine._read_state(home.individual)
        if state.get("paused"):
            raise RuntimeError("This home is paused.")
        if not home.ready:
            raise RuntimeError("The home is not ready.")
        hist_path = os.path.join(home.individual, "history.jsonl")
        history = History(hist_path)
        chat_state = s23._chat_state(home.work)
        now = home.clock.now()
        if not state.get("creator_present") or not chat_state.get("sitting"):
            head_seq = history.head()[0]
            state["creator_present"] = True
            engine._write_state(home.individual, state)
            chat_state["sitting"] = {
                "from_seq":head_seq, "carry":None, "folded_to_seq":head_seq
            }
            s23._save_chat_state(home.work, chat_state)
            try:
                engine.tick(home.individual, world_dir=home.world_dir,
                            budget_state=home.budget_path, now=now,
                            voice=home.voice, log_dir=home.log_dir)
            except engine.EngineHalt as exc:
                state = engine._read_state(home.individual)
                state["creator_present"] = False
                engine._write_state(home.individual, state)
                chat_state["sitting"] = None
                s23._save_chat_state(home.work, chat_state)
                home.write_stream_files()
                raise RuntimeError("Engine halted while opening the sitting: %s" % exc)
        state = engine._read_state(home.individual)
        descriptors, file_text = _attachment_descriptors(home, attachment_json)
        shown_text = text + ("\n\n" + file_text if file_text else "")
        body = {"text":shown_text}
        if descriptors:
            body["attachments"] = descriptors
            if len(descriptors) == 1:
                body["attachment"] = descriptors[0]
        life_day = engine._life_day(state, now)
        creator_record = history.append("conversation.message", "creator", body,
                                        life_day=life_day, at=now)
        sitting_state = chat_state["sitting"]
        turns = s23._sitting_turns(home, sitting_state["from_seq"])
        window = sitting.recent_window(turns, max_tokens=500)
        window_seqs = {turn["seq"] for turn in window}
        covered_to = sitting_state.get("folded_to_seq") or 0
        to_fold = [turn for turn in turns
                   if turn["seq"] not in window_seqs and turn["seq"] > covered_to]
        if to_fold:
            carry = sitting_state.get("carry")
            new_carry = sitting.fold_carry(
                home.voice, to_fold, prior_carry=carry,
                version=(carry.get("version", 1) + 1 if carry else 1))
            sitting_state["carry"] = new_carry
            sitting_state["folded_to_seq"] = new_carry["covers_to_seq"]
            s23._save_chat_state(home.work, chat_state)
        carry = sitting_state.get("carry")
        assembled = assembler.assemble(
            home.individual, sitting_turns=turns,
            carry_text=carry.get("text") if carry else None,
            query=text, now=now.isoformat())
        _write_next_alarm(home)
        peer_slot = "rowan" if slot == "junie" else "junie"
        peer_home, _runner, _s23, _s2 = _home(work, peer_slot)
        ordered_homes = [home, peer_home] if slot == "junie" else [peer_home, home]
        runner.write_ui_state(work, ordered_homes, "real")
        # Keep the engine's request guard and daily budget refusal in
        # front of the native streaming transport.
        inner_voice = getattr(home.voice, "inner", home.voice)
        request_messages = [
            {"role":"system", "content":assembled["text"]},
            {"role":"user", "content":shown_text},
        ]
        estimated_input = inner_voice.guard.check(request_messages, None, 1024) if inner_voice.guard else 0
        if inner_voice.daily:
            inner_voice.daily.check("conversation", estimated_input or 0)
        _ACTIVE[(os.path.abspath(work), slot)] = {"home":home, "lock":lock, "life_day":life_day,
                         "creator_seq":creator_record["seq"],
                         "estimated_input":estimated_input or 0,
                         "estimated_text":assembled["text"] + shown_text}
        return json.dumps({
            "system":assembled["text"], "user_text":shown_text,
            "lane":home.lane, "attachments":descriptors,
            "creator_seq":creator_record["seq"]
        }, ensure_ascii=False)
    except Exception as exc:
        if "creator_record" in locals():
            try:
                from dl.history import History
                History(os.path.join(home.individual, "history.jsonl")).append(
                    "system.turn_failed", "system",
                    {"phase":"preflight", "reason":str(exc)[:500]},
                    life_day=life_day, at=home.clock.now())
                home.write_stream_files()
            except Exception:
                pass
        fcntl.flock(lock.fileno(), fcntl.LOCK_UN)
        lock.close()
        raise


def wait_native_pace(slot):
    last = _LAST_NATIVE_CALL_END.get(slot)
    if last is not None:
        wait = 15.0 - (time.monotonic() - last)
        if wait > 0:
            time.sleep(wait)

def mark_native_pace_end(slot):
    _LAST_NATIVE_CALL_END[slot] = time.monotonic()

def set_pause(work, slot, attempt, wait_seconds=10):
    home, runner, s23, s2 = _home(work, slot)
    path = runner._pause503_path(home)
    with open(path, "w", encoding="utf-8") as f:
        f.write("The lane answered 503; same call retry %s of 3 in about %s seconds." %
                (attempt, wait_seconds))

def clear_pause(work, slot):
    home, runner, s23, s2 = _home(work, slot)
    runner._clear_pause(home)

def commit_turn(work, slot, reply, input_tokens=0, output_tokens=0):
    from dl import budget
    from dl.history import History
    active = _ACTIVE.pop((os.path.abspath(work), slot), None)
    if active is None:
        raise RuntimeError("No active Digital Life sitting turn.")
    home = active["home"]
    try:
        if reply and reply.strip():
            input_used = max(0, int(input_tokens or 0))
            output_used = max(0, int(output_tokens or 0))
            estimated = input_used + output_used <= 0
            used = input_used + output_used
            if estimated:
                from dl.tokens import estimate_tokens
                used = estimate_tokens(active["estimated_text"] + reply.strip())
            History(os.path.join(home.individual, "history.jsonl")).append(
                "conversation.message", "individual", {
                    "text":reply.strip(),
                    "provider":home.lane["provider"],
                    "model_identifier":home.lane["model"],
                    "usage":{"input_tokens":input_used, "output_tokens":output_used,
                             "budget_tokens":used, "estimated":estimated}
                }, life_day=active["life_day"], at=home.clock.now())
            if used:
                budget.DailyBudget(state_path=home.budget_path).spend("conversation", used)
        home.write_stream_files()
        try:
            import step23_chat_main as s23
            s23.write_backup_files(home)
        except Exception:
            pass
    finally:
        import fcntl
        fcntl.flock(active["lock"].fileno(), fcntl.LOCK_UN)
        active["lock"].close()


def record_turn_failure(work, slot, reason):
    active = _ACTIVE.get((os.path.abspath(work), slot))
    if active is None:
        return
    from dl.history import History
    home = active["home"]
    History(os.path.join(home.individual, "history.jsonl")).append(
        "system.turn_failed", "system",
        {"phase":"conversation", "reason":str(reason or "provider failure")[:500]},
        life_day=active["life_day"], at=home.clock.now())
    home.write_stream_files()

def abort_turn(work, slot):
    active = _ACTIVE.pop((os.path.abspath(work), slot), None)
    if active:
        import fcntl
        fcntl.flock(active["lock"].fileno(), fcntl.LOCK_UN)
        active["lock"].close()

def chat_history(work, slot):
    home, runner, s23, s2 = _home(work, slot)
    from dl.history import History
    out = []
    for rec in History(os.path.join(home.individual, "history.jsonl")).records():
        if rec.get("kind") != "conversation.message":
            continue
        body = rec.get("body") or {}
        attachments = body.get("attachments") or ([body["attachment"]] if body.get("attachment") else [])
        out.append({
            "id":rec["id"], "seq":rec["seq"], "at":rec["at"],
            "actor":rec.get("actor"), "text":body.get("text") or "",
            "model_identifier":body.get("model_identifier"),
            "provider":body.get("provider"), "usage":body.get("usage"),
            "attachments":attachments
        })
    return json.dumps(out, ensure_ascii=False)

def current_ui_state(work):
    path = os.path.join(work, "ui-state.json")
    if not os.path.isfile(path):
        return "{}"
    with open(path, encoding="utf-8") as f:
        return f.read()

def shutdown():
    for work, slot in list(_ACTIVE):
        abort_turn(work, slot)
