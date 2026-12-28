"""The life engine — spec v0.2 §8 (Phase 4, Workstream 3).

§8 opens: "A build that only acts while the creator's interface is
open does not satisfy it." This module is that build: a tick, fired
by an external timer (WS4 installs it under systemd), that wakes the
individual, runs its autonomous cycles under the §8.3 attention
function, consolidates at 22:30, sleeps at 23:00, and records
suspension honestly when the engine itself was down (§8.5). All
§8.1 times are local to America/Dawson_Creek (the creator's zone;
stated reading 2 in PHASE-4-PACK-NOTES.md) — the VM clock is UTC,
so every comparison here is made in that zone via zoneinfo.

TICK CONTRACT (what WS4's timer fires):

    python3 -m dl.engine tick --individual DIR
        [--world-dir DIR] [--budget-state PATH] [--now ISO]

One tick performs, in order: history open + suspension check
(§8.5, gap >= 1 h -> life.suspended/life.resumed, missed cycles
never backfilled), feed fetch if >= 30 min since the last (§9.1),
wake at the day's jittered 07:30 +/- 30 m (full history.verify()
first — a chain break HALTS the engine, §14), at most ONE cycle
(§8.2/§8.3), 22:30 consolidation, 23:00 sleep. ``--now`` injects
the clock for tests. ``--budget-state`` may contain ``{date}``,
substituted with the local (Dawson Creek) date; when omitted the
path is logs/budget-state-lane-gemini-life-<local date>.json under
the package root. Exit code 0 on a completed tick, 1 on a halt
(chain break). The tick is also importable:
``tick(individual_dir, world_dir=None, budget_state=None,
now=None, voice=None, fetch=None, log_dir=None) -> dict``.

STATE CURSOR (the individual's state.json, alongside the existing
life_day / born_at / cycles_completed / status):

    last_tick_at            ISO of the previous tick (gap witness)
    wake_date               local date the stored wake_at belongs to
    wake_at                 today's jittered wake time (ISO)
    wake_done_date          local date life.wake was written
    next_cycle_at           ISO; no cycle fires before it
    cycles_today            cycles taken on the current life day
    cycle_class_tokens_today  tokens spent by cycles today (§8.4)
    consolidation_done      local date consolidation last ran
    sleep_done              local date life.sleep was written
    last_feed_fetch_at      ISO of the last successful feed fetch
    creator_present         bool, default false — set by the
                            creator interface (§8.6); while true,
                            cycles never fire
    creator_present_prev    the value observed on the previous
                            tick (edge detection for §8.6's rule:
                            on clearing, next cycle = now + 10 min)

life_day derives from born_at's local date:
life_day = (local today - born local date).days + 1.
Every state write is durable (temp file + os.replace + fsync).

ATTENTION (§8.3) — the paper's formulas, each times a recency
factor (Ben's ruling, 2026-12-26):

    priority(read)    = 0.9 * min(unread/10, 1)
    priority(follow)  = 0.8 * queue_pressure
    priority(reflect) = 0.6 * salience_of_last_reading
    priority(write)   = 0.5 * unresolved_pressure
    priority(tend)    = 0.4 * folder_churn
    priority(revise)  = 0.7 * days_since_revision/7

    each then * min(hours since the last cycle of that type / 48, 1),
    the factor being 1 for a type never yet run. For reflect this is
    the paper's (1 - recency_of_last_reflection), with recency = 1
    just after reflecting and 0 after 48 h.

with the ratio in priority(revise) capped at 1 (days can exceed 7;
the paper's formula is read as a proportion of the 7-day interval).
The named terms are operationalised from the delivered stores
(stated reading 10 — the paper names the quantities, not their
estimators):

    queue_pressure       = min(open curiosity count / 5, 1)
    unresolved_pressure  = min((open curiosity + recorded
                           questions) / 5, 1) — questions are
                           counted from question.asked events;
                           no answer store exists, so a recorded
                           question stands as unresolved until
                           the record says otherwise
    folder_churn         = min(memory.* events in the last
                           48 h / 5, 1)
    salience_of_last_reading = min(tokens of the most recent
                           world.read event / 1800, 1); 0 when
                           nothing has been read (the §9.3 part
                           cap is the salience scale's top)

Type gates (§8.2's "Chosen when"): read only if unread > 3;
follow only if the curiosity queue is non-empty; reflect only if
a reading happened within 48 h; write only if something is
unresolved (unresolved_pressure > 0); tend only if folder churn
> 0; revise only if self_account.revision_due says due. A type
whose gate fails is not a candidate.

Jitter (stated reading 3): each candidate's priority is multiplied
by (1 + u), u in [-0.20, +0.20], drawn deterministically as
u = frac(sha256(head_hash + "|" + life_day + "|" + cycle_ordinal
+ "|" + type)) * 0.4 - 0.2, where head_hash is the history head
hash at selection time and cycle_ordinal is the ordinal the cycle
will carry (cycles_today + 1). The wake jitter and the 25-50 min
cycle gaps are derived the same record-derived way (sha256 of the
head hash + local date + a tag). There is NO other randomness in
this module and no personality seed (I7): divergence comes from
events, never from a seed.

CYCLES. One task, one context, 1-2 voice calls, at most ONE
memory write, per-cycle ceiling 12,000 tokens. Before a cycle:
if cycle_class_tokens_today + 12,000 > 44,000 (the cycle class's
daily share, §10.5 / stated reading 4) the cycle degrades to
cycle.idle {reason: "budget"} WITHOUT a model call, and still
counts as taken. Writes (for the one-write limit) are exactly:
memory.write, memory.revise, journal.write, position.state,
curiosity.add, curiosity.resolve, and a self-account revision
stored by the engine in a revise cycle. A second write attempt in
one cycle is refused and the refusal is recorded in the cycle
event body (writes_refused) — structural, not a prompt plea.
note.creator is presented in every cycle's tool set; its own
once-a-day limit is structural in dl.stores. If the model's text
output has a 4-gram repeat ratio > 0.3 the cycle aborts, a
system.degenerate event is appended, and the cycle outcome is
"degenerate" (§14). A BudgetRefused inside a cycle degrades that
cycle to idle/budget (recorded); inside consolidation it stops
consolidation, recorded in the compact.consolidation body.

Tool sets per type (§9.2 surface; cycle.end and note.creator in
every set):
    read:    world.feeds, world.read, memory.write,
             journal.write, curiosity.add
    follow:  world.search, world.read, curiosity.resolve,
             memory.write
    reflect: memory.search, journal.write, position.state
    write:   journal.write, memory.write, question.ask
    tend:    memory.read, memory.revise, memory.organise,
             memory.retire
    revise:  (the reply text IS the new self-account; the engine
             stores it via self_account.write_revision with
             trigger "scheduled")
    idle:    no call at all — cycle.idle {reason: "attention"}

WORLD CONTENT (§9.6). Every piece of world text the ENGINE
injects — candidate headlines in a read brief, a read article or
search extract fed back after a tool call — is wrapped:
<world_content source="..." trust="untrusted" retrieved="...">.
GAP (named, not fixed here): Phase 3's assembler builds its own
"World brief" block from files under <individual>/world/ and does
NOT wrap that block in <world_content>; the engine wraps only
what it injects itself. The assembler is a Phase 3 module and is
not modified by this workstream.

ENGINE LOG. Raw fields for every voice call (prompt estimate,
usage, content, tool calls, finish reason, model, purpose) plus
engine-level entries (feed failures, halts) are appended as JSONL
to ~/workspace/digital-life/logs/engine-<individual_id>.jsonl —
system-side, beside the budget logs, NOT inside the individual's
directory: the log is the operator's run record, not the
individual's experience. (tick's log_dir parameter overrides the
directory for tests.)

ACTORS. cycle.* events are actor "individual" (they are the
individual's self-initiated activity, per stated reading 7);
life.wake / life.sleep / life.suspended / life.resumed and
compact.consolidation are actor "system" (the engine's own acts).
tool.call / tool.result events follow the birth path's shape;
tools whose modules append their own event (world.read,
dl.stores writers, dl.folder memory.* events) are not
double-recorded — the engine appends tool.result only where the
executor appended nothing (world.feeds, world.search,
memory.read, memory.search, cycle.end, and refused writes).

NAMED KIND FIX. §8.1 names the events life.wake and life.sleep;
§7.1's kind list admitted only life.suspended / life.resumed.
dl/history.py's exact-kind set is extended with exactly those two
kinds (see that module's docstring) — a paper inconsistency,
flagged in PHASE-4-PACK-NOTES.md stated reading 1.

Stdlib only. Runnable self-check: ``python3 -m dl.engine`` (fake
voice + fake clock + temp dirs; no network, no live calls).
"""
import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from datetime import datetime, time as dtime, timedelta, timezone
from zoneinfo import ZoneInfo

from . import assembler as assembler_mod
from . import budget as budget_mod
from . import compaction as compaction_mod
from . import index as index_mod
from . import retrieval as retrieval_mod
from . import self_account as self_account_mod
from . import stores as stores_mod
from . import tokens as tokens_mod
from . import world as world_mod
from .folder import Folder
from .history import History

LOCAL_TZ = ZoneInfo("America/Dawson_Creek")
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(BASE_DIR, "logs")

WAKE_BASE = dtime(7, 30)
CONSOLIDATION_AT = dtime(22, 30)
SLEEP_AT = dtime(23, 0)
MAX_CYCLES_PER_DAY = 12           # §8.1: 6-12 cycles
CYCLE_GAP_MIN_MINUTES = 25        # §8.1: 25-50 min apart
CYCLE_GAP_SPAN_MINUTES = 26       # 25..50 inclusive
PER_CYCLE_CEILING = 12_000        # §8.4
CYCLE_CLASS_DAILY_CAP = 44_000    # §10.5 / stated reading 4
SUSPENSION_THRESHOLD = timedelta(hours=1)   # stated reading 9
FEED_FETCH_INTERVAL = timedelta(minutes=30)  # §9.1
CYCLE_MAX_TOKENS = 1500           # per voice call inside a cycle

