"""My Guy — two seeded Digital Life homes on the PaperButterfly Android app.

The Compose chat remains the visible conversation surface. This runner
owns the private homes, record chains, cycle machinery, memory, budgets,
backups, and shared-space state. The native streaming responder calls
myguy_bridge.prepare_turn/commit_turn around the provider request; the
runner writes Life-surface state from the durable records.

The packaged seed folders are copied byte-for-byte into independent
private homes on first launch. Certificates, birth histories, memories,
and lane.json are not rewritten. The living lane is validated against
the commissioned pin before the home is accepted.

Shared surfaces are ordered Door, then Table, then Work File. The Door
cycle tools are enabled only after both homes have creator+individual
conversation records. Individuals can send from follow/write cycles;
the creator's Door surface is watch-only. Table is a live two-home blind
sitting, published together, with cycle resumption +10 minutes after
close. Individuals can read and append to the Work File; the creator
surface is read-only.

Image attachments from the native chat are copied into the selected
home's private attachment store under SHA-256, recorded with provenance,
and delivered as vision input on that home's pinned lane. Text-file and
document attachment pickers are not part of this native build.

The 503 conversation rule pauses about 10 seconds and retries the same
call up to three times. During the pause the home rejects new input.
No lane fallback is used.

There is no admission or birth flow in this build: the two commissioned
individuals are seeded directly. The native Life surface renders their
records, memories, reports, backup state, Door, Table, and Work File.
"""
import base64
import hashlib
import json
import os
import shutil
import sys
import time
import traceback
from datetime import datetime, timezone

APP_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, APP_DIR)

import step2_dayshape_main as S2
import step23_chat_main as S23
from step2_dayshape_main import Clock, PacedLane

HEADER = "MY GUY - STEP 6 - TWO HOMES"

# The two homes of this stage. slot/label are Ben's display
# labels for the houses (entry 40 for hers); lane is the test
# wiring mirroring each real individual's pin (hers NVIDIA
# Qwen4, his Gemini - A16: nobody moves).
HOMES = [
    {"slot": "junie", "label": "Junie", "dir": "home-a",
     "individual_id": "ind_198219f93dcf",
     "lane": {"provider": "nvidia",
              "model": "qwen/qwen4-35b-a3b"}},
    {"slot": "rowan", "label": "Rowan", "dir": "home-b",
     "individual_id": "ind_164b3e9228f1",
     "lane": {"provider": "gemini",
              "model": "gemini-3.5-flash-lite"}},
]
LIVE_INDIVIDUAL_IDS = tuple(h["individual_id"] for h in HOMES)

def _seed_home(spec, destination, emit):
    """Copy one packaged individual into its private home on first use."""
    source = os.path.realpath(os.path.join(
        APP_DIR, "seed", spec["individual_id"]))
    seed_root = os.path.realpath(os.path.join(APP_DIR, "seed"))
    if os.path.commonpath((seed_root, source)) != seed_root:
        raise ValueError("seed path escapes packaged seed directory")
    if not os.path.isdir(source):
        raise RuntimeError("Packaged seed folder missing: seed/%s" % spec["individual_id"])
    if os.path.exists(destination):
        raise RuntimeError("Refusing to overwrite an existing private home: %s" % destination)
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copytree(source, destination)
    cert = _read_json(os.path.join(destination, "certificate.json")) or {}
    if cert.get("individual_id") != spec["individual_id"]:
        shutil.rmtree(destination, ignore_errors=True)
        raise RuntimeError("Seed certificate identity does not match %s" % spec["label"])
    # The seed already carries the ruled living lane. Validate it and
    # preserve lane.json byte-for-byte; the certificate's genesis lane
    # remains historical and is never rewritten.
    lane = _read_json(os.path.join(destination, "lane.json")) or {}
    if lane.get("provider") != spec["lane"]["provider"] or lane.get("model") != spec["lane"]["model"]:
        shutil.rmtree(destination, ignore_errors=True)
        raise RuntimeError("Seed living lane does not match the pinned lane for %s" % spec["label"])
    emit("Seeded %s from seed/%s; certificate, lane, history and memories copied intact." % (
        spec["label"], spec["individual_id"]))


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