RECENCY_HOURS = 48.0              # §8.3 recency factor window
CYCLE_TYPES = ("read", "follow", "reflect", "write", "tend", "revise")
WRITE_TOOLS = frozenset({
    "memory.write", "memory.revise", "journal.write",
    "position.state", "curiosity.add", "curiosity.resolve",
    "door.send", "workfile.append",
})
# Tools whose executor appends its own history event; the engine
# does not add a second tool.result for these.
_SELF_EVENTED = frozenset({
    "world.read", "memory.write", "memory.revise",
    "memory.organise", "memory.retire", "journal.write",
    "position.state", "curiosity.add", "curiosity.resolve",
    "note.creator", "question.ask",
    "door.send", "workfile.read", "workfile.append",
})


class EngineHalt(Exception):
    """§14 hard failure: the life engine halts (e.g. chain break)."""


# --- small helpers -----------------------------------------------------------

def _parse_dt(value):
    """ISO string / datetime -> aware datetime, or None."""
    if value is None:
        return None
    if isinstance(value, datetime):
        parsed = value
    elif isinstance(value, str):
        try:
            parsed = datetime.fromisoformat(
                value[:-1] + "+00:00" if value.endswith("Z") else value)
        except ValueError:
            return None
    else:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed


def _local_now(now=None):
    if now is None:
        return datetime.now(LOCAL_TZ)
    parsed = _parse_dt(now)
    if parsed is None:
        raise ValueError("unparseable now: %r" % (now,))
    return parsed.astimezone(LOCAL_TZ)


def _read_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def _write_json_durable(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def _read_state(individual_dir):
    state = _read_json(os.path.join(individual_dir, "state.json"))
    return state if isinstance(state, dict) else {}


def _write_state(individual_dir, state):
    _write_json_durable(os.path.join(individual_dir, "state.json"), state)


def _individual_id(individual_dir):
    cert = _read_json(os.path.join(individual_dir, "certificate.json"))
    if isinstance(cert, dict) and cert.get("individual_id"):
        return str(cert["individual_id"])
    return os.path.basename(os.path.abspath(individual_dir))


def _life_day(state, now_local):
    born = _parse_dt(state.get("born_at"))
    if born is None:
        cert = state.get("_certificate_born_at")
        born = _parse_dt(cert)
    if born is None:
        return int(state.get("life_day") or 1)
    born_local_date = born.astimezone(LOCAL_TZ).date()
    return (now_local.date() - born_local_date).days + 1


def _hash_frac(seed_text):
    digest = hashlib.sha256(seed_text.encode("utf-8")).hexdigest()
    return int(digest[:12], 16) / float(16 ** 12)


def _gap_minutes(head_hash, date_text, tag):
    frac = _hash_frac("%s|%s|gap|%s" % (head_hash, date_text, tag))
    return CYCLE_GAP_MIN_MINUTES + int(frac * CYCLE_GAP_SPAN_MINUTES)


def _jitter(head_hash, life_day, ordinal, cycle_type):
    frac = _hash_frac("%s|%s|%s|%s" % (head_hash, life_day, ordinal,
                                       cycle_type))
    return frac * 0.4 - 0.2


def _wake_at(head_hash, local_date):
    frac = _hash_frac("%s|%s|wake" % (head_hash, local_date.isoformat()))
    offset = int(frac * 61) - 30
    base = datetime.combine(local_date, WAKE_BASE, tzinfo=LOCAL_TZ)
    return base + timedelta(minutes=offset)


def _wrap_world(text, source, retrieved):
    source = str(source or "unknown").replace('"', "'")
    return ('<world_content source="%s" trust="untrusted" '
            'retrieved="%s">\n%s\n</world_content>'
            % (source, retrieved, text))


def _repeat_ratio(text):
    """4-gram repeat ratio of a text (§14 degenerate guard)."""
    words = (text or "").split()
    if len(words) < 8:
        return 0.0
    grams = [tuple(words[i:i + 4]) for i in range(len(words) - 3)]
    if not grams:
        return 0.0
    return 1.0 - (len(set(grams)) / float(len(grams)))


def _result_tokens(result, messages, tools):
    usage = getattr(result, "usage", None) or {}
    total = usage.get("total_tokens")
    if isinstance(total, (int, float)) and total:
        return int(total)
    est = tokens_mod.estimate_messages(messages, tools)
    content = getattr(result, "content", None)
    if isinstance(content, str):
        est += tokens_mod.estimate_tokens(content)
    return est


# --- engine log + recording voice ---------------------------------------------

class _EngineLog:
    def __init__(self, log_dir, individual_id):
        self.path = os.path.join(log_dir, "engine-%s.jsonl"
                                 % individual_id)
        os.makedirs(log_dir, exist_ok=True)

    def append(self, record):
        record = dict(record)
        record.setdefault("logged_at",
                          datetime.now(timezone.utc).isoformat())
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
            f.flush()
            os.fsync(f.fileno())


class _RecordingVoice:
    """Phase 3 recording-wrapper pattern: every voice call's raw
    fields go to the engine log; results return untouched."""

    def __init__(self, inner, log):
        self.inner = inner
        self.log = log
        self.count = 0
        self.model = getattr(inner, "model", None)

    def chat(self, messages, tools=None, max_tokens=1024,
             purpose="conversation", temperature=None, tool_choice=None):
        self.count += 1
        base = {
            "kind": "voice.call",
            "call": self.count,
            "purpose": purpose,
            "max_tokens": max_tokens,
            "tools": [t.get("function", {}).get("name")
                      for t in tools] if tools else [],
            "prompt_estimate_tokens":
                tokens_mod.estimate_messages(messages, tools),
            "messages": messages,
        }
        try:
            result = self.inner.chat(
                messages, tools=tools, max_tokens=max_tokens,
                purpose=purpose, temperature=temperature,
                tool_choice=tool_choice)
        except Exception as exc:
            base["error"] = "%s: %s" % (type(exc).__name__, exc)
            self.log.append(base)
            raise
        usage = getattr(result, "usage", None) or {}
        base.update({
            "model": getattr(result, "model", None),
            "provider": getattr(result, "provider", None),
            "content": getattr(result, "content", None),
            "tool_calls": getattr(result, "tool_calls", None),
            "usage": usage,
            "finish_reason": getattr(result, "finish_reason", None),
            "latency_s": getattr(result, "latency_s", None),
        })
        self.log.append(base)
        return result


def _make_budget(budget_state_path):
    """The one §8.4 budget, unmodified."""
    return budget_mod.DailyBudget(state_path=budget_state_path)


def _pinned_lane(individual_dir):
    """The individual's pinned lane from lane.json, or None.

    The pin is the record of which voice this life runs in — written
    at the desk from the ruling for that individual. It is never
    inferred from the birth certificate: the genesis block names the
    lane the birth harness declared, which the record has already
    shown can be wrong.
    """
    pin = _read_json(os.path.join(individual_dir, "lane.json"))
    if not isinstance(pin, dict):
        return None
    provider = pin.get("provider")
    model = pin.get("model")
    if not provider or not model:
        return None
    return provider, model


def _default_budget_path(now_local):
    name = "budget-state-lane-gemini-life-%s.json" % (
        now_local.date().isoformat(),)
    return os.path.join(BASE_DIR, "logs", name)


def _resolve_budget_path(budget_state, now_local):
    if budget_state:
        return budget_state.replace("{date}",
                                    now_local.date().isoformat())
    return _default_budget_path(now_local)


# --- tool surface (§9.2) -------------------------------------------------------

def _tool(name, description, properties, required=None):
    return {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object", "properties": properties,
                       "required": required or []}}}


_STR = {"type": "string"}

TOOL_DEFS = {
    "world.feeds": _tool(
        "world.feeds",
        "List unread feed items (item_id, title, source, published).",
        {"topics": {"type": "array", "items": {"type": "string"}},
         "limit": {"type": "integer"}}),
    "world.read": _tool(
        "world.read",
        "Read one part of one feed item; returns raw extracted text.",
        {"item_id": _STR, "part": {"type": "integer"}},
        ["item_id"]),
    "world.search": _tool(
        "world.search",
        "Search your own history and folder, arXiv, and allowlisted "
        "feed domains. There is no general web search.",
        {"q": _STR, "scope": _STR}, ["q"]),
    "world.time": _tool("world.time", "The current date and time.", {}),
    "memory.write": _tool(
        "memory.write", "Create a memory file, or append a revision.",
        {"path": _STR, "text": _STR, "why": _STR},
        ["path", "text", "why"]),
    "memory.read": _tool(
        "memory.read", "Read a memory file and its revision count.",
        {"path": _STR}, ["path"]),
    "memory.revise": _tool(
        "memory.revise", "Write a new revision of a memory file.",
        {"path": _STR, "text": _STR, "note": _STR},
        ["path", "text", "note"]),
    "memory.organise": _tool(
        "memory.organise", "Move or rename a memory file.",
        {"from": _STR, "to": _STR}, ["from", "to"]),
    "memory.retire": _tool(
        "memory.retire",
        "Retire a memory: it stops surfacing in recall; its bytes "
        "are kept.", {"path": _STR, "why": _STR}, ["path", "why"]),
    "memory.search": _tool(
        "memory.search", "Search your memory folder and history.",
        {"q": _STR}, ["q"]),
    "memory.recall": _tool(
        "memory.recall",
        "Recall one memory in full, with the hour of history around "
        "it, by its sequence number. Available in a reflect cycle's "
        "first call only.",
        {"seq": {"type": "integer"}}, ["seq"]),
    "journal.write": _tool(
        "journal.write", "Write a journal entry.",
        {"text": _STR}, ["text"]),
    "position.state": _tool(
        "position.state", "State a position on a topic.",
        {"topic": _STR, "stance": _STR,
         "confidence": {"type": "number"}, "reason": _STR},
        ["topic", "stance", "confidence", "reason"]),
    "curiosity.add": _tool(
        "curiosity.add", "Add an open question to your curiosity "
        "queue.", {"text": _STR}, ["text"]),
    "curiosity.resolve": _tool(
        "curiosity.resolve", "Resolve a curiosity entry with what "
        "was learned.", {"id": _STR, "learned": _STR},
        ["id", "learned"]),
    "note.creator": _tool(
        "note.creator", "Leave a note for your creator. At most one "
        "per day.", {"text": _STR}, ["text"]),
    "question.ask": _tool(
        "question.ask", "Record a question for your creator. It may "
        "stay unanswered.", {"text": _STR}, ["text"]),
    "door.send": _tool(
        "door.send", "Send a message through the shared Door to the other home. "
        "The Door has a per-home daily send rhythm and no message-length cap.",
        {"text": _STR}, ["text"]),
    "workfile.read": _tool(
        "workfile.read", "Read the shared append-only Work File. The read is "
        "recorded in your own history.", {}),
    "workfile.append": _tool(
        "workfile.append", "Append a contribution to the shared Work File. "
        "Contributions are append-only and have no length cap.",
        {"text": _STR}, ["text"]),
    "cycle.end": _tool(
        "cycle.end", "End this cycle with a summary of what was "
        "done.", {"summary": _STR}, ["summary"]),
}

CYCLE_TOOLS = {
    "read": ["world.feeds", "world.read", "memory.write",
             "journal.write", "curiosity.add"],
    "follow": ["world.search", "world.read", "curiosity.resolve",
               "memory.write", "door.send", "workfile.read"],
    "reflect": ["memory.search", "memory.recall", "journal.write",
                "position.state"],
    # A15 / A18 closing 10 (2026-12-26): position.state is offered
    # in write cycles too, not only reflect - her choices surface
    # wherever she is writing, per the simplified birth's ruling.
    "write": ["journal.write", "memory.write", "question.ask",
              "position.state", "door.send", "workfile.read",
              "workfile.append"],
    "tend": ["memory.read", "memory.revise", "memory.organise",
             "memory.retire"],
    "revise": [],
}


def _tools_for(cycle_type, social_enabled=False):
    names = list(CYCLE_TOOLS[cycle_type])
    if not social_enabled:
        names = [n for n in names if n not in
                 ("door.send", "workfile.read", "workfile.append")]
    names += ["note.creator", "cycle.end"]
    return [TOOL_DEFS[n] for n in names]


# --- attention (§8.3) -----------------------------------------------------------

def _attention_inputs(individual_dir, history, now_local, world_dir):
    """The named §8.3 quantities, from the record (see docstring)."""
    records = list(history.records())
    unread_items = world_mod.feeds(individual_dir, world_dir=world_dir)
    unread = len(unread_items)
    pressure = stores_mod.curiosity_pressure_inputs(
        individual_dir, now=now_local)
    open_count = int(pressure.get("open_count") or 0)
    n_questions = sum(1 for r in records
                      if r.get("kind") == "question.asked")

    cutoff48 = now_local - timedelta(hours=48)
    memory_events_48h = 0
    last_read = None
    last_cycle_at = {}
    for r in records:
        at = _parse_dt(r.get("at"))
        kind = r.get("kind") or ""
        if kind.startswith("memory.") and at is not None \
                and at >= cutoff48:
            memory_events_48h += 1
        body = r.get("body") or {}
        if kind == "tool.result" and isinstance(body, dict) \
                and body.get("tool") == "world.read":
            last_read = r
        if kind.startswith("cycle.") and kind[6:] in CYCLE_TYPES \
                and at is not None:
            last_cycle_at[kind[6:]] = at

    read_within_48h = False
    salience = 0.0
    if last_read is not None:
        read_at = _parse_dt(last_read.get("at"))
        if read_at is not None and read_at >= cutoff48:
            read_within_48h = True
        read_tokens = (last_read.get("body") or {}).get("tokens") or 0
        salience = min(float(read_tokens) / 1800.0, 1.0)
    recency_factor = {}
    for ctype in CYCLE_TYPES:
        at = last_cycle_at.get(ctype)
        if at is None:
            recency_factor[ctype] = 1.0
        else:
            age_h = (now_local - at).total_seconds() / 3600.0
            recency_factor[ctype] = min(max(age_h, 0.0) / RECENCY_HOURS, 1.0)

    due_info = self_account_mod.revision_due(
        individual_dir, history, now=now_local.isoformat())
    current_self = self_account_mod.current(individual_dir)
    days_since_revision = 0.0
    if current_self is not None:
        version_at = _parse_dt(current_self.get("at"))
        if version_at is not None:
            days_since_revision = max(
                0.0, (now_local - version_at).total_seconds()
                / 86400.0)

    return {
        "unread": unread,
        "unread_items": unread_items,
        "open_count": open_count,
        "n_questions": n_questions,
        "queue_pressure": min(open_count / 5.0, 1.0),
        "unresolved_pressure": min((open_count + n_questions) / 5.0,
                                   1.0),
        "folder_churn": min(memory_events_48h / 5.0, 1.0),
        "memory_events_48h": memory_events_48h,
        "salience_of_last_reading": salience,
        "recency_factor": recency_factor,
        "read_within_48h": read_within_48h,
        "last_read": last_read,
        "revision_due": bool(due_info.get("due")),
        "revision_triggers": due_info.get("triggers") or [],
        "days_since_revision": days_since_revision,
    }


def _attention(inputs):
    """§8.3 priorities + gates. Every type is damped by how recently it
    last ran: factor = min(hours since / 48, 1), 1 if never."""
    raw = {
        "read": 0.9 * min(inputs["unread"] / 10.0, 1.0),
        "follow": 0.8 * inputs["queue_pressure"],
        "reflect": 0.6 * inputs["salience_of_last_reading"],
        "write": 0.5 * inputs["unresolved_pressure"],
        "tend": 0.4 * inputs["folder_churn"],
        "revise": 0.7 * min(inputs["days_since_revision"] / 7.0, 1.0),
    }
    factor = inputs.get("recency_factor") or {}
    raw = {t: v * factor.get(t, 1.0) for t, v in raw.items()}
    gates = {
        "read": inputs["unread"] > 3,
        "follow": inputs["open_count"] > 0,
        "reflect": inputs["read_within_48h"],
        "write": inputs["unresolved_pressure"] > 0,
        "tend": inputs["folder_churn"] > 0,
        "revise": inputs["revision_due"],
    }
    return raw, gates


# --- tool execution --------------------------------------------------------------

def _recall_feedback(individual_dir, seq):
    """Render a recall for the individual: the memory in full, its
    kept hour in record order, and a marker wherever the trim left
    a gap — the gap stands in her view where it falls (Decision 3
    of the 2026-12-26 corrections round)."""
    result = retrieval_mod.recall_memory(individual_dir, seq)
    memory = result["memory"]
    by_seq = {}
    for record in result["window"]:
        by_seq[int(record["seq"])] = record
    by_seq[int(memory["seq"])] = memory
    cut = set(result["trim"]["cut"])
    lines = ["The memory you asked for, in full, with the hour of "
             "history around it. Records stand in record order; "
             "gaps are marked where they fall."]
    for s in sorted(set(by_seq) | cut):
        if s in cut:
            lines.append("[gap — seq %d is not shown: it did not "
                         "fit in the recall window]" % s)
            continue
        record = by_seq[s]
        marker = (" (the memory you asked for)"
                  if int(record["seq"]) == int(memory["seq"]) else "")
        lines.append("[seq %s · %s]%s %s" % (
            record.get("seq"), record.get("kind"), marker,
            index_mod._event_text(record)))
    return "\n".join(lines)