def _read_text(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except Exception:
        return None


# --- voices ---------------------------------------------------------------------

def _make_home_voice(home):
    """The home's own lane voice, built from ITS lane pin:
    engine-shaped (LaneVoice / GeminiVoice) with the home's
    own DailyBudget and the request guard, so every call -
    attachments included - is charged to this home's ledger.
    PacedLane carries Ben's 15-second pacing ruling. The
    MYGUY_VOICE_DOUBLE stands in only on a server, disclosed."""
    # These two homes always use their pinned live lanes.
    double = None if home.individual_id() in LIVE_INDIVIDUAL_IDS else S23._voice_double()
    if double is not None:
        from dl import engine as _engine
        inner = _engine._FakeVoice()
        if double[0] == "slow":
            return S23._SlowVoice(inner, double[1]), True
        return inner, True
    from dl import budget as budget_mod
    daily = budget_mod.DailyBudget(state_path=home.budget_path)
    guard = budget_mod.RequestGuard()
    pin = home.lane
    if pin["provider"] in ("gemini", "google"):
        from dl.gemini_voice import GeminiVoice
        inner = GeminiVoice(daily=daily, guard=guard,
                            model=pin["model"])
    else:
        from dl.lane_voice import LaneVoice
        inner = LaneVoice(pin["provider"], pin["model"],
                          daily=daily, guard=guard)
    return PacedLane(inner), False


# --- one home ---------------------------------------------------------------------

class Home:
    """One home of the two: the step23 _Home attribute surface
    (so the proven serve/backup/restore machinery runs on it
    unchanged), with per-home seeding, lane and disclosures."""

    def __init__(self, top_work, spec, mode, emit):
        self.top_work = top_work
        self.spec = spec
        self.slot = spec["slot"]
        self.label = spec["label"]
        self.lane = spec["lane"]
        self.work = os.path.join(top_work, spec["dir"])
        self.emit = emit
        self.current = os.path.join(self.work, "current")
        self.individual = os.path.join(self.current, "individual")
        self.world_dir = os.path.join(self.current, "world")
        self.budget_path = os.path.join(self.current,
                                        "budget-state.json")
        self.log_dir = os.path.join(self.current, "logs")
        self.mode = mode
        self.clock = None
        self.voice = None
        self.double = False
        self.ready = False
        if not os.path.isdir(self.individual):
            _seed_home(spec, self.individual, emit)
        cert = self.cert()
        if cert.get("individual_id") != spec["individual_id"]:
            raise RuntimeError("Private home identity mismatch for %s" % self.label)
        lane = _read_json(os.path.join(self.individual, "lane.json")) or {}
        if lane.get("provider") != spec["lane"]["provider"] or lane.get("model") != spec["lane"]["model"]:
            raise RuntimeError("Private home living lane no longer matches the pinned lane for %s" % self.label)
        os.makedirs(self.log_dir, exist_ok=True)
        if not os.path.isdir(self.world_dir):
            world_src = os.path.join(APP_DIR, "world")
            if os.path.isdir(world_src):
                shutil.copytree(world_src, self.world_dir)
            else:
                os.makedirs(self.world_dir, exist_ok=True)
        if mode not in ("real", "test"):
            return
        from dl import engine
        state = engine._read_state(self.individual)
        self.clock = Clock(mode, self.current, state)
        self.voice, self.double = _make_home_voice(self)
        self.ready = True

    # -- identity, from the record --

    def cert(self):
        return _read_json(os.path.join(self.individual,
                                       "certificate.json")) or {}

    def display_name(self):
        name = self.cert().get("name")
        return name if name else "name open"

    def individual_id(self):
        return self.cert().get("individual_id")

    def disclosures(self):
        lines = []
        if self.mode == "test":
            lines.append(
                "Mode: COMPRESSED TEST DAY - disclosed test "
                "clock: 1 real second = 1 minute of the day "
                "(60x). The record's times are test-clock times.")
        else:
            lines.append("Mode: THE REAL DAY SHAPE - real "
                         "clock; section 8 times as they stand.")
        lines.append("Home %s: individual %s; private working copy. Packaged seed is not written." % (self.label, self.individual_id()))
        lines.append("Living lane: %s %s." % (self.lane["provider"], self.lane["model"]))
        if self.double:
            lines.append(
                "Voice: A LOCAL TEST DOUBLE "
                "(MYGUY_VOICE_DOUBLE) - scripted replies, no "
                "real lane calls. Server-side proof only; the "
                "app never sets this.")
        return lines

    def chain_line(self, next_ev=None):
        from dl.history import History
        h = History(os.path.join(self.individual,
                                 "history.jsonl"))
        recs = list(h.records())
        v = h.verify()
        line = "Chain: %s - %d records, head seq %s" % (
            "VERIFIED" if v["ok"] else "FAILED %s" % v,
            len(recs), recs[-1]["seq"] if recs else "-")
        if next_ev is not None:
            line += " - next: %s at %s%s" % (
                next_ev["kind"],
                next_ev["at"].strftime("%H:%M"),
                " (test-clock time)" if self.mode == "test"
                else "")
        return line

    def write_stream_files(self, next_ev=None, status_block=None):
        entries = S23.render_stream(self.individual)
        chain = self.chain_line(next_ev)
        chat = [HEADER] + self.disclosures() + [""]
        chat.extend(entries)
        chat.append("")
        chat.append(chain)
        with open(os.path.join(self.work, "chat.txt"), "w",
                  encoding="utf-8") as f:
            f.write("\n".join(chat) + "\n")
        with open(os.path.join(self.work, "status-line.txt"),
                  "w", encoding="utf-8") as f:
            f.write(chain + "\n")
        if status_block is not None:
            with open(os.path.join(self.work, "status.txt"),
                      "w", encoding="utf-8") as f:
                f.write("\n".join(status_block) + "\n")
        return entries


def _shared_dir(top_work):
    path = os.path.join(top_work, "shared")
    os.makedirs(path, exist_ok=True)
    return path


def _pause503_path(home):
    return os.path.join(home.work, "pause-503.txt")


def _pause503_standing(home):
    """A fresh 503 pause trace locks the home's input (entry
    34: no new input during the pause). The trace is written
    when a pause begins and removed when the call settles; a
    trace older than 120 real seconds is a dead pause's
    leftover and does not lock."""
    path = _pause503_path(home)
    if not os.path.isfile(path):
        return False
    return (time.time() - os.path.getmtime(path)) < 120


def _make_on_pause(home, emit):
    def on_pause(attempt, wait_s):
        real = datetime.now().astimezone()
        with open(_pause503_path(home), "w", encoding="utf-8") as f:
            f.write("The lane answered 503 at %s real time - "
                    "the call is PAUSED, not failed (the 503 "
                    "rule, entry 34): it retries the same call "
                    "in about %d seconds (retry %d of 3). No "
                    "new input is taken into this home while "
                    "the pause stands, and nothing has been "
                    "written as if the call succeeded."
                    % (real.strftime("%H:%M:%S"), int(wait_s),
                       attempt))
        emit("503 in home %s - pausing ~%ds, retry %d of 3 "
             "(the same call, the same lane)."
             % (home.label, int(wait_s), attempt))
    return on_pause


def _clear_pause(home):
    try:
        os.remove(_pause503_path(home))
    except OSError:
        pass


# --- the conversation turn (with A19 attachments) --------------------------------

_IMAGE_MIME_EXT = {"image/png": ".png", "image/jpeg": ".jpg",
                   "image/webp": ".webp", "image/gif": ".gif"}


def _load_attachment(home, emit):
    """Read <home>/pending-attachment.json (and consume it).
    Returns (descriptor, user_content) where user_content is
    either None (no attachment), a parts list (image), or the
    text to append to Ben's message (file). The attachment's
    bytes are stored in the home's attachments/ folder under
    their SHA-256 before anything is sent."""
    path = os.path.join(home.work, "pending-attachment.json")
    if not os.path.isfile(path):
        return None, None
    spec = _read_json(path)
    try:
        os.remove(path)
    except OSError:
        pass
    if not isinstance(spec, dict):
        emit("The attachment note could not be read - the "
             "message was sent without it, and the record "
             "says so below.")
        return {"kind": "unreadable"}, None
    src = os.path.join(home.work, spec.get("file") or "")
    if not os.path.isfile(src):
        emit("The attached file is missing from the home's "
             "incoming folder - the message was sent without "
             "it; nothing was invented in its place.")
        return {"kind": "missing", "name": spec.get("name")}, None
    with open(src, "rb") as f:
        data = f.read()
    sha = hashlib.sha256(data).hexdigest()
    store_dir = os.path.join(home.work, "attachments")
    os.makedirs(store_dir, exist_ok=True)
    kind = spec.get("kind")
    if kind == "image":
        mime = spec.get("mime") or "image/png"
        ext = _IMAGE_MIME_EXT.get(mime, ".png")
        stored = os.path.join(store_dir, sha + ext)
        if not os.path.exists(stored):
            with open(stored, "wb") as f:
                f.write(data)
        descriptor = {
            "kind": "image", "name": spec.get("name"),
            "mime": mime, "sha256": "sha256:" + sha,
            "size_bytes": len(data),
            "stored": "attachments/" + sha + ext,
            "provenance": "ben-sent",
        }
        data_url = "data:%s;base64,%s" % (
            mime, base64.b64encode(data).decode("ascii"))
        return descriptor, [{"type": "image_url",
                             "image_url": {"url": data_url}}]
    # A file: its contents enter her context with the message.
    text = data.decode("utf-8", errors="replace")
    stored = os.path.join(store_dir, sha + ".bin")
    if not os.path.exists(stored):
        with open(stored, "wb") as f:
            f.write(data)
    descriptor = {
        "kind": "file", "name": spec.get("name"),
        "mime": spec.get("mime"), "sha256": "sha256:" + sha,
        "size_bytes": len(data), "chars": len(text),
        "stored": "attachments/" + sha + ".bin",
        "provenance": "ben-sent",
    }
    return descriptor, text


def chat_turn6(home, text, emit):
    """One conversation turn for one home, under the caller's
    lock - step23's sitting machinery with the home's own
    name, the 503 rule around the call, and A19 attachments."""
    from dl import assembler as assembler_mod
    from dl import engine
    from dl import sitting as sitting_mod
    from dl import social as social_mod
    from dl.history import History

    if not home.ready:
        emit("No day shape is running yet - choose a clock in "
             "the app first.")
        return False
    if _pause503_standing(home):
        emit("This home is inside a 503 pause (entry 34): no "
             "new input is taken until the paused call "
             "settles. Your message was NOT recorded.")
        return False
    work = home.work
    hist_path = os.path.join(home.individual, "history.jsonl")
    chat_state = S23._chat_state(work)
    state = engine._read_state(home.individual)
    now = home.clock.now()

    if not state.get("creator_present"):
        head_seq = History(hist_path).head()[0]
        state["creator_present"] = True
        engine._write_state(home.individual, state)
        chat_state["sitting"] = {
            "from_seq": head_seq, "carry": None,
            "folded_to_seq": head_seq}
        S23._save_chat_state(work, chat_state)
        emit("- The sitting opens in home %s. Her cycles are "
             "suspended while you are here (section 8.6)."
             % home.label)
        try:
            engine.tick(home.individual,
                        world_dir=home.world_dir,
                        budget_state=home.budget_path,
                        now=home.clock.now(), voice=home.voice,
                        log_dir=home.log_dir)
        except engine.EngineHalt as exc:
            emit("ENGINE HALTED at the sitting's opening tick: "
                 "%s - your message was NOT recorded." % exc)
            return False
    sitting = chat_state["sitting"]
    life_day = engine._life_day(state, now)

    descriptor, attach = _load_attachment(home, emit)
    shown_text = text
    if descriptor and descriptor.get("kind") == "file" \
            and isinstance(attach, str):
        shown_text = (text + "\n\n[Attached file: %s]\n%s"
                      % (descriptor.get("name"), attach))
    body = {"text": shown_text}
    if descriptor:
        body["attachment"] = descriptor
    hist = History(hist_path)
    hist.append("conversation.message", "creator", body,
                life_day=life_day, at=now)
    emit("Ben: %s" % text)
    if descriptor:
        emit("- Attachment stored with the record: %s %s "
             "(%s, sha256 %s...)."
             % (descriptor.get("kind"),
                descriptor.get("name") or "",
                descriptor.get("mime") or "",
                (descriptor.get("sha256") or "")[7:19]))

    turns = S23._sitting_turns(home, sitting["from_seq"])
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
            S23._save_chat_state(work, chat_state)
            emit("- The sitting's earlier turns were folded "
                 "into her carry (seqs %s-%s)."
                 % (new_carry["covers_from_seq"],
                    new_carry["covers_to_seq"]))
        except sitting_mod.SittingFoldError as exc:
            emit("- The sitting fold failed: %s. The reply "
                 "below is drawn from the verbatim window "
                 "only." % exc)
    carry = sitting.get("carry")
    carry_text = carry.get("text") if carry else None

    if descriptor and descriptor.get("kind") == "image" \
            and isinstance(attach, list):
        user_content = [{"type": "text", "text": text}] + attach
    else:
        user_content = shown_text
    try:
        assembled = assembler_mod.assemble(
            home.individual, sitting_turns=turns,
            carry_text=carry_text, query=text,
            now=home.clock.now().isoformat())
        result = social_mod.call_with_503_rule(
            lambda: home.voice.chat(
                [{"role": "system",
                  "content": assembled["text"]},
                 {"role": "user", "content": user_content}],
                tools=None, max_tokens=1024,
                purpose="conversation"),
            on_pause=_make_on_pause(home, emit))
    except social_mod.ProviderPause as exc:
        emit("HER REPLY FAILED on pinned lane %s/%s: %s - your message stands in the record; no reply was invented for her." % (home.lane["provider"], home.lane["model"], exc))
        home.write_stream_files()
        return False
    except Exception as exc:
        emit("HER REPLY FAILED on pinned lane %s/%s: %s: %s - your message stands in the record; no reply was invented for her." % (home.lane["provider"], home.lane["model"], type(exc).__name__, exc))
        home.write_stream_files()
        return False
    finally:
        _clear_pause(home)
    reply = getattr(result, "content", None)
    if isinstance(reply, str) and reply.strip():
        History(hist_path).append(
            "conversation.message", "individual",
            {"text": reply.strip()},
            life_day=life_day, at=home.clock.now())
        emit("%s: %s" % (home.display_name(), reply.strip()))
    else:
        emit("She did not reply - the lane returned no text. "
             "Your message stands in the record; nothing was "
             "put in her mouth.")
    home.write_stream_files()
    try:
        S23.write_backup_files(home)
    except Exception:
        pass
    return True


def chat_leave6(home, emit):
    from dl import engine
    if not home.ready:
        emit("No day shape is running yet.")
        return False
    state = engine._read_state(home.individual)
    if state.get("creator_present"):
        state["creator_present"] = False
        engine._write_state(home.individual, state)
        emit("- The sitting closes in home %s. Her next cycle "
             "is scheduled 10 minutes after you leave "
             "(section 8.6)." % home.label)
    chat_state = S23._chat_state(home.work)
    chat_state["sitting"] = None
    S23._save_chat_state(home.work, chat_state)
    if state.get("paused"):
        emit("Home %s is paused - no pass runs until it is "
             "resumed." % home.label)
        home.write_stream_files()
        return True
    ok, _halted = S23.serve_pass(home, emit)
    return ok


# --- the table ---------------------------------------------------------------------

def run_table_action(top_work, homes, emit):
    from dl import social as social_mod
    pending = os.path.join(top_work, "pending-table.txt")
    prompt = _read_text(pending)
    if os.path.isfile(pending):
        os.remove(pending)
    if not prompt or not prompt.strip():
        emit("No table prompt was waiting.")
        return False
    prompt = prompt.strip()
    shared = _shared_dir(top_work)
    # Homes are keyed by slot at shared spaces. Slots remain the
    # stable key for the two individuals.
    home_dicts = [{"id": h.slot, "dir": h.individual}
                  for h in homes]
    voices = {h.slot: h.voice for h in homes}

    def pause_factory(home_dict):
        home = next(h for h in homes
                    if h.slot == home_dict["id"])
        return _make_on_pause(home, emit)

    try:
        published = social_mod.run_table(
            shared, home_dicts, prompt, voices,
            on_pause_factory=pause_factory,
            on_open=lambda: write_ui_state(
                top_work, homes, homes[0].mode))
    finally:
        for h in homes:
            _clear_pause(h)
    _write_json(os.path.join(top_work, "table-last.json"),
                published)
    emit("The table has closed. Outcomes: %s. Both homes' "
         "cycles resume at %s."
         % (", ".join("%s %s" % (o["home"], o["outcome"])
                      for o in published["outcomes"]),
            published["resume_at"]))
    for h in homes:
        S23.serve_pass(h, emit)
    return True


def restore_action(top_work, homes, home, emit):
    pending = os.path.join(home.work, "pending-restore.txt")
    name = _read_text(pending)
    if os.path.isfile(pending):
        os.remove(pending)
    if not name or not name.strip():
        emit("No backup was chosen to restore.")
        return False
    name = name.strip()
    other = next(h for h in homes if h is not home)
    from dl.history import History
    other_head_before = None
    try:
        other_head_before = History(os.path.join(
            other.individual, "history.jsonl")).head()[0]
    except Exception:
        pass
    ok = S23.restore_backup(home, name, emit)
    if not ok:
        return False
    # A18 closing 7: the restoration is noticed in the OTHER
    # home (with a divergence summary) and in the work file.
    # No backfilled shared past: the notice is written now, in
    # the present, in both places.
    from dl import engine
    from dl import social as social_mod
    state = engine._read_state(home.individual)
    head = History(os.path.join(
        home.individual, "history.jsonl")).head()[0]
    summary = ("Restore notice: home %s was restored from "
               "backup %s and resumes from record %s. This "
               "home's record stands at record %s, untouched "
               "by the restore - the two records have "
               "diverged exactly there: one restoration, "
               "recorded in the restored home, noticed here, "
               "with no shared past backfilled."
               % (home.label, name, head, other_head_before))
    History(os.path.join(other.individual,
                         "history.jsonl")).append(
        "system.restore_notice", "system",
        {"about_home": home.individual_id(),
         "from_backup": name, "restored_head_seq": head,
         "this_home_head_seq": other_head_before,
         "summary": summary},
        life_day=int(engine._read_state(
            other.individual).get("life_day") or 1),
        at=home.clock.now())
    try:
        social_mod.workfile_append(
            _shared_dir(top_work), home.individual_id(),
            home.individual,
            "Restore notice (written by this home's machinery "
            "at the restore, per A18 closing 7): I was "
            "restored from backup %s and resume from record "
            "%s. The other home has been told in its own "
            "record; no shared past was backfilled."
            % (name, head), at=home.clock.now())
    except Exception as exc:
        emit("The restore landed and the other home was "
             "told, but the work-file notice failed: %s: %s"
             % (type(exc).__name__, exc))
    emit("Closing 7: the other home (%s) carries the restore "
         "notice in its record, and the notice stands in the "
         "work file." % other.label)
    other.write_stream_files()
    S23.serve_pass(home, emit)
    return True


# --- the surfaces' data (ui-state.json) ------------------------------------------------

def _memory_archive(individual_dir):
    """Read personal-folder heads, immutable revisions and mechanical diffs."""
    import difflib
    root = os.path.join(individual_dir, "memory")
    if not os.path.isdir(root):
        return []
    history_root = os.path.join(root, ".history")
    entries = []
    for walk_root, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d != ".history" and not d.startswith(".")]
        for filename in files:
            if filename.startswith("."):
                continue
            full = os.path.join(walk_root, filename)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            try:
                with open(full, "r", encoding="utf-8") as f:
                    current_text = f.read()
            except (UnicodeError, OSError):
                continue
            meta_path = os.path.join(history_root, rel + ".meta.json")
            meta = _read_json(meta_path) or {}
            revisions = []
            previous_text = ""
            for rev in meta.get("revisions", []):
                rev_num = rev.get("rev")
                rev_path = os.path.join(history_root, rel + ".rev%s" % rev_num)
                try:
                    with open(rev_path, "r", encoding="utf-8") as f:
                        rev_text = f.read()
                except (UnicodeError, OSError):
                    rev_text = None
                diff_text = None
                if rev_text is not None:
                    diff_text = "\n".join(difflib.unified_diff(
                        previous_text.splitlines(), rev_text.splitlines(),
                        fromfile="previous revision",
                        tofile="revision %s" % rev_num,
                        lineterm=""))
                revisions.append({
                    "rev": rev_num, "at": rev.get("at"),
                    "sha256": rev.get("sha256"), "note": rev.get("note"),
                    "supersedes": rev.get("supersedes"), "text": rev_text,
                    "diff": diff_text,
                })
                if rev_text is not None:
                    previous_text = rev_text
            entries.append({
                "path": rel, "text": current_text,
                "retired": bool(meta.get("retired")),
                "retired_why": meta.get("retired_why"),
                "revisions": revisions,
                "path_history": meta.get("path_history", []),
            })
    return sorted(entries, key=lambda e: e["path"].casefold())