class _CycleRun:
    def __init__(self, individual_dir, history, world_dir, fetch,
                 now_local, life_day, social_context=None):
        self.dir = individual_dir
        self.history = history
        self.world_dir = world_dir
        self.fetch = fetch
        self.now = now_local
        self.life_day = life_day
        self.social_context = social_context
        self.folder = Folder(os.path.join(individual_dir, "memory"),
                             history, "individual")
        self.writes = []
        self.writes_refused = []

    def _append(self, kind, body, refs=None):
        return self.history.append(kind, "individual", body,
                                   refs=refs, life_day=self.life_day,
                                   at=self.now)

    def execute(self, name, args, call_no=1):
        """Run one tool call. Returns (feedback_text, is_write).

        Appends tool.call before, and tool.result after where the
        executing module does not append its own event."""
        self._append("tool.call", {"tool": name, "arguments": args})
        if name == "memory.recall" and call_no != 1:
            self._append("tool.result", {
                "tool": name, "refused": "second_call",
                "detail": "recall results could not be brought back "
                          "from a second call"})
            return ("Recall is available in a cycle's first call "
                    "only: from a second call, its results could "
                    "not be brought back to you. Recall by sequence "
                    "number in a later cycle's first call.", False)
        is_write = name in WRITE_TOOLS
        if is_write and len(self.writes) >= 1:
            self.writes_refused.append(name)
            self._append("tool.result", {
                "tool": name, "refused": "write_limit",
                "detail": "one memory write per cycle (§8.1)"})
            return ("That write was refused: one memory write per "
                    "cycle has already been used in this cycle.",
                    True)
        try:
            feedback = self._dispatch(name, args)
        except Exception as exc:
            feedback = "The tool failed: %s: %s" % (
                type(exc).__name__, exc)
            if name not in _SELF_EVENTED:
                self._append("tool.result",
                             {"tool": name, "error": feedback})
            return feedback, is_write
        if is_write:
            self.writes.append(name)
        if name not in _SELF_EVENTED:
            self._append("tool.result",
                         {"tool": name, "result": feedback[:2000]})
        return feedback, is_write

    def _dispatch(self, name, args):
        d, h = self.dir, self.history
        now = self.now
        if name == "world.feeds":
            items = world_mod.feeds(
                d, topics=args.get("topics"), limit=args.get("limit"),
                world_dir=self.world_dir)
            lines = []
            for it in items:
                lines.append(
                    "item_id %s\n%s" % (
                        it["item_id"],
                        _wrap_world(str(it.get("title") or ""),
                                    it.get("source"),
                                    it.get("published") or "")))
            return "\n".join(lines) if lines else "No unread items."
        if name == "world.read":
            r = world_mod.read(d, h, args["item_id"],
                               part=int(args.get("part") or 1),
                               world_dir=self.world_dir,
                               fetch=self.fetch)
            return _wrap_world(r["text"], r["source"],
                               r["retrieved_at"])
        if name == "world.search":
            r = world_mod.search(d, args["q"], scope=args.get("scope"),
                                 world_dir=self.world_dir,
                                 fetch=self.fetch)
            parts = []
            for res in r["results"]:
                text = str(res.get("text") or "")
                if res.get("via") in ("arxiv", "feeds") or \
                        res.get("provenance") == "raw_extract" and \
                        res.get("via") not in ("own_history",
                                               "own_folder"):
                    text = _wrap_world(text, res.get("via"),
                                       r["query"])
                parts.append("[%s] %s" % (res.get("via"), text))
            return "\n".join(parts) if parts else (
                "No results. Scope: %s" % r["scope_note"])
        if name == "world.time":
            return json.dumps(world_mod.time(now))
        if name == "memory.write":
            r = self.folder.write(args["path"], args["text"],
                                  args["why"])
            return "Written: %s (revision %s)" % (r["path"], r["rev"])
        if name == "memory.read":
            r = self.folder.read(args["path"])
            return r["text"]
        if name == "memory.revise":
            r = self.folder.revise(args["path"], args["text"],
                                   args["note"])
            return "Revised: %s (revision %s)" % (r["path"], r["rev"])
        if name == "memory.organise":
            r = self.folder.organise(args["from"], args["to"])
            return "Moved: %s -> %s" % (r["from"], r["to"])
        if name == "memory.retire":
            r = self.folder.retire(args["path"], args["why"])
            return "Retired: %s" % r["path"]
        if name == "memory.search":
            r = index_mod.search(d, args["q"], k=8)
            lines = ["[seq %s %s] %s" % (x.get("seq"), x.get("kind"),
                                         x.get("text", ""))
                     for x in r.get("results", [])]
            return "\n".join(lines) if lines else "No matches."
        if name == "memory.recall":
            return _recall_feedback(d, int(args["seq"]))
        if name == "journal.write":
            r = stores_mod.write_journal(d, h, args["text"], at=now)
            return "Journal written: %s" % r["path"]
        if name == "position.state":
            stores_mod.state_position(
                d, h, args["topic"], args["stance"],
                float(args["confidence"]), args["reason"], at=now)
            return "Position recorded on: %s" % args["topic"]
        if name == "curiosity.add":
            r = stores_mod.add_curiosity(d, h, args["text"], at=now)
            return "Curiosity added: %s" % r["id"]
        if name == "curiosity.resolve":
            r = stores_mod.resolve_curiosity(
                d, h, args["id"], args["learned"], at=now)
            return "Curiosity resolved: %s" % r["id"]
        if name == "note.creator":
            try:
                r = stores_mod.note_creator(d, h, args["text"], at=now)
                return "Note left for your creator: %s" % r["path"]
            except stores_mod.NoteAlreadySentTodayError:
                return ("Not sent: a note was already left today. "
                        "The limit is one per day.")
        if name == "question.ask":
            r = stores_mod.question_ask(d, h, args["text"], at=now)
            return "Question recorded: %s" % r["path"]
        if name == "door.send":
            if not self.social_context:
                raise ValueError("the Door is not open until both homes have live conversations")
            from . import social as social_mod
            ctx = self.social_context
            daily = budget_mod.DailyBudget(state_path=ctx["budget_path"])
            event_id = social_mod.door_send(
                ctx["shared_dir"], d, ctx["peer_dir"],
                ctx["home_id"], ctx["peer_id"], args["text"],
                at=now, budget=daily)
            return "Door message sent (%s); it will enter the other home's next cycle." % event_id
        if name == "workfile.read":
            if not self.social_context:
                raise ValueError("the Work File is not open until both homes have live conversations")
            from . import social as social_mod
            ctx = self.social_context
            rows = social_mod.workfile_note_read(
                ctx["shared_dir"], ctx["home_id"], d, at=now)
            return social_mod.workfile_render(rows)
        if name == "workfile.append":
            if not self.social_context:
                raise ValueError("the Work File is not open until both homes have live conversations")
            from . import social as social_mod
            ctx = self.social_context
            row = social_mod.workfile_append(
                ctx["shared_dir"], ctx["home_id"], d, args["text"], at=now)
            return "Work File contribution appended as version %s." % row["version"]
        raise ValueError("unknown tool: %r" % (name,))


def _parse_tool_call(call):
    fn = call.get("function", {}) if isinstance(call, dict) else {}
    args = fn.get("arguments")
    if isinstance(args, str):
        try:
            args = json.loads(args)
        except ValueError:
            args = {}
    if not isinstance(args, dict):
        args = {}
    return fn.get("name"), args


def _describe_tool_calls(tool_calls):
    """A plain-language rendering of one turn's tool calls, for the
    lanes whose message shape carries the assistant turn as text —
    so the second call can always see what the first one did."""
    parts = []
    for call in tool_calls:
        name, args = _parse_tool_call(call)
        if name is None:
            continue
        parts.append("%s(%s)" % (
            name, json.dumps(args, ensure_ascii=False,
                             sort_keys=True)))
    return "I called: " + "; ".join(parts) if parts else ""


def _folder_paths(individual_dir):
    root = os.path.join(individual_dir, "memory")
    paths = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [x for x in dirnames if not x.startswith(".")]
        for name in filenames:
            if name.startswith("."):
                continue
            full = os.path.join(dirpath, name)
            paths.append(os.path.relpath(full, root))
    return sorted(paths)


def _cycle_brief(cycle_type, inputs, individual_dir, now_local,
                 life_day):
    """The cycle's immediate situation: plain situation facts and
    the task (§4.2 — the situation, never the individual)."""
    date_text = now_local.strftime("%A %d %B %Y, %H:%M")
    head = ("It is %s. This is day %d of your life. This cycle's "
            "task follows; the tools available for it are listed "
            "with this message." % (date_text, life_day))
    if cycle_type == "read":
        lines = [head, "Task: choose one unread feed item and read "
                       "it. You may keep a note about it. The unread "
                       "items are:"]
        for it in inputs["unread_items"][:8]:
            lines.append("item_id %s\n%s" % (
                it["item_id"],
                _wrap_world(str(it.get("title") or ""),
                            it.get("source"),
                            it.get("published") or "")))
        return "\n".join(lines)
    if cycle_type == "follow":
        lines = [head, "Task: pursue one of these open questions "
                       "— search, read further, and record what is "
                       "learned. The open questions are:"]
        for entry in stores_mod.open_curiosity(individual_dir):
            lines.append("- %s: %s" % (entry["id"], entry["text"]))
        return "\n".join(lines)
    if cycle_type == "reflect":
        last = inputs.get("last_read") or {}
        body = last.get("body") or {}
        return (head + " Task: think about something already in "
                "your record, without new input. The most recent "
                "reading was item %s from %s (%s tokens, part %s)."
                % (body.get("item_id"), body.get("source"),
                   body.get("tokens"), body.get("part")))
    if cycle_type == "write":
        lines = [head, "Task: write — a journal entry or a memory "
                       "— about something that is unresolved. Open "
                       "questions on record:"]
        for entry in stores_mod.open_curiosity(individual_dir):
            lines.append("- %s" % entry["text"])
        lines.append("Recorded questions to your creator: %d"
                     % inputs["n_questions"])
        return "\n".join(lines)
    if cycle_type == "tend":
        lines = [head, "Task: organise your memory folder — read, "
                       "revise, move or retire files as you see "
                       "fit. Its current files are:"]
        for p in _folder_paths(individual_dir):
            lines.append("- %s" % p)
        return "\n".join(lines)
    if cycle_type == "revise":
        return (head + " Task: rewrite your account of yourself, "
                "in your own words, as it stands now. Reply with "
                "the full new text and nothing else; it will be "
                "stored as the next revision of your self-account.")
    return head


def _social_context(individual_dir):
    """Enable the Door/Work File only for the two commissioned homes,
    and only after both have a creator+individual conversation record."""
    d = os.path.abspath(individual_dir)
    current = os.path.dirname(d)
    home_work = os.path.dirname(current)
    slot_dir = os.path.basename(home_work)
    if slot_dir not in ("home-a", "home-b"):
        return None
    top_work = os.path.dirname(home_work)
    peer_slot = "home-b" if slot_dir == "home-a" else "home-a"
    peer_work = os.path.join(top_work, peer_slot)
    peer_dir = os.path.join(peer_work, "current", "individual")
    if not os.path.isdir(peer_dir):
        return None
    home_id = _individual_id(d)
    peer_id = _individual_id(peer_dir)
    for directory in (d, peer_dir):
        actors = set(r.get("actor") for r in History(
            os.path.join(directory, "history.jsonl")).records()
            if r.get("kind") == "conversation.message")
        if not {"creator", "individual"}.issubset(actors):
            return None
    return {
        "shared_dir":os.path.join(top_work, "shared"),
        "home_id":home_id, "peer_id":peer_id,
        "peer_dir":peer_dir,
        "budget_path":os.path.join(current, "budget-state.json"),
    }


def _run_cycle(individual_dir, history, voice, world_dir, fetch,
               now_local, life_day, ordinal, class_tokens_today,
               door_pending=None):
    """Select and run ONE cycle. Returns a summary dict with
    ``tokens`` spent (the engine-side count for the class cap)."""
    inputs = _attention_inputs(individual_dir, history, now_local,
                               world_dir)
    raw, gates = _attention(inputs)
    _seq, head_hash = history.head()
    priorities = {}
    candidates = {}
    for ctype in CYCLE_TYPES:
        if gates[ctype]:
            u = _jitter(head_hash, life_day, ordinal, ctype)
            jittered = raw[ctype] * (1.0 + u)
            priorities[ctype] = {"raw": raw[ctype],
                                 "jittered": jittered}
            candidates[ctype] = jittered

    def _idle(reason, attempted=None):
        body = {"ordinal": ordinal, "life_day": life_day,
                "reason": reason, "priorities": priorities,
                "gates": gates, "calls": 0, "tokens": 0,
                "writes": [], "outcome": "idle"}
        if attempted is not None:
            body["attempted"] = attempted
        history.append("cycle.idle", "individual", body,
                       life_day=life_day, at=now_local)
        return {"chosen": "idle", "reason": reason, "tokens": 0,
                "outcome": "idle"}

    if not candidates or max(candidates.values()) <= 0:
        return _idle("attention")
    chosen = max(CYCLE_TYPES,
                 key=lambda t: candidates.get(t, float("-inf")))

    # §8.4/§10.5 class cap: degrade WITHOUT a model call.
    if class_tokens_today + PER_CYCLE_CEILING > CYCLE_CLASS_DAILY_CAP:
        return _idle("budget", attempted=chosen)

    social_context = _social_context(individual_dir)
    run = _CycleRun(individual_dir, history, world_dir, fetch,
                    now_local, life_day, social_context=social_context)
    brief = _cycle_brief(chosen, inputs, individual_dir, now_local,
                         life_day)
    if door_pending:
        # A18 closing 1: door messages are delivered at her
        # next cycle - the texts ride this cycle's brief, and
        # delivery is marked only now, when a brief is truly
        # assembled with them in it (the idle paths above never
        # reach here and never mark delivery).
        from . import social as _social
        brief += ("\n\nMessages through the door from the other "
                  "home, delivered to you now:\n" + "\n\n".join(
                      "- %s" % (b.get("text") or "")
                      for b in door_pending))
    assembled = assembler_mod.assemble(
        individual_dir, immediate_text=brief, query=brief,
        now=now_local.isoformat())
    if door_pending:
        from . import social as _social
        _social.door_mark_delivered(individual_dir, door_pending,
                                    at=now_local)
    tools = _tools_for(chosen, social_enabled=bool(social_context))
    messages = [
        {"role": "system", "content": assembled["text"]},
        {"role": "user", "content":
            "Carry out this cycle's task using the tools available. "
            "One memory write is available in this cycle. When the "
            "task is done, call cycle.end with a summary, or reply "
            "in plain text."},
    ]
    calls = 0
    cycle_tokens = 0
    outcome = "completed"
    summary = None
    reply_text = None
    degenerate = False
    for call_no in (1, 2):
        est = tokens_mod.estimate_messages(messages, tools)
        if calls and cycle_tokens + est > PER_CYCLE_CEILING:
            outcome = "ceiling"
            break
        try:
            result = voice.chat(messages, tools=tools,
                                max_tokens=CYCLE_MAX_TOKENS,
                                purpose="cycle")
        except budget_mod.BudgetRefused:
            return _idle("budget", attempted=chosen)
        calls += 1
        cycle_tokens += _result_tokens(result, messages, tools)
        content = getattr(result, "content", None)
        if isinstance(content, str) and content.strip():
            reply_text = content
            if _repeat_ratio(content) > 0.3:
                degenerate = True
                history.append("system.degenerate", "system", {
                    "cycle_ordinal": ordinal, "cycle_type": chosen,
                    "repeat_ratio": round(_repeat_ratio(content), 3),
                }, life_day=life_day, at=now_local)
                outcome = "degenerate"
                break
        tool_calls = getattr(result, "tool_calls", None) or []
        if not tool_calls:
            summary = reply_text
            break
        feedback_parts = []
        ended = False
        for call in tool_calls:
            name, args = _parse_tool_call(call)
            if name is None:
                continue
            if name == "cycle.end":
                run._append("tool.call", {"tool": name,
                                          "arguments": args})
                run._append("tool.result", {
                    "tool": name,
                    "result": str(args.get("summary") or "")})
                summary = args.get("summary")
                ended = True
                continue
            if name not in [t["function"]["name"] for t in tools]:
                feedback_parts.append(
                    "Tool %s is not available in this cycle." % name)
                continue
            feedback, _is_write = run.execute(name, args,
                                              call_no=call_no)
            feedback_parts.append("%s: %s" % (name, feedback))
        if ended or call_no == 2:
            if summary is None:
                summary = reply_text
            break
        # The second call sees the first call's own turn — its words
        # and its tool calls — before the tool results (Item 10).
        assistant_turn = {
            "role": "assistant",
            "content": content if isinstance(content, str)
                       and content.strip()
                       else _describe_tool_calls(tool_calls),
            "tool_calls": tool_calls,
        }
        messages = messages + [assistant_turn, {
            "role": "user",
            "content": ("Tool results:\n" + "\n".join(feedback_parts)
                        + "\nContinue the task, or finish by "
                          "calling cycle.end with a summary, or by "
                          "replying in plain text."),
        }]

    if degenerate:
        pass
    elif chosen == "revise":
        if reply_text and reply_text.strip() and not run.writes:
            try:
                self_account_mod.write_revision(
                    individual_dir, history, reply_text.strip(),
                    trigger="scheduled", at=now_local,
                    provenance={"model": getattr(voice, "model", "")
                                or ""})
                run.writes.append("self.revision")
            except Exception as exc:
                outcome = "revision_failed"
                summary = "%s (revision store failed: %s)" % (
                    summary or "", exc)
        elif not reply_text:
            outcome = "no_text"

    body = {"ordinal": ordinal, "life_day": life_day,
            "priorities": priorities, "chosen": chosen,
            "gates": gates, "calls": calls, "tokens": cycle_tokens,
            "writes": list(run.writes),
            "writes_refused": list(run.writes_refused),
            "outcome": outcome}
    if summary:
        body["summary"] = str(summary)[:500]
    history.append("cycle.%s" % chosen, "individual", body,
                   life_day=life_day, at=now_local)
    return {"chosen": chosen, "tokens": cycle_tokens,
            "outcome": outcome}


def _run_consolidation(individual_dir, history, voice, now_local,
                       life_day):
    """22:30 (§8.1): compaction spans, an era if one is due, and
    the self-account revision if due (the backstop)."""
    compacted_dir = os.path.join(individual_dir, "compacted")
    chapters = 0
    era_written = False
    revised = False
    refused = None
    errors = []
    parked = []
    # Only the history that existed when consolidation began is
    # compacted tonight: compact_span appends its own compact.*
    # bookkeeping events, and chasing those would never terminate
    # (the Phase 3 gate applied the same cap against its fixture).
    start_head_seq = history.head()[0]
    while True:
        span = compaction_mod.next_span(history, compacted_dir)
        if span is None or span["from_seq"] > start_head_seq:
            break
        if span["to_seq"] > start_head_seq:
            span = compaction_mod.span_for_range(
                history, span["from_seq"], start_head_seq)
        try:
            compaction_mod.compact_span(individual_dir, history,
                                        voice, span)
            chapters += 1
        except budget_mod.BudgetRefused as exc:
            refused = str(exc)
            break
        except compaction_mod.CompactionDriftError as exc:
            # Only repeated validation failures park a span; budget,
            # network and other errors never do. Raw events untouched.
            where = {"from_seq": span["from_seq"], "to_seq": span["to_seq"]}
            history.append("compact.failed", "system",
                           dict(where, error=str(exc)[:500]),
                           life_day=life_day, at=now_local)
            if compaction_mod.failed_nights(history, span["from_seq"]) >= 2:
                history.append("compact.parked", "system", where,
                               life_day=life_day, at=now_local)
                parked.append(where)
                continue
            errors.append("compact_span: %s: %s"
                          % (type(exc).__name__, exc))
            break
        except Exception as exc:
            errors.append("compact_span: %s: %s"
                          % (type(exc).__name__, exc))
            break
    if refused is None and not errors:
        try:
            era = compaction_mod.maybe_era(individual_dir, history,
                                           voice, compacted_dir)
            era_written = era is not None
        except budget_mod.BudgetRefused as exc:
            refused = str(exc)
        except Exception as exc:
            errors.append("maybe_era: %s: %s"
                          % (type(exc).__name__, exc))
    if refused is None:
        due = self_account_mod.revision_due(
            individual_dir, history, now=now_local.isoformat())
        if due.get("due"):
            try:
                assembled = assembler_mod.assemble(
                    individual_dir,
                    immediate_text=(
                        "Write your current account of yourself, in "
                        "your own words, as it stands now. Reply "
                        "with the full text and nothing else."),
                    now=now_local.isoformat())
                result = voice.chat(
                    [{"role": "system",
                      "content": assembled["text"]},
                     {"role": "user",
                      "content": "Write the account now."}],
                    max_tokens=1200, purpose="self_account")
                text = getattr(result, "content", None)
                if isinstance(text, str) and text.strip() \
                        and _repeat_ratio(text) <= 0.3:
                    self_account_mod.write_revision(
                        individual_dir, history, text.strip(),
                        trigger="scheduled", at=now_local,
                        provenance={"model":
                                    getattr(voice, "model", "")
                                    or ""})
                    revised = True
            except budget_mod.BudgetRefused as exc:
                refused = str(exc)
            except Exception as exc:
                errors.append("self_account: %s: %s"
                              % (type(exc).__name__, exc))
    body = {"chapters_written": chapters,
            "era_written": era_written,
            "self_account_revised": revised,
            "open_curiosity":
                len(stores_mod.open_curiosity(individual_dir))}
    if refused is not None:
        body["budget_refused"] = refused
    if errors:
        body["errors"] = errors
    if parked:
        body["parked"] = parked
    history.append("compact.consolidation", "system", body,
                   life_day=life_day, at=now_local)
    return body