def _self_account_versions(individual_dir):
    root = os.path.join(individual_dir, "self")
    if not os.path.isdir(root):
        return []
    versions = []
    for name in os.listdir(root):
        if not (name.startswith("v") and name.endswith(".json")):
            continue
        data = _read_json(os.path.join(root, name))
        if isinstance(data, dict):
            versions.append(data)
    return sorted(versions, key=lambda x: int(x.get("version", 0)))


def _home_ui(home, top_work):
    from dl import homes as homes_mod
    from dl.history import History
    if not home.ready:
        return {
            "slot": home.slot, "label": home.label,
            "name": home.label, "configured": False,
            "individual_id": home.individual_id(), "test_data": None,
            "lane": {"provider": home.lane["provider"],
                     "model": home.lane["model"], "pinned": True},
            "budget": {"spent_total": 0, "by_purpose": {},
                       "working_ceiling": 0, "paper_ceiling": 0,
                       "reserve_protected": 0},
            "health": {"chain_ok": None, "records": 0,
                       "head_seq": 0, "verify_detail": "not initialised"},
            "paused": False, "status": "not configured",
            "next_alarm": {"kind": "none"},
            "life_day": None, "cycles_today": 0,
            "creator_present": False, "table_open": False,
            "conversation": [], "life": [], "journal": [],
            "memory_files": [], "memory_archive": [], "origin": {},
            "backups": {"state": "not configured",
                        "detail": "The home is initialised; choose a day shape to begin its day.",
                        "snapshots": []},
            "restore_outcome": None, "pause503": None,
            "restore_notices": [],
        }
    hist = History(os.path.join(home.individual,
                                "history.jsonl"))
    records = list(hist.records())
    settings = homes_mod.home_settings(home.individual,
                                       home.budget_path)
    next_alarm = _read_json(os.path.join(home.work,
                                         "next_alarm.json")) or {"kind": "none"}
    # Conversation: messages + reactions bound to their target.
    reactions = {}
    messages = []
    for rec in records:
        body = rec.get("body") or {}
        if rec.get("kind") == "conversation.reaction":
            reactions.setdefault(body.get("target_seq"),
                                 []).append({
                                     "emoji": body.get("emoji"),
                                     "actor": rec.get("actor")})
        elif rec.get("kind") == "conversation.message":
            messages.append({
                "seq": rec["seq"],
                "who": "ben" if rec.get("actor") == "creator"
                       else "her",
                "text": body.get("text") or "",
                "at": rec.get("at"),
                "attachment": body.get("attachment"),
                "reactions": reactions.get(rec["seq"], []),
            })
    for m in messages:
        m["reactions"] = reactions.get(m["seq"], [])
    # Life: cycles, their reports (journal sections), and the
    # day's frame events - from the record and her journal.
    life = []
    for rec in records:
        kind = rec.get("kind") or ""
        body = rec.get("body") or {}
        if kind.startswith("cycle.") or kind in (
                "life.wake", "life.sleep", "life.suspended",
                "life.resumed", "system.paused",
                "system.resumed", "system.restored",
                "system.restore_notice", "door.received",
                "door.delivered", "table.opened",
                "table.closed"):
            life.append({"seq": rec["seq"], "kind": kind,
                         "at": rec.get("at"),
                         "summary": _life_summary(kind, body)})
    journal = []
    jdir = os.path.join(home.individual, "journal")
    if os.path.isdir(jdir):
        for name in sorted(os.listdir(jdir)):
            for head, text in S23._journal_sections(
                    home.individual, os.path.join("journal",
                                                  name)):
                journal.append({"at": head, "text": text})
    memory_files = []
    mdir = os.path.join(home.individual, "memory")
    if os.path.isdir(mdir):
        for root, _dirs, files in os.walk(mdir):
            for f in files:
                if f.startswith("."):
                    continue
                memory_files.append(os.path.relpath(
                    os.path.join(root, f), mdir))
    cert = home.cert()
    from dl.certificate import verify_certificate
    certificate_verify = verify_certificate(home.individual, hist)
    try:
        backups = S23.backup_status(home)
        backup_ui = {
            "state": backups["state"],
            "detail": backups["detail"],
            "snapdir": backups["snapdir"],
            "snapshots": [{"file": e["file"],
                           "head_seq": e["head_seq"],
                           "state": e["state"]}
                          for e in backups["snapshots"][:10]],
        }
    except Exception as exc:
        backup_ui = {"state": "failed",
                     "detail": "backup status failed: %s" % exc,
                     "snapshots": []}
    state = _read_json(os.path.join(home.individual,
                                    "state.json")) or {}
    return {
        "slot": home.slot,
        "label": home.label,
        "name": home.display_name(),
        "configured": True,
        "individual_id": home.individual_id(),
        "test_data": None,
        "lane": settings["lane"],
        "budget": settings["budget"],
        "health": settings["health"],
        "paused": settings["paused"],
        "status": settings["status"],
        "next_alarm": next_alarm,
        "life_day": settings["life_day"],
        "cycles_today": settings["cycles_today"],
        "creator_present": settings["creator_present"],
        "table_open": bool(state.get("table_open")),
        "conversation": messages[-80:],
        "life": life[-60:],
        "journal": journal[-20:],
        "memory_files": sorted(memory_files),
        "memory_archive": _memory_archive(home.individual),
        "origin": {
            "born_at": cert.get("born_at"),
            "certificate_version":
                cert.get("certificate_version"),
            "genesis": cert.get("genesis"),
            "environment": cert.get("environment"),
            "self_declaration": cert.get("self_declaration"),
            "certificate_hash": (cert.get("sealed") or {}).get("hash"),
            "certificate_verify": certificate_verify,
            "self_account": _self_account_versions(home.individual),
        },
        "backups": backup_ui,
        "restore_outcome": _read_text(os.path.join(
            home.work, "restore-outcome.txt")),
        "restore_notices": [
            ((r.get("body") or {}).get("summary")
             or ("Restored from backup %s; resumed from record %s; "
                 "the pre-restore life was preserved as %s." % (
                     (r.get("body") or {}).get("from_backup"),
                     (r.get("body") or {}).get("restored_head_seq"),
                     (r.get("body") or {}).get("pre_restore_preserved_as"))))
            for r in records
            if r.get("kind") in ("system.restore_notice", "system.restored")
        ],
        "pause503": _read_text(_pause503_path(home))
        if _pause503_standing(home) else None,
    }