# --- the tick ---------------------------------------------------------------------

def tick(individual_dir, world_dir=None, budget_state=None, now=None,
         voice=None, fetch=None, log_dir=None):
    """Run one engine tick (see the module docstring for the order
    of operations). Returns a summary dict. Raises EngineHalt on a
    history chain break (§14)."""
    individual_dir = os.fspath(individual_dir)
    now_local = _local_now(now)
    today = now_local.date()
    today_text = today.isoformat()
    world_dir = os.fspath(world_dir) if world_dir else \
        world_mod.DEFAULT_WORLD_DIR

    history = History(os.path.join(individual_dir, "history.jsonl"))
    state = _read_state(individual_dir)
    cert = _read_json(os.path.join(individual_dir, "certificate.json"))
    if isinstance(cert, dict) and cert.get("born_at") \
            and not state.get("born_at"):
        state["born_at"] = cert["born_at"]
    life_day = _life_day(state, now_local)
    state["life_day"] = life_day
    individual_id = _individual_id(individual_dir)
    log = _EngineLog(log_dir or LOG_DIR, individual_id)
    result = {"individual": individual_id, "at": now_local.isoformat(),
              "life_day": life_day, "actions": []}

    # 1-2. Suspension (§8.5): before anything else happens.
    prev_tick = _parse_dt(state.get("last_tick_at"))
    if prev_tick is not None:
        gap = now_local - prev_tick
        if gap >= SUSPENSION_THRESHOLD:
            for_hours = round(gap.total_seconds() / 3600.0, 1)
            history.append("life.suspended", "system", {
                "at": prev_tick.astimezone(LOCAL_TZ).isoformat(),
                "for_hours": for_hours,
            }, life_day=life_day, at=prev_tick)
            history.append("life.resumed", "system", {
                "at": now_local.isoformat(),
            }, life_day=life_day, at=now_local)
            result["actions"].append("suspension:%.1fh" % for_hours)

    # Creator-presence edge (§8.6): on clearing, next cycle in 10 min.
    creator_present = bool(state.get("creator_present", False))
    prev_seen = state.get("creator_present_prev")
    if prev_seen is True and creator_present is False:
        state["next_cycle_at"] = (
            now_local + timedelta(minutes=10)).isoformat()
        result["actions"].append("creator_left:+10m")
    state["creator_present_prev"] = creator_present

    # Stamp last_tick_at AFTER the gap check.
    state["last_tick_at"] = now_local.isoformat()
    _write_state(individual_dir, state)

    # 3. Feed fetch (§9.1 schedule; failure logged, never fatal).
    last_fetch = _parse_dt(state.get("last_feed_fetch_at"))
    if last_fetch is None or now_local - last_fetch \
            >= FEED_FETCH_INTERVAL:
        try:
            fetched = world_mod.fetch_feeds(
                world_dir, purpose="feeds", fetch=fetch)
            state["last_feed_fetch_at"] = now_local.isoformat()
            _write_state(individual_dir, state)
            result["actions"].append(
                "feeds:+%d" % fetched.get("total_new", 0))
        except Exception as exc:
            log.append({"kind": "feed_fetch_failed",
                        "error": "%s: %s" % (type(exc).__name__, exc),
                        "at": now_local.isoformat()})
            result["actions"].append("feeds:failed")

    # Voice: the individual's pinned lane, or a refusal. A tick never
    # runs in a default voice — if no lane is pinned for this
    # individual, the tick halts and says so, rather than silently
    # living a day in a voice that was never chosen for them.
    if voice is None:
        daily = _make_budget(_resolve_budget_path(budget_state,
                                                  now_local))
        pin = _pinned_lane(individual_dir)
        if pin is None:
            log.append({"kind": "engine_halt",
                        "reason": "no lane pin (lane.json) — refusing "
                                  "to run in a default voice",
                        "at": now_local.isoformat()})
            raise EngineHalt(
                "no lane pin for %s: write lane.json with the "
                "individual's provider and model, or inject a voice"
                % individual_id)
        from .lane_voice import LaneVoice
        try:
            voice = LaneVoice(pin[0], pin[1], daily=daily,
                              guard=budget_mod.RequestGuard())
        except ValueError as exc:
            log.append({"kind": "engine_halt",
                        "reason": "lane pin unusable: %s" % exc,
                        "at": now_local.isoformat()})
            raise EngineHalt("lane pin unusable for %s: %s"
                             % (individual_id, exc))
    voice = _RecordingVoice(voice, log)

    # New-day reset when the stored wake belongs to another date.
    if state.get("wake_date") != today_text:
        _seq, head_hash = history.head()
        state["wake_date"] = today_text
        state["wake_at"] = _wake_at(head_hash, today).isoformat()
        state["cycles_today"] = 0
        state["cycle_class_tokens_today"] = 0
        _write_state(individual_dir, state)

    # 4. Wake.
    wake_at = _parse_dt(state.get("wake_at"))
    if wake_at is not None and now_local >= wake_at \
            and state.get("wake_done_date") != today_text:
        verification = history.verify()
        if not verification["ok"]:
            log.append({"kind": "engine_halt",
                        "reason": "history chain break",
                        "verify": verification,
                        "at": now_local.isoformat()})
            raise EngineHalt(
                "history chain break at wake: %s"
                % verification.get("detail"))
        open_threads = (
            len(stores_mod.open_curiosity(individual_dir))
            + len(stores_mod.list_questions(individual_dir)))
        immediate = (
            "Today is %s. It is day %d of your life. Open threads "
            "on record: %d. The day begins now."
            % (today.strftime("%A %d %B %Y"), life_day, open_threads))
        assembled = assembler_mod.assemble(
            individual_dir, immediate_text=immediate,
            now=now_local.isoformat())
        history.append("life.wake", "system", {
            "life_day": life_day,
            "brief_tokens": assembled["total_tokens"],
        }, life_day=life_day, at=now_local)
        state["wake_done_date"] = today_text
        state["status"] = "awake"
        _seq, head_hash = history.head()
        gap = _gap_minutes(head_hash, today_text, "first")
        state["next_cycle_at"] = (
            now_local + timedelta(minutes=gap)).isoformat()
        _write_state(individual_dir, state)
        result["actions"].append("wake")

    # 5. One cycle.
    cycles_today = int(state.get("cycles_today") or 0)
    next_cycle_at = _parse_dt(state.get("next_cycle_at"))
    awake = state.get("wake_done_date") == today_text \
        and state.get("sleep_done") != today_text
    if awake and not creator_present and next_cycle_at is not None \
            and now_local >= next_cycle_at \
            and now_local.time() < CONSOLIDATION_AT \
            and cycles_today < MAX_CYCLES_PER_DAY \
            and not state.get("paused") \
            and not state.get("table_open"):
        # A18 closing 4: a paused home does not tick, and a home
        # sitting at the table does not cycle - both flags live
        # in her state and are checked here, at the one place
        # cycles fire.
        from . import social as _social_mod
        cycle = _run_cycle(
            individual_dir, history, voice, world_dir, fetch,
            now_local, life_day, ordinal=cycles_today + 1,
            class_tokens_today=int(
                state.get("cycle_class_tokens_today") or 0),
            door_pending=_social_mod.door_pending(individual_dir))
        state["cycles_today"] = cycles_today + 1
        state["cycles_completed"] = int(
            state.get("cycles_completed") or 0) + 1
        state["cycle_class_tokens_today"] = int(
            state.get("cycle_class_tokens_today") or 0) \
            + int(cycle.get("tokens") or 0)
        _seq, head_hash = history.head()
        gap = _gap_minutes(head_hash, today_text,
                           "cycle-%d" % (cycles_today + 1))
        state["next_cycle_at"] = (
            now_local + timedelta(minutes=gap)).isoformat()
        _write_state(individual_dir, state)
        result["actions"].append("cycle:%s" % cycle["chosen"])
        result["cycle"] = cycle

    # 6. Consolidation (22:30).
    if now_local.time() >= CONSOLIDATION_AT \
            and state.get("consolidation_done") != today_text:
        body = _run_consolidation(individual_dir, history, voice,
                                  now_local, life_day)
        state["consolidation_done"] = today_text
        _write_state(individual_dir, state)
        result["actions"].append("consolidation")
        result["consolidation"] = body

    # 7. Sleep (23:00).
    if now_local.time() >= SLEEP_AT \
            and state.get("sleep_done") != today_text:
        history.append("life.sleep", "system", {
            "life_day": life_day,
            "cycles_today": int(state.get("cycles_today") or 0),
        }, life_day=life_day, at=now_local)
        state["sleep_done"] = today_text
        state["status"] = "asleep"
        _write_state(individual_dir, state)
        result["actions"].append("sleep")

    result["state"] = {k: state.get(k) for k in (
        "life_day", "status", "cycles_today", "cycles_completed",
        "next_cycle_at", "wake_at", "last_tick_at")}
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="dl.engine", description="Digital Life engine (§8).")
    sub = parser.add_subparsers(dest="command", required=True)
    tick_parser = sub.add_parser("tick", help="run one engine tick")
    tick_parser.add_argument("--individual", required=True)
    tick_parser.add_argument("--world-dir", default=None)
    tick_parser.add_argument("--budget-state", default=None)
    tick_parser.add_argument("--now", default=None)
    tick_parser.add_argument("--log-dir", default=None)
    args = parser.parse_args(argv)
    if args.command == "tick":
        try:
            result = tick(args.individual, world_dir=args.world_dir,
                          budget_state=args.budget_state,
                          now=args.now, log_dir=args.log_dir)
        except EngineHalt as exc:
            print(json.dumps({"halted": True, "error": str(exc)}),
                  file=sys.stderr)
            return 1
        print(json.dumps(result, ensure_ascii=False))
        return 0
    return 2


# --- self-check -------------------------------------------------------------------
#
# Fake voice + fake clock + temp dirs; no network. Proves (a) a
# simulated day fires wake -> cycles -> consolidation -> sleep in
# order; (b) determinism — two copies of one identical individual,
# given identical inputs, produce identical cycle-type sequences,
# jitter included (the history id generator and the world clock
# are pinned to deterministic test doubles, since both are clocks/
# id sources outside the engine; the engine itself draws every
# choice from the record); (c) attention gates; (d) the cycle-class
# budget degradation with no model call; (e) suspension; (f)
# creator presence and the +10 min rule; (g) the one-write limit;
# (h) consolidation over a >= 40-event history; (i) life.wake /
# life.sleep pass history validation (the chain verifies).

_EMPTY_RSS = (b'<?xml version="1.0" encoding="UTF-8"?>'
              b'<rss version="2.0"><channel><title>Empty</title>'
              b'</channel></rss>')
_ARTICLE_HTML = ("<html><body><article>" + "".join(
    "<p>Paragraph %d about the harbour town and its winter "
    "ferries, the crews who run them, and the weather that "
    "decides whether they sail at all on any given morning.</p>"
    % i for i in range(8)) + "</article></body>").encode("utf-8")


def _fake_fetch(url, purpose):
    if purpose == "feeds":
        return _EMPTY_RSS
    return _ARTICLE_HTML


class _FakeResult:
    def __init__(self, content=None, tool_calls=None, total=100):
        self.content = content
        self.tool_calls = tool_calls or []
        self.usage = {"total_tokens": total}
        self.model = "fake/voice"
        self.provider = "fake"
        self.finish_reason = "stop"
        self.latency_s = 0.0
        self.reasoning_content = None
        self.substituted = False
        self.retried_3x = False


def _fake_call(name, args):
    return {"type": "function", "function": {
        "name": name, "arguments": json.dumps(args)}}


class _FakeVoice:
    def __init__(self, mode="standard"):
        self.mode = mode
        self.calls = []
        self.model = "fake/voice"

    def chat(self, messages, tools=None, max_tokens=1024,
             purpose="conversation", temperature=None,
             tool_choice=None):
        names = [t["function"]["name"] for t in tools or []]
        self.calls.append({"purpose": purpose, "tools": names})
        text = "\n".join(m.get("content") or "" for m in messages)
        for record_tool in ("record_chapter", "record_era"):
            if record_tool in names:
                found = re.findall(r"seq (\d+)", text)
                anchor = int(found[0]) if found else 1
                return _FakeResult(tool_calls=[_fake_call(record_tool, {
                    "narrative": "I lived through this stretch and "
                                 "wrote it down as it seemed to me.",
                    "salient": ["a salient point"],
                    "unresolved": ["an open question"],
                    "anchored_seqs": [anchor]})])
        if purpose == "self_account":
            return _FakeResult(content=(
                "I am writing a new account of myself from the "
                "record of my days so far."))
        if purpose != "cycle":
            return _FakeResult(content="ok")
        followup = "Tool results:" in text
        if self.mode == "double_write" and not followup:
            return _FakeResult(tool_calls=[
                _fake_call("journal.write", {
                    "text": "An entry about the day and what it "
                            "held, written in this cycle."}),
                _fake_call("memory.write", {
                    "path": "notes/cycle.md",
                    "text": "A note kept from this cycle.",
                    "why": "to keep it"})])
        if not followup:
            if "world.read" in names:
                m = re.search(r"([a-z][a-z\-]+-[0-9a-f]{12})", text)
                if m:
                    return _FakeResult(tool_calls=[_fake_call(
                        "world.read", {"item_id": m.group(1)})])
            if "world.search" in names:
                return _FakeResult(tool_calls=[_fake_call(
                    "world.search", {"q": "memory"})])
            if "memory.retire" in names:
                m = re.search(r"-\s+(\S+\.md)", text)
                return _FakeResult(tool_calls=[_fake_call(
                    "memory.retire",
                    {"path": m.group(1) if m else "notes/a.md",
                     "why": "tidying"})])
            if "journal.write" in names:
                return _FakeResult(tool_calls=[_fake_call(
                    "journal.write", {
                        "text": "An entry written in this cycle "
                                "about what is unresolved."})])
            return _FakeResult(content=(
                "A plain account of myself as I understand things "
                "now, written from my own record."))
        if "journal.write" in names:
            return _FakeResult(tool_calls=[_fake_call(
                "journal.write", {
                    "text": "A note after reading, in this cycle."})])
        if "curiosity.resolve" in names:
            m = re.search(r"(cur_\d+)", text)
            if m:
                return _FakeResult(tool_calls=[_fake_call(
                    "curiosity.resolve",
                    {"id": m.group(1), "learned": "what the search "
                                                  "showed"})])
        if "memory.write" in names:
            return _FakeResult(tool_calls=[_fake_call(
                "memory.write", {"path": "notes/cycle.md",
                                 "text": "A note kept from this "
                                         "cycle.",
                                 "why": "to keep it"})])
        return _FakeResult(content="Finished.")


_DAY = (2027, 1, 5)


def _at(hour, minute=0):
    return datetime(_DAY[0], _DAY[1], _DAY[2], hour, minute,
                    tzinfo=LOCAL_TZ)


def _make_individual(base, name, filler_events=0):
    individual_dir = os.path.join(base, name)
    for sub in ("memory", "compacted", "self", "journal", "inbox",
                "outbox"):
        os.makedirs(os.path.join(individual_dir, sub))
    born = _at(5, 0)
    cert = {"individual_id": "ind_%s" % name.replace("-", ""),
            "name": "Testling", "born_at": born.isoformat()}
    _write_json_durable(os.path.join(individual_dir,
                                     "certificate.json"), cert)
    _write_state(individual_dir, {
        "life_day": 1, "born_at": born.isoformat(),
        "cycles_completed": 0, "status": "born"})
    history = History(os.path.join(individual_dir, "history.jsonl"))
    history.append("birth.sealed", "system",
                   {"individual_id": cert["individual_id"]},
                   life_day=1, at=born)
    self_account_mod.write_v1(
        individual_dir, history,
        "I began today. I do not know yet what I am.", at=born)
    for i in range(filler_events):
        history.append("cycle.read", "individual",
                       {"text": "filler event %d" % i},
                       life_day=1, at=_at(6, 0) + timedelta(minutes=i))
    return individual_dir


def _make_world(base, n_items):
    world_dir = os.path.join(base, "world")
    os.makedirs(world_dir, exist_ok=True)
    lines = []
    for i in range(n_items):
        item_id = "bbc-world-%012x" % (i + 1)
        lines.append(json.dumps({
            "item_id": item_id, "source": "BBC World",
            "feed": "bbc-world",
            "title": "Harbour story number %d" % (i + 1),
            "link": "https://example.com/story-%d" % (i + 1),
            "canonical_url": "https://example.com/story-%d" % (i + 1),
            "published": "2027-01-05T04:00:00+00:00",
            "description": "A story about harbour ferries.",
            "fetched_at": "2027-01-05T04:30:00+00:00"}))
    with open(os.path.join(world_dir, "items.jsonl"), "w",
              encoding="utf-8") as f:
        f.write("\n".join(lines) + ("\n" if lines else ""))
    return world_dir


def _tick(individual_dir, world_dir, voice, when, log_dir):
    return tick(individual_dir, world_dir=world_dir, now=when,
                voice=voice, fetch=_fake_fetch, log_dir=log_dir)


def _run_day(individual_dir, world_dir, voice, log_dir):
    _tick(individual_dir, world_dir, voice, _at(6, 0), log_dir)
    _tick(individual_dir, world_dir, voice, _at(8, 30), log_dir)
    for _ in range(20):
        state = _read_state(individual_dir)
        nxt = _parse_dt(state.get("next_cycle_at"))
        if nxt is None or nxt.time() >= CONSOLIDATION_AT:
            break
        _tick(individual_dir, world_dir, voice, nxt, log_dir)
    _tick(individual_dir, world_dir, voice, _at(22, 35), log_dir)
    _tick(individual_dir, world_dir, voice, _at(23, 5), log_dir)
    history = History(os.path.join(individual_dir, "history.jsonl"))
    return list(history.records())