def _life_summary(kind, body):
    if kind.startswith("cycle."):
        return "cycle %s - %s" % (
            kind.split(".", 1)[1],
            body.get("outcome") or body.get("reason") or "")
    if kind == "door.received":
        return "a message came through the door (from %s)" \
            % body.get("from")
    if kind == "door.delivered":
        return "the door message was delivered at this cycle"
    return kind


def _shared_ui(top_work, homes):
    from dl import social as social_mod
    from dl.history import History
    shared = _shared_dir(top_work)
    raw_door_rows = social_mod._read_jsonl(
        os.path.join(shared, "door-log.jsonl"))
    sends = {}
    door_events = {}
    table_reactions = {h.slot: [] for h in homes}
    workfile_visits = {h.slot: [] for h in homes}
    open_sittings = []
    for h in homes:
        sends[h.slot] = social_mod.door_sends_today(shared, h.slot)
        if not h.ready:
            continue
        hist = History(os.path.join(h.individual, "history.jsonl"))
        for rec in hist.records():
            body = rec.get("body") or {}
            kind = rec.get("kind")
            if kind in ("door.sent", "door.received", "door.delivered"):
                uid = body.get("uuid")
                if uid:
                    row = door_events.setdefault(uid, {"uuid": uid})
                    if kind == "door.sent":
                        row.update({"from": body.get("from"),
                                    "to": body.get("to"),
                                    "text": body.get("text"),
                                    "at": rec.get("at"),
                                    "recipient_paused": body.get("recipient_paused", False)})
                    elif kind == "door.received":
                        row["received"] = True
                    else:
                        row["delivered"] = True
            elif kind == "table.opened":
                open_sittings.append({
                    "table_id": body.get("table_id"),
                    "prompt": body.get("prompt"),
                    "at": rec.get("at"),
                    "home": h.slot,
                })
            elif kind in ("workfile.read", "workfile.write"):
                workfile_visits[h.slot].append({
                    "kind": kind, "at": rec.get("at"),
                    "body": body,
                })
            elif kind == "table.reaction":
                table_reactions[h.slot].append({
                    "table_id": body.get("table_id"),
                    "target": body.get("target"),
                    "emoji": body.get("emoji"),
                    "by": body.get("by"),
                    "at": rec.get("at"),
                })
    door_rows = []
    for row in door_events.values():
        row["state"] = ("Delivered to cycle" if row.get("delivered")
                        else "Received · awaiting cycle" if row.get("received")
                        else "Sent")
        door_rows.append(row)
    door_rows.sort(key=lambda r: r.get("at") or "")
    wf_rows = social_mod.workfile_read(shared)
    wf_verify = social_mod.workfile_verify(shared)
    return {
        "door": {
            "log": door_rows[-40:],
            "sends_today": sends,
            "rhythm": social_mod.DOOR_SENDS_PER_DAY,
            "watch_only": True,
        },
        "table": {
            "last": _read_json(os.path.join(
                top_work, "table-last.json")),
            "reactions": table_reactions,
            "open": any(h.ready and bool((_read_json(os.path.join(
                h.individual, "state.json")) or {}).get("table_open"))
                for h in homes),
            "current": (open_sittings[-1] if open_sittings else None),
        },
        "workfile": {
            "contributions": wf_rows[-40:],
            "verify": wf_verify,
            "visits": workfile_visits,
        },
    }