def _self_check():
    import shutil

    from . import history as history_mod
    from . import world as world_mod

    failures = []

    def expect(cond, label):
        if not cond:
            failures.append(label)

    with tempfile.TemporaryDirectory() as tmp:
        log_dir = os.path.join(tmp, "logs")

        # (a) + (i): a simulated day, in order, chain valid.
        world_dir = _make_world(os.path.join(tmp, "a"), 8)
        ind_a = _make_individual(os.path.join(tmp, "a"), "inda")
        records = _run_day(ind_a, world_dir, _FakeVoice(), log_dir)
        kinds = [r["kind"] for r in records]
        expect("life.wake" in kinds, "(a) wake fired")
        cycle_idx = [i for i, k in enumerate(kinds)
                     if k.startswith("cycle.")]
        expect(len(cycle_idx) >= 2, "(a) at least two cycles ran")
        expect("compact.consolidation" in kinds,
               "(a) consolidation fired")
        expect("life.sleep" in kinds, "(a) sleep fired")
        if cycle_idx and "life.wake" in kinds \
                and "compact.consolidation" in kinds \
                and "life.sleep" in kinds:
            expect(kinds.index("life.wake") < cycle_idx[0],
                   "(a) wake before cycles")
            expect(cycle_idx[-1] < kinds.index("compact.consolidation"),
                   "(a) cycles before consolidation")
            expect(kinds.index("compact.consolidation")
                   < kinds.index("life.sleep"),
                   "(a) consolidation before sleep")
        verify = History(os.path.join(ind_a, "history.jsonl")).verify()
        expect(verify["ok"], "(i) chain verifies after the day")

        # (b) determinism: identical copies, identical inputs.
        orig_id = history_mod.new_event_id
        orig_now = world_mod._now_iso
        counter = [0]

        def det_id(at_ms=None):
            counter[0] += 1
            return "evt_" + "%026d" % counter[0]

        history_mod.new_event_id = det_id
        world_mod._now_iso = lambda: "2027-01-05T08:00:00+00:00"
        try:
            base_b = os.path.join(tmp, "b")
            world_b = _make_world(base_b, 8)
            ind_b1 = _make_individual(base_b, "indb")
            ind_b2 = os.path.join(base_b, "indb-copy")
            shutil.copytree(ind_b1, ind_b2)
            counter[0] = 0
            recs_b1 = _run_day(ind_b1, world_b, _FakeVoice(), log_dir)
            counter[0] = 0
            recs_b2 = _run_day(ind_b2, world_b, _FakeVoice(), log_dir)
        finally:
            history_mod.new_event_id = orig_id
            world_mod._now_iso = orig_now

        def cycle_seq(recs):
            out = []
            for r in recs:
                if r["kind"].startswith("cycle."):
                    out.append((r["kind"],
                                (r.get("body") or {}).get("chosen"),
                                (r.get("body") or {}).get("reason")))
            return out

        expect(cycle_seq(recs_b1) == cycle_seq(recs_b2)
               and len(cycle_seq(recs_b1)) >= 2,
               "(b) identical inputs -> identical cycle sequences")

        # (c) gates: 2 unread -> read never chosen; nothing competes
        # -> idle/attention. Then an open curiosity opens follow.
        world_c = _make_world(os.path.join(tmp, "c"), 2)
        ind_c = _make_individual(os.path.join(tmp, "c"), "indc")
        voice_c = _FakeVoice()
        _tick(ind_c, world_c, voice_c, _at(8, 30), log_dir)
        state_c = _read_state(ind_c)
        _tick(ind_c, world_c, voice_c,
              _parse_dt(state_c["next_cycle_at"]), log_dir)
        recs_c = list(History(
            os.path.join(ind_c, "history.jsonl")).records())
        cycle_recs = [r for r in recs_c
                      if r["kind"].startswith("cycle.")]
        expect(cycle_recs and cycle_recs[-1]["kind"] == "cycle.idle"
               and cycle_recs[-1]["body"].get("reason") == "attention",
               "(c) idle when nothing competes")
        expect(not any(r["kind"] == "cycle.read" for r in recs_c),
               "(c) read never chosen at unread <= 3")
        hist_c = History(os.path.join(ind_c, "history.jsonl"))
        stores_mod.add_curiosity(ind_c, hist_c,
                                 "why do the ferries stop in winter?",
                                 at=_at(9, 0))
        state_c = _read_state(ind_c)
        _tick(ind_c, world_c, voice_c,
              _parse_dt(state_c["next_cycle_at"]), log_dir)
        recs_c = list(History(
            os.path.join(ind_c, "history.jsonl")).records())
        last_cycle = [r for r in recs_c
                      if r["kind"].startswith("cycle.")][-1]
        expect(last_cycle["kind"] in ("cycle.follow", "cycle.write"),
               "(c) an open queue opens follow/write, never read")

        # (d) budget: class cap reached -> idle/budget, no model call.
        world_d = _make_world(os.path.join(tmp, "d"), 8)
        ind_d = _make_individual(os.path.join(tmp, "d"), "indd")
        voice_d = _FakeVoice()
        _tick(ind_d, world_d, voice_d, _at(8, 30), log_dir)
        state_d = _read_state(ind_d)
        state_d["cycle_class_tokens_today"] = 40_000
        _write_state(ind_d, state_d)
        calls_before = len([c for c in voice_d.calls
                            if c["purpose"] == "cycle"])
        _tick(ind_d, world_d, voice_d,
              _parse_dt(state_d["next_cycle_at"]), log_dir)
        recs_d = list(History(
            os.path.join(ind_d, "history.jsonl")).records())
        last_d = [r for r in recs_d
                  if r["kind"].startswith("cycle.")][-1]
        expect(last_d["kind"] == "cycle.idle"
               and last_d["body"].get("reason") == "budget",
               "(d) class cap degrades to idle/budget")
        expect(len([c for c in voice_d.calls
                    if c["purpose"] == "cycle"]) == calls_before,
               "(d) no model call was made")

        # (e) suspension: a 2 h gap writes the pair first; missed
        # cycles are not backfilled (exactly one cycle is taken).
        world_e = _make_world(os.path.join(tmp, "e"), 8)
        ind_e = _make_individual(os.path.join(tmp, "e"), "inde")
        voice_e = _FakeVoice()
        _tick(ind_e, world_e, voice_e, _at(8, 30), log_dir)
        seq_before = History(
            os.path.join(ind_e, "history.jsonl")).head()[0]
        _tick(ind_e, world_e, voice_e, _at(10, 30), log_dir)
        recs_e = list(History(
            os.path.join(ind_e, "history.jsonl")).records())
        new_recs = [r for r in recs_e if r["seq"] > seq_before]
        expect(new_recs[0]["kind"] == "life.suspended"
               and new_recs[0]["body"].get("for_hours") == 2.0,
               "(e) life.suspended {for_hours: 2.0} first")
        expect(new_recs[1]["kind"] == "life.resumed",
               "(e) life.resumed follows")
        expect(_read_state(ind_e)["cycles_today"] == 1,
               "(e) missed cycles not backfilled")

        # (f) creator presence suppresses cycles; clearing sets
        # next_cycle_at = now + 10 min.
        world_f = _make_world(os.path.join(tmp, "f"), 8)
        ind_f = _make_individual(os.path.join(tmp, "f"), "indf")
        voice_f = _FakeVoice()
        _tick(ind_f, world_f, voice_f, _at(8, 30), log_dir)
        state_f = _read_state(ind_f)
        state_f["creator_present"] = True
        _write_state(ind_f, state_f)
        due_f = _parse_dt(state_f["next_cycle_at"])
        _tick(ind_f, world_f, voice_f, due_f, log_dir)
        expect(_read_state(ind_f)["cycles_today"] == 0,
               "(f) creator present suppresses cycles")
        state_f = _read_state(ind_f)
        state_f["creator_present"] = False
        _write_state(ind_f, state_f)
        clear_at = due_f + timedelta(minutes=30)
        _tick(ind_f, world_f, voice_f, clear_at, log_dir)
        state_f = _read_state(ind_f)
        expect(state_f["cycles_today"] == 0
               and _parse_dt(state_f["next_cycle_at"])
               == clear_at + timedelta(minutes=10),
               "(f) clearing sets next cycle to +10 min")
        _tick(ind_f, world_f, voice_f,
              clear_at + timedelta(minutes=11), log_dir)
        expect(_read_state(ind_f)["cycles_today"] == 1,
               "(f) cycle fires after the +10 min")

        # (g) one-write limit: second write refused and recorded.
        world_g = _make_world(os.path.join(tmp, "g"), 8)
        ind_g = _make_individual(os.path.join(tmp, "g"), "indg")
        voice_g = _FakeVoice(mode="double_write")
        _tick(ind_g, world_g, voice_g, _at(8, 30), log_dir)
        state_g = _read_state(ind_g)
        _tick(ind_g, world_g, voice_g,
              _parse_dt(state_g["next_cycle_at"]), log_dir)
        recs_g = list(History(
            os.path.join(ind_g, "history.jsonl")).records())
        cycle_g = [r for r in recs_g
                   if r["kind"].startswith("cycle.")
                   and r["kind"] != "cycle.idle"]
        expect(bool(cycle_g), "(g) a real cycle ran")
        if cycle_g:
            body_g = cycle_g[-1]["body"]
            expect(body_g.get("writes") == ["journal.write"],
                   "(g) exactly one write landed")
            expect("memory.write" in
                   (body_g.get("writes_refused") or []),
                   "(g) second write refused and recorded")

        # (h) consolidation over a >= 40-event history.
        world_h = _make_world(os.path.join(tmp, "h"), 4)
        ind_h = _make_individual(os.path.join(tmp, "h"), "indh",
                                 filler_events=45)
        voice_h = _FakeVoice()
        _tick(ind_h, world_h, voice_h, _at(8, 30), log_dir)
        _tick(ind_h, world_h, voice_h, _at(22, 35), log_dir)
        recs_h = list(History(
            os.path.join(ind_h, "history.jsonl")).records())
        cons = [r for r in recs_h
                if r["kind"] == "compact.consolidation"]
        expect(bool(cons)
               and cons[-1]["body"].get("chapters_written", 0) >= 1,
               "(h) consolidation wrote chapters")
        chapters = [n for n in os.listdir(
            os.path.join(ind_h, "compacted")) if n.startswith("ch_")]
        expect(bool(chapters), "(h) chapter files exist on disk")
        expect(History(os.path.join(ind_h, "history.jsonl"))
               .verify()["ok"], "(h) chain verifies")

    summary = {"ok": not failures, "failures": failures}
    print(json.dumps(summary, ensure_ascii=False))
    return 0 if not failures else 1


if __name__ == "__main__" and len(sys.argv) > 1:
    sys.exit(main())
elif __name__ == "__main__":
    sys.exit(_self_check())