def write_ui_state(top_work, homes, mode):
    ui = {
        "header": HEADER,
        "mode": mode,
        "homes": {h.slot: _home_ui(h, top_work) for h in homes},
        "shared": _shared_ui(top_work, homes),
    }
    _write_json(os.path.join(top_work, "ui-state.json"), ui)
    # The top-level alarm: the earliest real moment any home
    # next needs a pass.
    best = None
    for h in homes:
        na = _read_json(os.path.join(h.work,
                                     "next_alarm.json")) or {}
        if na.get("epoch_ms") and na.get("kind") not in (
                "none", "halted"):
            if best is None or na["epoch_ms"] < best:
                best = na["epoch_ms"]
    _write_json(os.path.join(top_work, "next_alarm.json"), {
        "kind": "multi" if best else "none",
        "epoch_ms": best} if best else {"kind": "none"})
    return ui


# --- main ---------------------------------------------------------------------------------

def main():
    import fcntl
    top_work = sys.argv[1]
    action = sys.argv[2] if len(sys.argv) > 2 else "pass"
    slot = sys.argv[3] if len(sys.argv) > 3 else None
    os.makedirs(top_work, exist_ok=True)
    run_log = os.path.join(top_work, "run.log")
    lines = []

    def emit(s):
        lines.append(s)
        print(s, flush=True)
        try:
            with open(run_log, "a", encoding="utf-8") as fh:
                fh.write(s + "\n")
        except Exception:
            pass

    done = {"ok": False}

    def finish(code):
        try:
            _write_json(os.path.join(top_work,
                                     "runner-done.json"), {
                "mode": action, "slot": slot,
                "ok": bool(done["ok"]),
                "finished_epoch_ms": int(
                    datetime.now(timezone.utc).timestamp()
                    * 1000)})
        except Exception:
            pass
        return code

    config_path = os.path.join(top_work, "dayshape-config.json")
    config = _read_json(config_path)
    mode = config.get("mode") if isinstance(config, dict) else None
    if mode not in ("real", "test"):
        mode = "real"
        _write_json(config_path, {"mode": mode})

    wait_path = os.path.join(top_work, "waiting.txt")
    lock_fh = open(os.path.join(top_work, "RUNNING.lock"), "w")
    if action == "pass":
        try:
            fcntl.flock(lock_fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            emit("A pass or a deliberate start is already "
                 "running in this app - this start is leaving "
                 "it to run.")
            done["ok"] = True
            return finish(0)
    else:
        waited = False
        while True:
            try:
                fcntl.flock(lock_fh,
                            fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                if not waited:
                    waited = True
                    real = datetime.now().astimezone() \
                        .strftime("%H:%M:%S")
                    with open(wait_path, "w",
                              encoding="utf-8") as f:
                        f.write("The %s is waiting for the "
                                "current pass to finish (began "
                                "%s real time) - it will run "
                                "when the pass completes. It is "
                                "not lost." % (action, real))
                    emit("The %s is waiting for the running "
                         "pass to finish - not dropped."
                         % action)
                time.sleep(2)
        try:
            os.remove(wait_path)
        except OSError:
            pass

    trace_path = os.path.join(top_work, "pass-running.txt")
    try:
        with open(trace_path, "w", encoding="utf-8") as f:
            f.write("A Step 6 pass is running (began %s real "
                    "time)."
                    % datetime.now().astimezone()
                    .strftime("%H:%M:%S"))
    except Exception:
        pass

    ok = True
    try:
        homes = [Home(top_work, spec, mode, emit) for spec in HOMES]
        by_slot = {h.slot: h for h in homes}
        target = by_slot.get(slot) if slot else None

        if action == "refresh":
            # Render the durable state without ticking either home.
            # This is the WebView's read path and does not create a cycle.
            emit("UI state refreshed from the two home records; no cycle requested.")
        elif action == "pass":
            for h in homes:
                if not h.ready:
                    continue
                state = _read_json(os.path.join(
                    h.individual, "state.json")) or {}
                if state.get("paused"):
                    emit("Home %s is paused - no pass runs "
                         "there until it is resumed." % h.label)
                    _write_json(os.path.join(
                        h.work, "next_alarm.json"),
                        {"kind": "paused", "mode": h.mode})
                    h.write_stream_files()
                    continue
                h_ok, _halted = S23.serve_pass(h, emit)
                ok = ok and h_ok
        elif action == "say":
            pending = os.path.join(target.work,
                                   "pending-message.txt")
            text = _read_text(pending)
            if os.path.isfile(pending):
                os.remove(pending)
            if not text or not text.strip():
                emit("No message was waiting to be sent.")
                ok = False
            else:
                ok = chat_turn6(target, text.strip(), emit)
        elif action == "leave":
            ok = chat_leave6(target, emit)
        elif action == "pause":
            from dl import homes as homes_mod
            homes_mod.pause_home(target.individual)
            emit("Home %s is paused. The pause stands in her "
                 "record." % target.label)
            target.write_stream_files()
            _write_json(os.path.join(target.work, "next_alarm.json"), {"kind":"paused"})
        elif action == "resume":
            from dl import homes as homes_mod
            homes_mod.resume_home(target.individual)
            emit("Home %s is resumed." % target.label)
            ok_s, _h = S23.serve_pass(target, emit)
            ok = ok_s
        elif action == "backup":
            ok = S23.take_snapshot(
                target, emit, reason="manual") is not None
        elif action == "verify":
            st = S23.write_backup_files(target)
            for line in S23.backup_status_lines(st):
                emit(line)
        elif action == "restore":
            ok = restore_action(top_work, homes, target, emit)
        elif action == "react":
            from dl import social as social_mod
            req_path = os.path.join(target.work,
                                    "pending-reaction.json")
            req = _read_json(req_path)
            if os.path.isfile(req_path):
                os.remove(req_path)
            if req:
                social_mod.react(target.individual,
                                 req.get("target_seq"),
                                 req.get("emoji"))
                emit("Reaction recorded in home %s."
                     % target.label)
                target.write_stream_files()
            else:
                emit("No reaction was waiting.")
                ok = False
        elif action == "tablereact":
            from dl import social as social_mod
            req_path = os.path.join(target.work, "pending-table-reaction.json")
            req = _read_json(req_path)
            if os.path.isfile(req_path):
                os.remove(req_path)
            if req:
                social_mod.table_react(
                    target.individual, req.get("table_id"),
                    req.get("target"), req.get("emoji"),
                    target.individual_id(), at=target.clock.now())
                emit("Table reaction recorded in home %s." % target.label)
            else:
                emit("No Table reaction was waiting.")
                ok = False
        elif action == "table":
            ok = run_table_action(top_work, homes, emit)
        else:
            emit("Unknown action: %s" % action)
            ok = False
        write_ui_state(top_work, homes, mode)
    except Exception:
        emit("STEP 6 RUNNER FAILED - unhandled error:")
        for line in traceback.format_exc(limit=3).splitlines():
            emit(line)
        ok = False
    finally:
        try:
            os.remove(trace_path)
        except OSError:
            pass
    done["ok"] = ok
    return finish(0 if ok else 1)


if __name__ == "__main__":
    sys.exit(main())
