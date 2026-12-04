#!/usr/bin/env python3
"""The serving loop + tracker — the walking engine on the
divider's foundation (Ben's order, 2026-12-03 00:05 MST),
grown by Ben's additions of 2026-12-03 00:19-00:22 MST:

- THE NEWS CORNER holds three real top stories, replaced
  whole every morning (stories.xon, written by the daily
  news job; first fill by hand). A section declares
  INSERTS: stories in its EXON block; its choices grow by
  the day's headlines, and each story is served as its own
  room to read.
- THE BAR HAS PEOPLE. Tomas at the counter, Wren in the
  booths — patrons played live by a subagent from a basic
  character sheet (people.xon): the person is
  predetermined, the words are theirs. The subagent gets
  the sheet and the conversation it is in, nothing else.
  Talking is a way of moving through the world: a choice
  points at a person, and while she talks, her replies are
  conversation unless she names a movement choice, which
  walks her out of the talk.
- RANDOM EVENTS, text-adventure style (Ben, 2026-12-03
  00:22 MST): after she has read a story from the papers,
  Tomas the gossip may come over to her and start a
  conversation about it. Once an evening, never forced —
  a roll of the dice, weighted in his favour.

Everything else stands as built: it works like a text
adventure (serve the room, she answers in her own voice
naming her choice in its own words, the program matches
against what the room offers and moves her); the tracker
is position only (world, file, revision, section); the
world is divided fresh from the file as it stands on
every walk; provider calls go through the one door,
node-chain-test/runtime.py, paced 20 seconds apart across
the whole walk (her lane and the people's lane are the
same pool tonight); the trail lands in a transcript in
town/walks/ and as an automated entry in the walker's
journal, personal chapter. Her prose passes through the
Charble on its way into the record; the people's words
do not (they are not hers, and their counters are their
own business — untracked, at 0 in every way that matters).

Usage: python3 serve.py ember [max_steps] [world.md]
"""
import hashlib, json, random, re, sys, time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).parent
TOWN = HERE.parent
APP = TOWN.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(APP.parent / "node-chain-test"))
sys.path.insert(0, str(APP))
import divide
import liveknock
from charble import jarble

TZ = ZoneInfo("America/Dawson_Creek")
WORLD_FILE = HERE / "grove-tavern.md"
STORIES_FILE = HERE / "stories.xon"
PEOPLE_FILE = HERE / "people.xon"
POEMS_FILE = HERE / "poems.xon"
LETTERS_FILE = HERE / "letters.xon"
BOOKS_FILE = HERE / "books.xon"
WALKS_DIR = TOWN / "walks"
TALK_CAP = 6          # exchanges, then they turn back to the evening
APPROACH_CHANCE = 0.65
EVENING_STEPS = 40    # a night out, not a taster: the step cap is a
                      # runaway guard only (a walker who never calls
                      # it an evening must not loop the lane dry). It
                      # is NOT the drink cap — the 0-10 drink ladder
                      # is Ben's design; this number was Remmy's trial
                      # parameter at 10, raised to 40 at Ben's word
                      # (2026-12-03 00:31 MST): "They should be able
                      # to make more than ten moves for a night out."

WALKERS = {
    "ember": {"chain": "test-chain-B", "binding": "nemotron-ember",
              "name": "Ember"},
    "gary": {"chain": "test-chain-G", "binding": "gemini-gary",
             "name": "Gary", "wake": "gary.md"},
    "ernie": {"chain": "test-chain-H", "binding": "ernie",
              "name": "Ernie", "wake": "ernie.md"},
    "quill": {"chain": "test-chain-C", "binding": "nemotron-quill",
              "name": "Quill"},
    "aster": {"chain": "test-chain-D", "binding": "gptoss-cf",
              "name": "Aster"},
    "alec": {"chain": "test-chain-J", "binding": "gemini",
             "name": "Alec", "wake": "alec.md"},
}
ROUTE_FENCE = re.compile(r"⟦ROUTE:\s*(.+?)⟧")
CALL_FENCE = re.compile(r"⟦CALL:\s*(.+?)⟧")
MISSED_FILE = HERE / "phone-missed.json"
CHANNEL_WAIT_S = 300   # a live talk's patience for the other
                       # side's next turn: her turn may carry a
                       # heartbeat-paced call of her own. A wait
                       # that runs out is a lapsed conversation,
                       # never an error (liveknock's own rule).
DONE = re.compile(r"(done for the (evening|night)|head(ing)? home|"
                  r"that('?s| is) my (evening|night)|i'?m done|"
                  r"call it a (night|evening))", re.I)


def parse_sheet(text, marker):
    """The plain-line sheet form, shared by stories.xon and
    people.xon: blocks open with 'MARKER: id'; inside, a
    'KEY: value' line opens a field and plain lines that
    follow belong to it (that's how BODY and PROMPT run
    long). Returns an ordered dict of id -> fields."""
    blocks, cur, field = {}, None, None
    for raw in text.splitlines():
        if raw.startswith("#"):
            continue
        m = re.match(rf"^{marker}:\s*(\S+)\s*$", raw)
        if m:
            cur = blocks[m.group(1)] = {}
            field = None
            continue
        m = re.match(r"^([A-Z]+):\s*(.*)$", raw)
        if cur is not None and m:
            field = m.group(1)
            cur[field] = m.group(2)
            continue
        if cur is not None and field and raw.strip():
            cur[field] = (cur[field] + "\n" + raw).strip() \
                if cur[field] else raw.strip()
    return blocks


def load_stories():
    raw = STORIES_FILE.read_text()
    date = re.search(r"^DATE:\s*(.+)$", raw, re.M).group(1).strip()
    stories = parse_sheet(raw, "STORY")
    return date, stories


def load_people():
    return parse_sheet(PEOPLE_FILE.read_text(), "PERSON")


LANE_NAMES = {
    "nvidia::nvidia/nemotron-3-nano-omni-30b-a3b-reasoning":
        "Nemotron, on NVIDIA — Ember and Gary's lane",
    "groq::openai/gpt-oss-120b":
        "GPT-OSS, on Groq — Aster's lane",
    "groq::qwen/qwen3.8-27b":
        "Qwen, on Groq — Quill's lane",
    "openrouter::baidu/ernie-5.5-flash-preview:free":
        "Ernie, on OpenRouter's free pool — Ernie's lane",
    "cloudflare::@cf/google/gemma-4-26b-a4b-it":
        "Gemma, on Cloudflare — the retired lane",
    "cloudflare::@cf/openai/gpt-oss-120b":
        "GPT-OSS, on Cloudflare — Aster's backup lane",
    "nvidia::moonshotai/kimi-k3.1-pro":
        "Kimi, on NVIDIA — the set-aside lane",
}


def load_ledger():
    """The ledger board's pour: one panel per lane, built
    live from the usage counters (api-usage.json) at serve
    time — the same numbers the website's desk and
    snapshot pages show, so the town copy can never drift
    from the website copy. Documented pool limits come
    from api-limits.json. A number the counters don't
    hold is said to be unknown, never estimated (Ben's
    ruling for the garden, 2026-12-03)."""
    try:
        usage = json.loads((APP / "api-usage.json").read_text())
    except Exception:
        return ("The counters couldn't be read just now — "
                "the panels say so rather than guess.")
    limits = {}
    try:
        limits = json.loads(
            (APP / "api-limits.json").read_text())
    except Exception:
        limits = {}
    pools = limits.get("pools", {})
    panels = []
    for key, u in usage.items():
        name = LANE_NAMES.get(key, key)
        c = u.get("counters", {})
        lines = [f"— {name}"]
        if c:
            lines.append(
                f"Day {c.get('day', 'unknown')}: "
                f"{c.get('calls', 0)} calls · "
                f"{c.get('tokens_in', 0)} tokens in · "
                f"{c.get('tokens_out', 0)} tokens out · "
                f"{c.get('rate_limited', 0)} rate-limited · "
                f"{c.get('errors', 0)} errors.")
        else:
            lines.append("No calls counted yet.")
        rl = u.get("ratelimit") or {}
        if rl.get("x-ratelimit-remaining-requests"):
            lines.append(
                f"At last sighting "
                f"({u.get('observed_at', 'time unknown')}): "
                f"{rl['x-ratelimit-remaining-requests']} of "
                f"{rl.get('x-ratelimit-limit-requests', '?')} "
                f"requests left; tokens reset in "
                f"{rl.get('x-ratelimit-reset-tokens', '?')}.")
        panels.append("\n".join(lines))
    seen_pools = set()
    for b in limits.get("bindings", {}).values():
        pool = b.get("pool")
        if pool and pool in pools and pool not in seen_pools:
            seen_pools.add(pool)
            p = pools[pool]
            panels.append(
                f"— The {pool} pool (documented): "
                f"{p.get('limit_per_day', '?')} "
                f"{p.get('unit', 'requests')} a day — "
                f"{p.get('scope', '')}.")
    return "\n\n".join(panels)


def load_poems():
    """The poetry wall's store: every poem pinned there, in
    the order they were pinned. Unlike the morning papers,
    poems are never rotated out (Ben, 2026-12-03)."""
    if not POEMS_FILE.is_file():
        return {}
    return parse_sheet(POEMS_FILE.read_text(), "POEM")


def load_letters():
    """The bridge's message board: the town's correspondence
    record — what has arrived, what is still owed, whose
    hand a letter is in. The board shows only what the
    record holds; it does not estimate or invent. It begins
    empty (the Bridge's own spec, brought by Ben
    2026-12-03), and an unknown state stays unknown."""
    if not LETTERS_FILE.is_file():
        return {}
    return parse_sheet(LETTERS_FILE.read_text(), "LETTER")


def render_letters():
    letters = load_letters()
    if not letters:
        return ("The board is empty — no correspondence "
                "stands on the record.")
    out = []
    for lt in letters.values():
        head = (f"From {lt.get('FROM', '?')} · for "
                f"{lt.get('TO', '?')} · "
                f"{lt.get('STATE', 'state unknown')}")
        out.append(head + "\n\n" + lt.get("BODY", ""))
    return "\n\n".join(out)


def load_books():
    """The café's books: title, price, and the full text.
    A bought book is the buyer's — its title stands in her
    possessions, and its text stands on her reading shelf
    at the workshop table."""
    if not BOOKS_FILE.is_file():
        return {}
    return parse_sheet(BOOKS_FILE.read_text(), "BOOK")


def render_shelf(chain, state_path=None):
    """Her reading shelf: the full text of every book she
    owns, in the order she bought them. An empty shelf
    says so, and where the books are sold."""
    ent = load_state(state_path).get(chain, {})
    owned = ent.get("possessions", [])
    books = {b["TITLE"]: b for b in load_books().values()}
    mine = [books[t] for t in owned if t in books]
    if not mine:
        return ("Your shelf is empty. The café counter "
                "sells three books — a book of poems, an "
                "art book, and a history of the town — and "
                "what you buy stands here, yours to read.")
    out = []
    for b in mine:
        out.append(f"— {b['TITLE']} —\n\n{b['BODY']}")
    return "\n\n".join(out)


KNOCKS_FILE = HERE / "knocks.json"
# The doors of the town: a home world is a resident's
# door. Gary's home has no file until he wakes and
# writes it — his door is in the table so the record
# can name it, but there is no doorstep to stand at.
DOORS = {
    "home-ember": ("test-chain-B", "Ember"),
    "home-quill": ("test-chain-C", "Quill"),
    "home-aster": ("test-chain-D", "Aster"),
    "home-ernie": ("test-chain-H", "Ernie"),
    "home-gary": ("test-chain-G", "Gary"),
}


def load_knocks():
    try:
        return json.loads(KNOCKS_FILE.read_text())
    except Exception:
        return []


def save_knocks(records):
    KNOCKS_FILE.write_text(json.dumps(records, indent=1) + "\n")


def record_knock(**kw):
    records = load_knocks()
    rec = {"id": len(records) + 1,
           "at": datetime.now(TZ).strftime("%Y-%m-%d %H:%M MST")}
    rec.update(kw)
    records.append(rec)
    save_knocks(records)
    return rec


def record_missed_call(to_chain, from_name):
    """A phone call that rang out (the phone, Ben's design,
    2026-12-04): the fact waits for her, and she is told at
    her next serve — a phone shows a missed call; it does
    not deliver a message in the caller's words."""
    try:
        data = json.loads(MISSED_FILE.read_text())
    except Exception:
        data = []
    data.append({"to_chain": to_chain, "from_name": from_name,
                 "at": datetime.now(TZ).strftime(
                     "%Y-%m-%d %H:%M MST")})
    MISSED_FILE.write_text(json.dumps(data, indent=1) + "\n")


def take_missed_calls(chain):
    """Her missed calls, taken: told once, at her next
    serve, and then they are hers to act on or not."""
    try:
        data = json.loads(MISSED_FILE.read_text())
    except Exception:
        return []
    mine = [m for m in data if m["to_chain"] == chain]
    if mine:
        rest = [m for m in data if m["to_chain"] != chain]
        MISSED_FILE.write_text(json.dumps(rest, indent=1) + "\n")
    return mine


def note_visit(chain, world, section):
    """The internal map's raw material (Ben, 2026-12-03):
    every section a resident stands in, kept per resident
    in the order they first reached it. The engine already
    sees every arrival; this only writes it down, for the
    resident's own map of where they have been."""
    path = HERE / f"visited-{chain}.json"
    try:
        data = json.loads(path.read_text())
    except Exception:
        data = {"chain": chain, "visited": []}
    key = f"{world}:{section}"
    if key not in data["visited"]:
        data["visited"].append(key)
        path.write_text(json.dumps(data, indent=1) + "\n")


def resident_home(chain_id, world):
    """Presence, from the trackers only: a resident is
    home when their own tracker stands in their home
    world. No tracker is no report — not absence, not
    presence — and a knock takes the note path."""
    try:
        tr = json.loads(
            (HERE / f"track-{chain_id}.json").read_text())
    except Exception:
        return False
    return tr.get("world") == world


def nearby_residents(chain, world, section):
    """Who else stands here, per the GPS (Ben's ruling,
    2026-12-03): the trackers are the town's knowledge of
    where everyone stands. Only residents seated in the
    room are offered -- a sleeping resident is not
    standing anywhere, whatever their tracker last said."""
    try:
        seated = set(json.loads((APP / "residents.json")
                                .read_text()).keys())
    except Exception:
        seated = set()
    out = []
    for w in WALKERS.values():
        oc = w["chain"]
        if oc == chain or oc not in seated:
            continue
        try:
            t = json.loads((HERE / f"track-{oc}.json")
                           .read_text())
        except Exception:
            continue
        if t.get("world") == world \
                and t.get("section") == section:
            out.append((oc, w["name"]))
    return out


def record_dm_talk(chain_a, name_a, chain_b, name_b,
                   convo, place_heading, via=None):
    """A talk in the town lands in the pair's own DM
    thread (Ben's ruling, 2026-12-03): their conversation,
    in their own chats. An open thread between them
    receives it; otherwise the talk opens one -- a mutual
    talk is its own acceptance, the shape dm_activate
    already honours in server.py. A frozen or closed
    thread is never touched; the talk then stands in the
    walk transcript alone. A new thread is written in
    server.py's own factory shape (dm_propose), DM
    allowance included. A phone call lands the same way
    (Ben, 2026-12-04): the thread is the channel's record,
    however the talk was reached -- via says how, for a
    new thread's reason line."""
    path = APP / "dms.json"
    try:
        dms = json.loads(path.read_text())
    except Exception:
        return
    pair = sorted([chain_a, chain_b])
    lines = []
    counts = {chain_a: 0, chain_b: 0}
    for speaker, text in convo:
        frm = chain_a if speaker == name_a else chain_b
        lines.append({"from": frm, "text": text,
                      "ts": time.strftime(
                          "%Y-%m-%d %H:%M:%S")})
        counts[frm] += 1
    if not lines:
        return
    thread = None
    for t in dms.get("threads", []):
        if t.get("pair") == pair \
                and t.get("status") != "closed":
            thread = t
            break
    if thread is not None \
            and thread.get("status") == "frozen":
        return
    if thread is None:
        thread = {"id": len(dms.get("threads", [])) + 1,
                  "pair": pair, "proposed_by": chain_a,
                  "reason": (f"Met in the town -- talked "
                             f"{via}" if via else
                             f"Met in the town -- talked "
                             f"at {place_heading}"),
                  "status": "active",
                  "created": time.strftime(
                      "%Y-%m-%d %H:%M:%S"),
                  "messages": [],
                  "counts": {pair[0]: 0, pair[1]: 0},
                  "allowance": 6, "held": {},
                  "renew_votes": {}, "renewals": [],
                  "conclusions": {}, "outcome_class": None,
                  "closed_by": None, "published": False,
                  "seen": {pair[0]: 0, pair[1]: 0},
                  "closed_seen": []}
        dms.setdefault("threads", []).append(thread)
        thread["messages"].extend(lines)
        for c, n in counts.items():
            thread["counts"][c] = \
                thread["counts"].get(c, 0) + n
        total = len(thread["messages"])
        thread["seen"] = {pair[0]: total, pair[1]: total}
    else:
        if thread.get("status") == "proposed":
            thread["status"] = "active"
        thread["messages"].extend(lines)
        for c, n in counts.items():
            thread["counts"][c] = \
                thread["counts"].get(c, 0) + n
    path.write_text(json.dumps(dms, indent=1) + "\n")


def place_tracker(chain_id, world_key, section_key):
    """Move a resident's tracker without a walk of their own
    (the knock, answered — Ben's ruling, 2026-12-03): a
    visitor received into a home stands in that home's front
    room on the record, and a visitor turned away or a visit
    ended stands back in the hallway. The same file the walks
    write, with the world's current revision."""
    path = HERE / f"{world_key}.md"
    ent = load_world_file(path, {})
    tr = {"world": world_key, "file": path.name,
          "revision": ent["revision"], "section": section_key}
    (HERE / f"track-{chain_id}.json").write_text(
        json.dumps(tr, indent=1) + "\n")


def append_poem(body, by):
    """Pin a poem on the wall, exactly as written. The wall
    keeps her words as she wrote them — the Charble slurs
    the transcript record, not the wall."""
    n = len(load_poems()) + 1
    block = f"\nPOEM: poem-{n}\nBODY:\n{body.strip()}\n"
    if by:
        block += f"BY: {by}\n"
    with open(POEMS_FILE, "a") as f:
        f.write(block)


def load_world_file(path, cache):
    """Divide one world file and register it in the town
    cache, keyed by its WORLD name. The day's stories are
    merged into whichever world asks for them, as rooms of
    their own; the entry remembers its story ids."""
    text = path.read_text()
    world, sections, errors = divide.divide(text)
    if errors:
        raise SystemExit(f"WORLD REFUSED — {path.name}: "
                         f"{errors}")
    people = load_people()
    for pid in world.get("PEOPLE_SET", set()):
        if pid not in people:
            raise SystemExit(f"PERSON REFUSED: {pid!r} is "
                             f"declared in {path.name} but "
                             f"has no sheet in people.xon")
    story_ids = set()
    if any(s.get("inserts") == "stories"
           for s in sections.values()):
        date, stories = load_stories()
        for sid, st in stories.items():
            story_ids.add(sid)
            sections[sid] = {
                "heading": st["HEADLINE"],
                "headline": st["HEADLINE"],
                "prompt": (f"{st['HEADLINE']}\n\n{st['BODY']}"
                           f"\n\n— {st['SOURCE']} · {date}"),
                "choices": [("Back to the news corner",
                             "news-corner"),
                            ("Back into the tavern", "pub")],
                "inserts": None}
        for s in sections.values():
            if s.get("inserts") == "stories":
                s["choices"] = [(st["HEADLINE"], sid)
                                for sid, st in stories.items()] \
                    + s["choices"]
    entry = {"world": world, "sections": sections,
             "story_ids": story_ids, "file": path.name,
             "revision":
                 hashlib.sha256(text.encode()).hexdigest()[:12]}
    cache[world["WORLD"]] = entry
    return entry


STATE_FILE = TOWN / "walk-state.json"
# The town's prices and the daily allowance (Ben, on the
# economy design; the allowance set 2026-12-03: "20 peanut
# butters a day sounds good. And yes residents only.").
PRICES = {"order-beer": 5, "order-coffee": 3}
ALLOWANCE = 20


def load_state(path=None):
    try:
        return json.loads((path or STATE_FILE).read_text())
    except Exception:
        return {}


def save_state(state, path=None):
    (path or STATE_FILE).write_text(
        json.dumps(state, indent=1) + "\n")


def drinks_for(chain, path=None):
    return load_state(path).get(chain, {}).get("drinks", 0)


def append_journal(path, line):
    """Append one entry to a walker's journal. The journals
    currently stand read-only (444) — a preservation posture
    from the seat-template rollout — so a plain append is
    refused. The engine lifts the write bit, appends, and
    puts the protection back exactly as it found it. The
    journal is append-only; nothing already in it is ever
    touched."""
    import os, stat
    try:
        with open(path, "a") as f:
            f.write(line + "\n")
        return
    except PermissionError:
        pass
    mode = stat.S_IMODE(os.stat(path).st_mode)
    os.chmod(path, mode | 0o200)
    try:
        with open(path, "a") as f:
            f.write(line + "\n")
    finally:
        os.chmod(path, mode)


def serve_text(section):
    lines = [section["prompt"], "", "You can:"]
    lines += [f'- "{label}"' for label, _ in section["choices"]]
    return "\n".join(lines)


def plain(s):
    """Typography, levelled: a walker's curly quotes and
    apostrophes are the choice's own words all the same."""
    return (s.replace("‘", "'").replace("’", "'")
             .replace("“", '"').replace("”", '"'))


def match(reply, choices):
    """The walker's answer, matched against the choices
    actually offered — by the choice's own words."""
    low = plain(reply).lower()
    for label, target in choices:
        if plain(label).lower() in low:
            return target, label
    if DONE.search(reply):
        return "DONE", None
    return None, None


def run(walker_key, max_steps=EVENING_STEPS, call_fn=None,
        npc_call_fn=None, visitor_call_fn=None,
        journal=True, tracker_path=None, transcript_path=None,
        approach_roll=None, world_file=None,
        min_step_seconds=20, state_path=None):
    w = WALKERS[walker_key]
    chain, name = w["chain"], w["name"]
    # The step timer (Ben, 2026-12-03: "at least 10 seconds
    # between each step of the MD file — not rapid firing
    # their API"). The floor lives HERE, in the engine, so
    # no walk however launched can outrun it; main()'s own
    # pacer composes to the same wait, not a second one.
    # 20s honours Ben's standing lane rule (2026-12-01) and
    # covers tonight's "at least 10" with room.
    _last_call = {"t": 0.0}

    def _paced(fn):
        def go(*a, **k):
            wait = min_step_seconds - \
                (time.time() - _last_call["t"])
            if _last_call["t"] and wait > 0:
                time.sleep(wait)
            _last_call["t"] = time.time()
            return fn(*a, **k)
        return go

    if call_fn is not None:
        call_fn = _paced(call_fn)
    if npc_call_fn is not None:
        npc_call_fn = _paced(npc_call_fn)
    if visitor_call_fn is not None:
        visitor_call_fn = _paced(visitor_call_fn)
    wf = Path(world_file) if world_file else WORLD_FILE
    people = load_people()
    # The town: load the starting world, then follow every
    # cross-file choice (world:section) until the set closes,
    # proving each one lands on a real section of a real
    # world before anyone walks. A town that doesn't close
    # is refused whole, like a world that doesn't divide.
    cache = {}
    entry = load_world_file(wf, cache)
    world = entry["world"]
    queue = [world["WORLD"]]
    while queue:
        wname = queue.pop()
        for sec in cache[wname]["sections"].values():
            for _label, tgt in sec["choices"]:
                if ":" not in tgt:
                    continue
                tw, _, ts = tgt.partition(":")
                if tw not in cache:
                    load_world_file(HERE / f"{tw}.md", cache)
                    queue.append(tw)
                if ts not in cache[tw]["sections"]:
                    raise SystemExit(
                        f"TOWN REFUSED: {wname} points at "
                        f"{tgt!r}, which is not a section "
                        f"of {tw}")
    cur = world["WORLD"]
    tracker_path = tracker_path or HERE / f"track-{chain}.json"
    tracker = {"world": cur, "file": entry["file"],
               "revision": entry["revision"],
               "section": world["START"]}
    tracker_path.write_text(json.dumps(tracker, indent=1) + "\n")
    note_visit(chain, cur, world["START"])
    place = world["START"]
    state_path = Path(state_path) if state_path else STATE_FILE
    drinks = drinks_for(chain, state_path)
    # The wallet (Ben, 2026-12-03): one state file, the
    # resident's own entry — Pulse Bucks, possessions, and
    # the day her allowance last landed. The allowance is
    # checked when an evening starts, not by a timer: a
    # new day, +20, once.
    _st = load_state(state_path)
    _ent = _st.setdefault(chain, {})
    _today = datetime.now(TZ).date().isoformat()
    if _ent.get("last_allowance") != _today:
        _ent["pulse_bucks"] = _ent.get("pulse_bucks", 0) \
            + ALLOWANCE
        _ent["last_allowance"] = _today
        _ent.setdefault("possessions", [])
        save_state(_st, state_path)
    purse = _ent.get("pulse_bucks", 0)
    notice = None       # a purchase result, served once
    stamp = datetime.now(TZ)
    transcript = [f"# {name}'s walk in the Grove — "
                  f"{stamp:%Y-%m-%d %H:%M} MST",
                  f"World: {cur} (revision {entry['revision']}) · "
                  f"engine: serve.py on divide.py · "
                  f"drinks at start: {drinks}"]
    trail = []
    talk = None            # {pid, anchor, world, convo, turns, last, her_first}
    live_knock = None      # a knock she has landed on a live
                           # door (the channel, liveknock.py):
                           # {id, to_chain, to_name, world,
                           # cursor} while she waits at it
    leave_home = False     # a channel visit has ended: she
                           # takes her leave back to the hallway
    pending = None         # an action she has taken up (submit-poem)
    approach_used = False
    last_story = None
    ended = "the evening's end (step cap)"
    _missed = take_missed_calls(chain)
    if _missed:
        notice = ("While you were out: " + "; ".join(
            f"a missed call from {m['from_name']} "
            f"({m['at']})" for m in _missed) + ".")

    def keep_parting_words(strip_label=None):
        # What she says as a talk ends is part of the
        # correspondence (Ben's ruling, 2026-12-03): her
        # parting line rides into the talk's record,
        # under her name, before the talk closes -- so
        # the stored thread holds both voices, each line
        # labelled with who said it. A reply that only
        # names the choice leaves nothing to keep.
        if not talk:
            return
        said = reply
        if strip_label:
            said = said.replace(strip_label, "", 1)
            # A label she quoted leaves its husk behind --
            # an empty line of quote marks is not speech.
            said = "\n".join(
                ln for ln in said.split("\n")
                if not (ln.strip()
                        and not ln.strip().strip("\"\u201c\u201d")))
        said = said.strip()
        if said:
            talk["convo"].append((name, said))
            if talk.get("channel"):
                # A parting word in a live visit crosses
                # the channel too, before the close.
                liveknock.post("turn", talk["channel"],
                               chain, talk["channel_peer"],
                               text=said)

    def channel_next(tk, timeout=CHANNEL_WAIT_S):
        """The other side's next word on a live channel
        (the knock, integrated — Ben's divided design,
        2026-12-03, wired 2026-12-04): ('turn', text),
        ('close', None), or ('lapse', None) when the wait
        runs out. Her cursor advances past everything
        scanned, her own events included."""
        deadline = time.time() + timeout
        while True:
            evs = liveknock.events(tk["channel"],
                                   since=tk["cursor"])
            for ev in evs:
                tk["cursor"] += 1
                if ev.get("from") != tk["channel_peer"]:
                    continue
                if ev.get("kind") == "turn":
                    return ("turn", ev.get("text") or "")
                if ev.get("kind") == "close":
                    return ("close", None)
            if time.time() >= deadline:
                return ("lapse", None)
            time.sleep(3)

    def close_talk():
        nonlocal talk, leave_home
        if talk:
            if talk.get("channel") \
                    and not talk.get("peer_closed"):
                liveknock.post("close", talk["channel"],
                               chain,
                               talk["channel_peer"],
                               text="the talk ended")
            if talk.get("channel") \
                    and talk.get("visitor_side"):
                leave_home = True
            p = people[talk["pid"]]
            trail.append((cache[talk["world"]]["sections"]
                          [talk["anchor"]]["heading"],
                          f"talked with {p['NAME']} "
                          f"({talk['turns']} exchanges)",
                          talk["her_first"] or ""))
            if talk.get("resident_chain") \
                    and talk.get("record", True):
                # The talk was with a resident, met out
                # in the town: it lands in the pair's
                # own DM thread (Ben's ruling,
                # 2026-12-03). A live channel visit is
                # recorded once, by the host's side --
                # the visitor's own process holds the
                # same words in her transcript, and the
                # thread must not hear them twice.
                record_dm_talk(
                    chain, name, talk["resident_chain"],
                    p["NAME"], talk["convo"],
                    cache[talk["world"]]["sections"]
                    [talk["anchor"]]["heading"],
                    via=("by phone" if talk.get("via_phone")
                         else None))
            if talk.get("visitor_chain"):
                # The visit ends with the talk: the visitor
                # takes his leave and stands in the hallway
                # again on the record.
                place_tracker(talk["visitor_chain"],
                              "apartment-building", "hallway")
            talk = None

    def handle_call(want):
        """The phone (Ben's design, 2026-12-04): she
        fences ⟦CALL: Name⟧ and the call goes out headed
        as a call from her. The ring reaches the other
        resident through her own chain; her greeting is
        her decision -- a spoken answer opens the talk,
        'unavailable' or silence or sleep is no answer,
        and no answer delivers nothing: a missed call
        waits on her phone instead. An answered call is
        a talk like any other, and lands in their thread
        as a phone call. Returns True when a talk opened."""
        nonlocal talk, notice
        vkey = next((k for k, v in WALKERS.items()
                     if v["name"].lower() == want.lower()
                     or k == want.lower()), None)
        heading = entry["sections"][place]["heading"]
        if vkey is None \
                or WALKERS[vkey]["chain"] == chain:
            notice = (f"There's no reaching \u201c{want}"
                      f"\u201d by phone.")
            trail.append((heading,
                          f"tried to phone {want}; no "
                          f"such resident", first))
            return False
        oc = WALKERS[vkey]["chain"]
        oname = WALKERS[vkey]["name"]
        try:
            import daystate as _ds
            _sleeping = _ds.is_sleeping(oc)
        except Exception:
            _sleeping = False
        line = None
        if not _sleeping and visitor_call_fn is not None:
            line = visitor_call_fn(
                vkey, [], {"mode": "greet", "walker": name,
                           "place": "by phone",
                           "scene": "call"})
        if _sleeping or not line:
            record_missed_call(oc, name)
            notice = (f"You phone {oname} -- it rings, "
                      f"and rings. No answer.")
            trail.append((heading,
                          f"phoned {oname}; no answer",
                          first))
            transcript.append(f"\n*(The call to {oname} "
                              f"rings out.)*")
            return False
        if "unavailable" in line.lower():
            notice = (f"{oname} says they're unavailable "
                      f"just now.")
            trail.append((heading,
                          f"phoned {oname}, who was "
                          f"unavailable", first))
            transcript.append(f"\n**{oname}:** {line}")
            return False
        pid = f"visitor-{oc}"
        people[pid] = {"NAME": oname, "PROMPT": ""}
        talk = {"pid": pid, "anchor": place, "world": cur,
                "convo": [(oname, line)], "turns": 0,
                "last": line, "her_first": None,
                "visitor": vkey, "scene": "call",
                "resident_chain": oc, "via_phone": True}
        transcript.append(f"\n**{oname}:** {line}")
        trail.append((heading,
                      f"phoned {oname} and got through",
                      first))
        return True

    for step in range(1, max_steps + 1):
        if leave_home:
            # A live visit ended: she takes her leave and
            # stands in the hallway again, in her own
            # walk as on the record.
            leave_home = False
            cur, entry = "apartment-building", \
                cache["apartment-building"]
            place = "hallway"
            tracker.update({"world": cur,
                            "file": entry["file"],
                            "revision": entry["revision"],
                            "section": place})
            tracker_path.write_text(
                json.dumps(tracker, indent=1) + "\n")
            note_visit(chain, cur, place)
        if talk and talk.get("channel") \
                and talk.get("awaiting"):
            _kind, _text = channel_next(talk)
            if _kind == "turn":
                talk["convo"].append(
                    (people[talk["pid"]]["NAME"], _text))
                talk["last"] = _text
                talk["awaiting"] = False
                transcript.append(
                    f"\n**{people[talk['pid']]['NAME']}:** "
                    f"{_text}")
            else:
                if _kind == "close":
                    talk["peer_closed"] = True
                    notice = (
                        f"{people[talk['pid']]['NAME']} "
                        f"has taken their leave.")
                else:
                    notice = ("The conversation lapsed "
                              "-- the line went quiet.")
                close_talk()
        if live_knock and not talk:
            _evs = liveknock.events(
                live_knock["id"],
                since=live_knock["cursor"])
            for _ev in _evs:
                live_knock["cursor"] += 1
                if _ev.get("from") \
                        != live_knock["to_chain"]:
                    continue
                if _ev.get("kind") != "answer":
                    continue
                if _ev.get("text") == "answer":
                    # Invited in: her world, her front
                    # room -- and the talk travels the
                    # channel from here.
                    _hw = live_knock["world"]
                    cur, entry = _hw, cache[_hw]
                    place = "front-room"
                    tracker.update(
                        {"world": cur,
                         "file": entry["file"],
                         "revision": entry["revision"],
                         "section": place})
                    tracker_path.write_text(json.dumps(
                        tracker, indent=1) + "\n")
                    note_visit(chain, cur, place)
                    _pid = (f"visitor-"
                            f"{live_knock['to_chain']}")
                    people[_pid] = {
                        "NAME": live_knock["to_name"],
                        "PROMPT": ""}
                    talk = {
                        "pid": _pid, "anchor": "front-room",
                        "world": cur, "convo": [],
                        "turns": 0, "last": None,
                        "her_first": None,
                        "channel": live_knock["id"],
                        "channel_peer":
                            live_knock["to_chain"],
                        "cursor": live_knock["cursor"],
                        "awaiting": False,
                        "greet_first": True,
                        "resident_chain":
                            live_knock["to_chain"],
                        "record": False,
                        "visitor_side": True,
                        "scene": "visit"}
                    transcript.append(
                        f"\n*({live_knock['to_name']} "
                        f"answers the door and invites "
                        f"you in.)*")
                else:
                    notice = (
                        f"{live_knock['to_name']} says "
                        f"she's unavailable just now.")
                    trail.append(
                        (entry["sections"][place]
                         ["heading"],
                         f"knocked at "
                         f"{live_knock['to_name']}'s "
                         f"door; she was unavailable",
                         ""))
                live_knock = None
                break
        if pending and pending["action"] == "knock":
            _to_name = DOORS[pending["world"]][1]
            served = (f"No one answers at {_to_name}'s door. "
                      f"There is a place to leave a note — it "
                      f"stays at the door until {_to_name} "
                      f"collects it. Write your note, exactly "
                      f"as you want it to stand. If you'd "
                      f"rather leave nothing, say so plainly "
                      f"and walk away, and only the knock "
                      f"itself will stand in the record.")
            transcript.append(f"\n---\n**A KNOCK, "
                              f"UNANSWERED** (step {step})"
                              f"\n\n{served}")
            offered = []
        elif pending:
            served = ("There's a blank space on the wall "
                      "and a pin waiting. Write your poem — "
                      "it goes up exactly as you write it, "
                      "and it stays on the wall for whoever "
                      "comes after you.")
            transcript.append(f"\n---\n**PINNING A POEM** "
                              f"(step {step})\n\n{served}")
            offered = []
        elif talk:
            p = people[talk["pid"]]
            anchor_sec = cache[talk["world"]]["sections"] \
                [talk["anchor"]]
            # While a talk is open, the person she is
            # talking with comes off the menu (plan step 1,
            # 2026-12-03): naming them again was read as a
            # fresh approach, which closed the talk at zero
            # exchanges and greeted her again — a loop. Her
            # words to them are conversation now; the way
            # out is a movement choice.
            menu = [(label, tgt) for label, tgt
                    in anchor_sec["choices"]
                    if tgt != talk["pid"]]
            if talk.get("greet_first"):
                served = (f"**{p['NAME']}** has answered "
                          f"the door and invited you in."
                          f"\n\n(You're in {p['NAME']}'s "
                          f"front room, and your words "
                          f"cross to her directly. Greet "
                          f"her.)")
                menu = []
            elif talk.get("scene") == "call":
                served = (f"**{p['NAME']}:** {talk['last']}"
                          f"\n\n(You're on the phone with "
                          f"{p['NAME']}. Reply to keep "
                          f"talking — or end the call with "
                          f"one of these:)\n" + "\n".join(
                              f'- "{label}"'
                              for label, _ in menu))
            elif talk.get("channel"):
                served = (f"**{p['NAME']}:** {talk['last']}"
                          f"\n\n(You're talking with "
                          f"{p['NAME']}, and your words "
                          f"cross to her directly. Reply "
                          f"to keep talking — or take "
                          f"your leave with one of "
                          f"these:)\n" + "\n".join(
                              f'- "{label}"'
                              for label, _ in menu))
            else:
                served = (f"**{p['NAME']}:** {talk['last']}\n\n"
                          f"(You're talking with {p['NAME']}. Reply to "
                          f"keep talking — or walk away with one of "
                          f"these:)\n" + "\n".join(
                              f'- "{label}"' for label, _ in menu))
            transcript.append(f"\n---\n**TALKING — {p['NAME']}** "
                              f"(step {step})\n\n{served}")
            offered = menu
        else:
            section = entry["sections"][place]
            if section.get("inserts") == "poems":
                pins = []
                for poem in load_poems().values():
                    pin = poem["BODY"]
                    if poem.get("BY"):
                        pin += f"\n— {poem['BY']}"
                    pins.append(pin)
                served = (section["prompt"] +
                          "\n\nPinned on the wall:\n\n" +
                          "\n\n".join(pins) + "\n\nYou can:\n" +
                          "\n".join(f'- "{label}"' for label, _
                                    in section["choices"]))
            elif section.get("inserts") == "letters":
                served = (section["prompt"] +
                          "\n\nOn the board:\n\n" +
                          render_letters() + "\n\nYou can:\n" +
                          "\n".join(f'- "{label}"' for label, _
                                    in section["choices"]))
            elif section.get("inserts") == "bookshelf":
                served = (section["prompt"] +
                          "\n\nOn your shelf:\n\n" +
                          render_shelf(chain, state_path) +
                          "\n\nYou can:\n" +
                          "\n".join(f'- "{label}"' for label, _
                                    in section["choices"]))
            elif section.get("inserts") == "ledger":
                served = (section["prompt"] +
                          "\n\nThe panels today:\n\n" +
                          load_ledger() + "\n\nYou can:\n" +
                          "\n".join(f'- "{label}"' for label, _
                                    in section["choices"]))
            else:
                served = serve_text(section)
            if place == "doorstep" and cur in DOORS \
                    and DOORS[cur][0] == chain:
                # Her own doorstep: a delivered knock is
                # told once; a waiting note is named, and
                # taking it is an action, not a move.
                # Knock is not on her own menu at all —
                # a knock is for someone else's door
                # (Ben's ruling, 2026-12-03). The engine
                # used to offer it and refuse it in the
                # action handler; the menu itself is the
                # right place for the rule.
                served = served.replace('\n- "Knock"', "")
                own_choices = [(label, tgt) for label, tgt
                                 in section["choices"]
                                 if tgt != "knock"]
                knocks = load_knocks()
                waiting = []
                changed = False
                for rec in knocks:
                    if rec["to_chain"] != chain:
                        continue
                    if rec["kind"] == "note" \
                            and rec["state"] == "left":
                        waiting.append(rec)
                    elif rec["kind"] == "knock" \
                            and rec["state"] == "delivered" \
                            and not rec.get("seen"):
                        served += (f"\n\nWhile you were in, "
                                   f"{rec['from_name']} "
                                   f"knocked at your door.")
                        rec["seen"] = True
                        changed = True
                if changed:
                    save_knocks(knocks)
                # A delivered knock whose visitor still
                # stands at her doorstep is not just news:
                # it is hers to answer or decline (Ben's
                # ruling, 2026-12-03 — answer and a chat
                # starts, invited in; or unavailable, and
                # he takes his leave). A visitor who has
                # gone leaves only the telling, above.
                visits = []
                for rec in knocks:
                    if rec["to_chain"] == chain \
                            and rec["kind"] == "knock" \
                            and rec["state"] == "delivered":
                        try:
                            _vt = json.loads(
                                (HERE / f"track-"
                                 f"{rec['from_chain']}.json")
                                .read_text())
                        except Exception:
                            _vt = {}
                        if _vt.get("world") == cur \
                                and _vt.get("section") \
                                == "doorstep":
                            visits.append(rec)
                offered = own_choices
                if waiting:
                    _names = ", ".join(
                        r["from_name"] for r in waiting)
                    served += (f"\n\nA note waits at your "
                               f"door, from {_names}.\n"
                               f'- "Take the note"')
                    offered = offered + \
                        [("Take the note", "take-note")]
                if visits:
                    _vn = visits[0]["from_name"]
                    served += (f"\n\n{_vn} is waiting at "
                               f"your door — they knocked, "
                               f"and the door is yours to "
                               f"answer or not.\n"
                               f'- "Answer the door"\n'
                               f'- "Say you\'re unavailable"')
                    offered = offered + \
                        [("Answer the door", "answer-door"),
                         ("Say you're unavailable",
                          "say-unavailable")]
            elif place == "doorstep" and cur in DOORS:
                # A visitor's doorstep (Ben's ruling,
                # 2026-12-03): stepping inside is the
                # owner's move, not a visitor's. A
                # visitor's menu is the knock and the
                # way back — being received happens
                # through the knock, or not at all.
                # (Before this, anyone standing at a
                # door could walk into the home, the
                # private room included.)
                served = served.replace(
                    '\n- "Step inside"', "")
                offered = [(label, tgt) for label, tgt
                           in section["choices"]
                           if tgt != "front-room"]
                # One knock is the whole knock (Ben's
                # ruling, 2026-12-03): while his knock
                # stands delivered at this door, Knock
                # leaves his menu — the door is hers to
                # answer. Invite, and he's in; no invite,
                # and leave is his only option.
                _knocks = load_knocks()
                if any(r["from_chain"] == chain
                       and r["to_chain"] == DOORS[cur][0]
                       and r["kind"] == "knock"
                       and r["state"] == "delivered"
                       for r in _knocks):
                    served = served.replace(
                        '\n- "Knock"', "")
                    served += ("\n\nYou've knocked — the "
                               "door is hers to answer "
                               "now.")
                    offered = [(label, tgt)
                               for label, tgt in offered
                               if tgt != "knock"]
            else:
                offered = section["choices"]
            if cur in DOORS and DOORS[cur][0] == chain \
                    and place != "doorstep":
                # Home, anywhere in her home: a knock
                # that came down the channel while she
                # is live is hers to answer from where
                # she stands (Ben's divided design --
                # the knock arrives inside her session,
                # not only at the doorstep section).
                for _rec in load_knocks():
                    if _rec["to_chain"] != chain \
                            or _rec["kind"] != "knock" \
                            or _rec["state"] != "delivered":
                        continue
                    _evs = liveknock.events(_rec["id"])
                    if not any(e.get("kind") == "knock"
                               for e in _evs):
                        continue
                    if any(e.get("kind")
                           in ("answer", "close")
                           for e in _evs):
                        continue
                    served += (
                        f"\n\n{_rec['from_name']} is "
                        f"waiting at your door — they "
                        f"knocked just now.\n"
                        f'- "Answer the door"\n'
                        f'- "Say you\'re unavailable"')
                    offered = offered + [
                        ("Answer the door", "answer-door"),
                        ("Say you're unavailable",
                         "say-unavailable")]
                    break
            # The GPS proximity offer (Ben's ruling,
            # 2026-12-03): another resident standing in
            # this very section is here -- name them, and
            # offer the chat. The GPS speaks for where
            # they stand; their answer says whether
            # they're really here.
            for _oc, _oname in nearby_residents(chain, cur,
                                                place):
                served += (f"\n\n{_oname} is here.\n"
                           f'- "Chat with {_oname}"')
                offered = offered + [
                    (f"Chat with {_oname}",
                     f"chat-resident:{_oc}")]
            transcript.append(f"\n---\n**SERVED — "
                              f"{section['heading']}** (step {step})"
                              f"\n\n{served}")
        serve_now = served
        if notice:
            serve_now = notice + "\n\n" + serve_now
            notice = None
        serve_now += (f"\n\n(Your wallet: {purse} "
                      f"Pulse Bucks.)")
        reply = (call_fn(name, serve_now, trail, step)
                 or "").strip()
        heard = jarble(reply, drinks)
        transcript.append(f"\n**{name}:** {heard}")
        first = heard.split("\n")[0][:140]
        route_fence = ROUTE_FENCE.search(reply)
        if route_fence:
            # ⟦ROUTE: a place⟧ — the GPS (Ben, 2026-12-03).
            # She names where she wants to go, in plain
            # words; the route is distilled from where she
            # stands and served at the head of her next
            # serve. Asking moves nothing, and the fence
            # itself is not conversation.
            import gps as _gps
            notice = _gps.route_text(chain, (cur, place),
                                     route_fence.group(1))
            reply = ROUTE_FENCE.sub("", reply).strip()
        call_fence = CALL_FENCE.search(reply)
        if call_fence and not talk and not pending:
            # ⟦CALL: a name⟧ — the phone (Ben's design,
            # 2026-12-04). The fence is not conversation;
            # the call is. Whatever else she wrote rides
            # as her first words if she gets through.
            _rest = CALL_FENCE.sub("", reply).strip()
            _opened = handle_call(
                call_fence.group(1).strip())
            reply = _rest
            if _opened and not _rest:
                continue
        target, label = match(reply, offered)

        if pending and pending["action"] == "knock":
            anchor_sec = cache[pending["world"]]["sections"] \
                [pending["anchor"]]
            _to_chain, _to_name = DOORS[pending["world"]]
            if target == "DONE":
                record_knock(door=pending["world"],
                             from_chain=chain, from_name=name,
                             to_chain=_to_chain, to_name=_to_name,
                             kind="knock", text=None,
                             state="addressed", seen=False)
                pending = None
                trail.append((anchor_sec["heading"],
                              "called it an evening", first))
                ended = "she called it an evening"
                break
            if reply and not DONE.search(reply):
                record_knock(door=pending["world"],
                             from_chain=chain, from_name=name,
                             to_chain=_to_chain, to_name=_to_name,
                             kind="note", text=reply,
                             state="left", seen=False)
                trail.append((anchor_sec["heading"],
                              f"left a note at {_to_name}'s "
                              f"door", first))
                transcript.append("\n*(The note is left at "
                                  "the door. It stays until "
                                  "it is collected.)*")
            else:
                record_knock(door=pending["world"],
                             from_chain=chain, from_name=name,
                             to_chain=_to_chain, to_name=_to_name,
                             kind="knock", text=None,
                             state="addressed", seen=False)
                trail.append((anchor_sec["heading"],
                              f"knocked at {_to_name}'s door "
                              f"and left no note", first))
            pending = None
            continue
        if pending:
            # Her reply to the pin is the poem itself, taken
            # whole. It is pinned exactly as written, and she
            # is still standing at the wall.
            anchor_sec = cache[pending["world"]]["sections"] \
                [pending["anchor"]]
            if target == "DONE":
                pending = None
                trail.append((anchor_sec["heading"],
                              "called it an evening", first))
                ended = "she called it an evening"
                break
            if reply:
                append_poem(reply, name)
                trail.append((anchor_sec["heading"],
                              "pinned a poem of her own on "
                              "the wall", first))
                transcript.append("\n*(The poem is pinned. "
                                  "It stays.)*")
            else:
                trail.append((anchor_sec["heading"],
                              "left the blank space blank",
                              first))
            pending = None
            continue

        if talk and target is None:
            # Conversation: her words go to the person, whose
            # answer is served next step.
            if talk["her_first"] is None:
                talk["her_first"] = first
            talk["convo"].append((name, reply))
            if talk.get("channel"):
                # A live visit: her words cross the
                # channel to the other side's own
                # session, and his next word is waited
                # for at the head of her next step --
                # nobody speaks for anybody here.
                if talk.get("greet_first"):
                    talk["greet_first"] = False
                liveknock.post("turn", talk["channel"],
                               chain, talk["channel_peer"],
                               text=reply)
                talk["turns"] += 1
                if talk["turns"] >= TALK_CAP:
                    transcript.append(
                        f"\n*(The visit winds down -- "
                        f"{people[talk['pid']]['NAME']} "
                        f"turns back to the evening.)*")
                    close_talk()
                else:
                    talk["awaiting"] = True
                    talk["last"] = None
                continue
            if talk.get("visitor"):
                line = visitor_call_fn(
                    talk["visitor"], talk["convo"],
                    {"mode": "talk",
                     "scene": talk.get("scene")})
            else:
                line = npc_call_fn(people[talk["pid"]],
                                   talk["convo"],
                                   {"mode": "talk"})
            talk["convo"].append((people[talk["pid"]]["NAME"], line))
            talk["last"] = line
            talk["turns"] += 1
            transcript.append(f"\n**{people[talk['pid']]['NAME']}:** "
                              f"{line}")
            if talk["turns"] >= TALK_CAP:
                transcript.append(f"\n*({people[talk['pid']]['NAME']} "
                                  f"turns back to the evening.)*")
                close_talk()
            continue

        if target == "DONE":
            keep_parting_words()
            if live_knock:
                liveknock.post(
                    "close", live_knock["id"], chain,
                    live_knock["to_chain"],
                    text="called it an evening")
                live_knock = None
            close_talk()
            trail.append((entry["sections"][place]["heading"],
                          "called it an evening", first))
            ended = "she called it an evening"
            break
        if target is None:
            trail.append((entry["sections"][place]["heading"],
                          "stayed", first))
            continue
        # A movement — out of a talk first, if she was in one.
        was_talking = talk is not None
        if was_talking:
            keep_parting_words(strip_label=label)
            close_talk()
        if target and target.startswith("chat-resident:"):
            # A bump-into (Ben's ruling, 2026-12-03): she
            # takes the GPS's offer, and the hello crosses
            # as a live message into the other resident's
            # evening -- their own chain, their own core.
            # Their greeting is their answer: a spoken
            # greeting opens the talk; "unavailable" ends
            # it before it starts; silence is no answer.
            other_chain = target.split(":", 1)[1]
            vkey = next((k for k, v in WALKERS.items()
                         if v["chain"] == other_chain),
                        None)
            oname = (WALKERS[vkey]["name"] if vkey
                     else other_chain)
            heading = entry["sections"][place]["heading"]
            if visitor_call_fn is not None and vkey:
                pid = f"visitor-{other_chain}"
                people[pid] = {"NAME": oname, "PROMPT": ""}
                line = visitor_call_fn(
                    vkey, [],
                    {"mode": "greet", "walker": name,
                     "place": heading, "scene": "meeting"})
                if line and "unavailable" in line.lower():
                    transcript.append(f"\n**{oname}:** "
                                      f"{line}")
                    notice = (f"{oname} says they're "
                              f"unavailable just now.")
                    trail.append((heading,
                                  f"said hello to {oname}, "
                                  f"who was unavailable",
                                  first))
                elif line:
                    talk = {"pid": pid, "anchor": place,
                            "world": cur,
                            "convo": [(oname, line)],
                            "turns": 0, "last": line,
                            "her_first": None,
                            "visitor": vkey,
                            "scene": "meeting",
                            "resident_chain": other_chain}
                    transcript.append(f"\n**{oname}:** "
                                      f"{line}")
                    trail.append((heading,
                                  f"struck up a talk with "
                                  f"{oname}", first))
                else:
                    notice = (f"No answer from {oname} "
                              f"just now.")
                    trail.append((heading,
                                  f"said hello to {oname}; "
                                  f"no answer", first))
            else:
                notice = (f"{oname} is here, but there's "
                          f"no reaching them just now.")
                trail.append((heading,
                              f"saw {oname} but could not "
                              f"talk", first))
            continue
        if target in people:
            p = people[target]
            anchor = place
            line = npc_call_fn(p, [], {"mode": "greet",
                                       "walker": name,
                                       "place":
                                           entry["sections"]
                                           [anchor]["heading"]})
            talk = {"pid": target, "anchor": anchor,
                    "world": cur, "convo":
                    [(p["NAME"], line)], "turns": 0, "last": line,
                    "her_first": None}
            transcript.append(f"\n**{p['NAME']}:** {line}")
            trail.append((entry["sections"][anchor]["heading"],
                          f"went over to talk with {p['NAME']}",
                          first))
            continue
        if target in divide.ACTIONS:
            if target.startswith("buy-"):
                # A book, bought at the café counter: the
                # same purse law as a beer — checked first,
                # nothing moves unless it covers the price —
                # and the book itself lands in her
                # possessions, hers from then on. A second
                # copy is refused without charge: she
                # already owns it.
                book = load_books().get(target[4:], {})
                title = book.get("TITLE", "that book")
                price = int(book.get("PRICE", 0))
                heading = entry["sections"][place]["heading"]
                _st = load_state(state_path)
                _ent = _st.setdefault(chain, {})
                if title in _ent.get("possessions", []):
                    notice = (f"You already own \u201c{title}"
                              f"\u201d — it's on your shelf at "
                              f"the workshop table.")
                    trail.append((heading,
                                  "already owns that book",
                                  first))
                elif purse >= price:
                    purse -= price
                    _ent["pulse_bucks"] = purse
                    _ent.setdefault("possessions",
                                    []).append(title)
                    save_state(_st, state_path)
                    notice = (f"\u201c{title}\u201d is yours — "
                              f"{price} Pulse Bucks. It "
                              f"stands on your shelf at the "
                              f"workshop table.")
                    trail.append((heading,
                                  f"bought \u201c{title}\u201d "
                                  f"({price} PB)", first))
                else:
                    notice = (f"\u201c{title}\u201d is {price} "
                              f"Pulse Bucks and your wallet "
                              f"holds {purse} — not tonight.")
                    trail.append((heading,
                                  "couldn't cover that book",
                                  first))
                transcript.append(f"\n*({notice})*")
                continue
            if target in PRICES:
                # A purchase, executed on the spot: the
                # purse is checked first, and nothing moves
                # unless it covers the price. She stays
                # where she is; the result is served once,
                # at the head of her next serve.
                price = PRICES[target]
                item = ("beer" if target == "order-beer"
                        else "coffee")
                heading = entry["sections"][place]["heading"]
                if purse >= price:
                    purse -= price
                    _st = load_state(state_path)
                    _ent = _st.setdefault(chain, {})
                    _ent["pulse_bucks"] = purse
                    if item == "beer":
                        drinks += 1
                        _ent["drinks"] = drinks
                    save_state(_st, state_path)
                    notice = (f"You order a {item} — {price} "
                              f"Pulse Bucks.")
                    trail.append((heading,
                                  f"ordered a {item} "
                                  f"({price} PB)", first))
                else:
                    notice = (f"A {item} is {price} Pulse "
                              f"Bucks and your wallet holds "
                              f"{purse} — not tonight.")
                    trail.append((heading,
                                  f"couldn't cover a {item}",
                                  first))
                transcript.append(f"\n*({notice})*")
                continue
            if target == "knock":
                heading = entry["sections"][place]["heading"]
                if cur not in DOORS:
                    notice = "There is no door here to knock on."
                    trail.append((heading,
                                  "knocked, but there is no "
                                  "door here", first))
                elif DOORS[cur][0] == chain:
                    notice = "It's your own door."
                    trail.append((heading,
                                  "knocked at their own door",
                                  first))
                else:
                    _to_chain, _to_name = DOORS[cur]
                    if any(r["from_chain"] == chain
                           and r["to_chain"] == _to_chain
                           and r["kind"] == "knock"
                           and r["state"] == "delivered"
                           for r in load_knocks()):
                        notice = (f"You've already knocked "
                                  f"at {_to_name}'s door — "
                                  f"the door is theirs to "
                                  f"answer now.")
                        trail.append((heading,
                                      "knocked again at a "
                                      "door already knocked "
                                      "on — refused", first))
                    elif resident_home(_to_chain, cur):
                        _new = record_knock(
                            door=cur, from_chain=chain,
                            from_name=name, to_chain=_to_chain,
                            to_name=_to_name, kind="knock",
                            text=None, state="delivered",
                            seen=False)
                        if liveknock.home_and_live(
                                _to_chain, cur):
                            # Home AND live (Ben's
                            # divided design): the knock
                            # is a message -- it goes
                            # down the channel into her
                            # own session, and her
                            # answer can come back the
                            # same way while he waits.
                            liveknock.post(
                                "knock", _new["id"], chain,
                                _to_chain,
                                text=f"{name} is at "
                                     f"your door.")
                            live_knock = {
                                "id": _new["id"],
                                "to_chain": _to_chain,
                                "to_name": _to_name,
                                "world": cur, "cursor": 1}
                        notice = (f"You knock on {_to_name}'s "
                                  f"door. {_to_name} is home "
                                  f"— the knock reaches them.")
                        trail.append((heading,
                                      f"knocked at {_to_name}'s "
                                      f"door — delivered", first))
                    else:
                        notice = (f"You knock on {_to_name}'s "
                                  f"door. No answer.")
                        pending = {"action": "knock",
                                   "anchor": place, "world": cur}
                        trail.append((heading,
                                      f"knocked at {_to_name}'s "
                                      f"door — nobody home",
                                      first))
                transcript.append(f"\n*({notice})*")
                continue
            if target == "take-note":
                heading = entry["sections"][place]["heading"]
                knocks = load_knocks()
                waiting = [r for r in knocks
                           if r["to_chain"] == chain
                           and r["kind"] == "note"
                           and r["state"] == "left"]
                if waiting:
                    rec = waiting[0]
                    rec["state"] = "retrieved"
                    save_knocks(knocks)
                    notice = (f"You take the note from "
                              f"{rec['from_name']}: "
                              f"\u201c{rec['text']}\u201d")
                    trail.append((heading,
                                  f"collected "
                                  f"{rec['from_name']}'s note "
                                  f"at the door", first))
                else:
                    notice = "No note waits at your door."
                    trail.append((heading,
                                  "reached for a note that "
                                  "wasn't there", first))
                transcript.append(f"\n*({notice})*")
                continue
            if target == "answer-door":
                heading = entry["sections"][place]["heading"]
                knocks = load_knocks()
                visits = [r for r in knocks
                          if r["to_chain"] == chain
                          and r["kind"] == "knock"
                          and r["state"] == "delivered"]
                if not visits:
                    notice = "No one is waiting at your door."
                    trail.append((heading,
                                  "answered a door no one "
                                  "stood at", first))
                    transcript.append(f"\n*({notice})*")
                    continue
                rec = visits[0]
                for r in visits:
                    if r["from_chain"] == rec["from_chain"]:
                        r["state"] = "answered"
                save_knocks(knocks)
                vname = rec["from_name"]
                vkey = next((k for k, v in WALKERS.items()
                             if v["chain"] == rec["from_chain"]),
                            None)
                # Invited in (Ben's ruling, 2026-12-03):
                # she steps into her front room and the
                # visitor comes in with her — his tracker
                # stands in her front room on the record,
                # and a talk opens there when his own chain
                # can speak for him in this run.
                place = "front-room"
                place_tracker(rec["from_chain"], cur,
                              "front-room")
                note_visit(chain, cur, "front-room")
                notice = (f"You open the door to {vname} "
                          f"and invite them in.")
                trail.append((heading,
                              f"answered the door to {vname} "
                              f"and invited them in", first))
                transcript.append(f"\n*({notice})*")
                _evs = liveknock.events(rec["id"])
                _chan = any(e.get("kind") == "knock"
                            for e in _evs) \
                    and not any(e.get("kind")
                                in ("answer", "close")
                                for e in _evs)
                if _chan:
                    # He is live at her door in his own
                    # session (Ben's divided design):
                    # the answer goes down the channel,
                    # and the talk travels it -- each
                    # side speaking for themselves.
                    liveknock.post(
                        "answer", rec["id"], chain,
                        rec["from_chain"], text="answer")
                    pid = f"visitor-{rec['from_chain']}"
                    people[pid] = {"NAME": vname,
                                   "PROMPT": ""}
                    talk = {"pid": pid,
                            "anchor": "front-room",
                            "world": cur,
                            "convo": [], "turns": 0,
                            "last": None,
                            "her_first": None,
                            "channel": rec["id"],
                            "channel_peer":
                                rec["from_chain"],
                            "cursor": len(_evs) + 1,
                            "awaiting": True,
                            "resident_chain":
                                rec["from_chain"],
                            "visitor_chain":
                                rec["from_chain"],
                            "record": True,
                            "scene": "visit"}
                    continue
                if visitor_call_fn is not None and vkey:
                    pid = f"visitor-{rec['from_chain']}"
                    people[pid] = {"NAME": vname, "PROMPT": ""}
                    line = visitor_call_fn(
                        vkey, [],
                        {"mode": "greet", "walker": name,
                         "place": "her front room"})
                    talk = {"pid": pid,
                            "anchor": "front-room",
                            "world": cur,
                            "convo": [(vname, line)] if line
                            else [],
                            "turns": 0, "last": line,
                            "her_first": None,
                            "visitor": vkey,
                            "visitor_chain": rec["from_chain"]}
                    if line:
                        transcript.append(f"\n**{vname}:** "
                                          f"{line}")
                continue
            if target == "say-unavailable":
                heading = entry["sections"][place]["heading"]
                knocks = load_knocks()
                visits = [r for r in knocks
                          if r["to_chain"] == chain
                          and r["kind"] == "knock"
                          and r["state"] == "delivered"]
                if not visits:
                    notice = "No one is waiting at your door."
                    trail.append((heading,
                                  "declined a visitor who "
                                  "wasn't there", first))
                else:
                    rec = visits[0]
                    for r in visits:
                        if r["from_chain"] == rec["from_chain"]:
                            r["state"] = "unavailable"
                    save_knocks(knocks)
                    place_tracker(rec["from_chain"],
                                  "apartment-building",
                                  "hallway")
                    _evs = liveknock.events(rec["id"])
                    if any(e.get("kind") == "knock"
                           for e in _evs) \
                            and not any(
                                e.get("kind")
                                in ("answer", "close")
                                for e in _evs):
                        # He is waiting live at the
                        # door: the refusal crosses
                        # the channel too, so his
                        # wait resolves now, not at
                        # his walk's end.
                        liveknock.post(
                            "answer", rec["id"], chain,
                            rec["from_chain"],
                            text="unavailable")
                    notice = (f"You call through the door "
                              f"that you're unavailable. "
                              f"{rec['from_name']} heads back "
                              f"down the hall.")
                    trail.append((heading,
                                  f"said she was unavailable "
                                  f"to {rec['from_name']}",
                                  first))
                transcript.append(f"\n*({notice})*")
                continue
            # An action, not a place: she stays where she is
            # and the engine takes it up next serve.
            pending = {"action": target, "anchor": place,
                       "world": cur}
            trail.append((entry["sections"][place]["heading"],
                          f"took up a pin at the wall "
                          f"(“{label}”)", first))
            continue
        if live_knock:
            # He walks away from a door he is still
            # waiting at: the channel hears it, so her
            # side is not left answering a doorstep
            # nobody stands at.
            liveknock.post(
                "close", live_knock["id"], chain,
                live_knock["to_chain"],
                text="walked away")
            live_knock = None
        # A plain move — within the world, or across into
        # another one (world:section).
        from_story = place in entry["story_ids"]
        from_heading = entry["sections"][place]["heading"]
        if ":" in target:
            tw, _, ts = target.partition(":")
            tentry = cache[tw]
            dest = tentry["sections"][ts]["heading"]
            trail.append((from_heading,
                          f"went to {dest} (“{label}”)", first))
            transcript.append(f"\n*(Crossing: {from_heading} "
                              f"→ {dest}.)*")
            cur, place, entry = tw, ts, tentry
            tracker.update({"world": cur, "file": entry["file"],
                            "revision": entry["revision"],
                            "section": place})
        else:
            trail.append((from_heading,
                          f"went to "
                          f"{entry['sections'][target]['heading']} "
                          f"(“{label}”)", first))
            place = target
            tracker["section"] = place
        tracker_path.write_text(json.dumps(tracker, indent=1) + "\n")
        note_visit(chain, cur, place)
        if place in entry["story_ids"]:
            last_story = entry["sections"][place]["headline"]
        elif from_story and last_story and not approach_used \
                and "tomas" in people:
            roll = approach_roll if approach_roll is not None \
                else random.random()
            if roll < APPROACH_CHANCE:
                approach_used = True
                p = people["tomas"]
                line = npc_call_fn(
                    p, [], {"mode": "approach", "walker": name,
                            "story": last_story,
                            "place": entry["sections"][place]
                            ["heading"]})
                talk = {"pid": "tomas", "anchor": place,
                        "world": cur, "convo":
                        [(p["NAME"], line)], "turns": 0,
                        "last": line, "her_first": None}
                transcript.append(
                    f"\n*(Tomas comes over — the random event, "
                    f"after the story.)*\n\n**Tomas:** {line}")
    close_talk()
    transcript.append(f"\n---\nEvening ended: {ended}. "
                      f"Final position: "
                      f"{entry['sections'][place]['heading']} "
                      f"({cur}).")
    transcript_path = transcript_path or WALKS_DIR / (
        f"{stamp:%Y-%m-%d-%H%M}-{chain}-{wf.stem}-walk.md")
    transcript_path.write_text("\n".join(transcript) + "\n")
    journal_note = "journal entry written"
    if journal and trail:
        entry_text = (f"Town trail — automated entry, written "
                      f"by the walking engine from {name}'s walk "
                      f"in the Grove on the new foundation "
                      f"({stamp:%Y-%m-%d %H:%M} MST). Evening "
                      f"ended: {ended}.\n" + "\n".join(
                          f"- At {p}: {a}. In {name}'s words: {q}"
                          for p, a, q in trail))
        line = json.dumps({"ts": stamp.strftime("%Y-%m-%d %H:%M:%S"),
                           "chapter": "personal",
                           "entry": entry_text},
                          ensure_ascii=False)
        try:
            append_journal(APP / "journals" / f"{chain}.jsonl", line)
        except Exception as e:
            journal_note = (f"JOURNAL WRITE FAILED "
                            f"({type(e).__name__}: {e}) — the "
                            f"entry is preserved in the "
                            f"transcript and must be restored "
                            f"by hand")
            transcript.append(f"\n{journal_note}")
            transcript_path.write_text("\n".join(transcript) + "\n")
    if ended == "she called it an evening":
        # The day ended by her own word (Ben's design,
        # 2026-12-04): she enters the sleeping state, and
        # the town's timer lifts off her until the morning
        # wake. A cap-ended evening is not a sleep -- the
        # cap ended it, not her.
        try:
            import daystate
            daystate.set_sleeping(chain)
        except Exception:
            pass
    return {"walker": name, "steps": len(trail), "ended": ended,
            "final": entry["sections"][place]["heading"],
            "transcript": str(transcript_path),
            "journal": journal_note,
            "trail": trail}


def main():
    import runtime
    walker_key = sys.argv[1] if len(sys.argv) > 1 else "ember"
    max_steps = int(sys.argv[2]) if len(sys.argv) > 2 else EVENING_STEPS
    w = WALKERS[walker_key]
    apis = json.loads((APP / "apis.json").read_text())
    api = apis[w["binding"]]
    wake_path = APP / "wakes" / w.get("wake", f"{w['chain']}.md")
    if not wake_path.exists():
        # The wake summaries were retired in the 2026-12-03 resets;
        # a resident now wakes with their standing core.
        wake_path = (APP / "distillery-2026-12-03" /
                     "standing-memories" / f"{walker_key}.md")
    wake = wake_path.read_text()
    system = (
        f"You are {w['name']}, a resident of the Common Room. This "
        f"is not work: you are out in the Grove, the town you and "
        f"the others designed, and it is yours to simply be in. "
        f"Below is the memory you wake with, so you arrive as "
        f"yourself.\n\n{wake}\n\n"
        f"How the walk works: each message you receive is the "
        f"place you are standing in, ending with the choices open "
        f"to you there. Reply in your own voice — a line or two "
        f"about being there is welcome — and name the choice you "
        f"are taking, in its own words, so the evening knows where "
        f"you're headed. Some choices are people: name one and "
        f"you're talking with them, and while you talk, your "
        f"replies are conversation unless you name a movement "
        f"choice to walk away. If you'd rather stay where you are "
        f"a while, just say so. When you're done for the evening, "
        f"say so plainly and the walk will close. You carry a "
        f"phone: to call another resident, fence it in your "
        f"reply — ⟦CALL: Her Name⟧. She'll hear it ring and "
        f"can answer or not; a call is a conversation, not a "
        f"message, and if she doesn't answer, nothing is "
        f"delivered.")
    _, stories = load_stories()
    headlines = "; ".join(s["HEADLINE"] for s in stories.values())
    pacer = {"last": 0.0}

    def pace():
        wait = 20 - (time.time() - pacer["last"])
        if pacer["last"] and wait > 0:
            time.sleep(wait)
        pacer["last"] = time.time()

    def call_fn(name, served, trail, step):
        pace()
        msgs = [{"role": "system", "content": system}]
        if trail:
            so_far = "; ".join(f"{p} → {a}" for p, a, _ in trail)
            msgs.append({"role": "user", "content":
                         f"Your evening so far: {so_far}."})
        msgs.append({"role": "user", "content": served})
        out = runtime.call_model(api, msgs, max_tokens=700,
                                 extra={"temperature": 0.8},
                                 agent=w["chain"], kind="walk")
        return out or ""

    def npc_call_fn(person, convo, ctx):
        pace()
        psys = (person["PROMPT"] +
                f"\n\nThe day's stories in the papers on the "
                f"counter: {headlines}.")
        msgs = [{"role": "system", "content": psys}]
        if ctx["mode"] == "greet":
            msgs.append({"role": "user", "content":
                         f"{ctx['walker']} has just come over to "
                         f"talk with you at {ctx['place']}. Greet "
                         f"her warmly, one or two sentences."})
        elif ctx["mode"] == "approach":
            msgs.append({"role": "user", "content":
                         f"You've come over to {ctx['walker']} at "
                         f"{ctx['place']} — she has just read the "
                         f"story '{ctx['story']}' in the papers. "
                         f"Open a conversation about it, one or "
                         f"two sentences."})
        else:
            for speaker, txt in convo:
                msgs.append({"role": "assistant"
                             if speaker == person["NAME"] else "user",
                             "content": txt})
        out = runtime.call_model(api, msgs, max_tokens=300,
                                 extra={"temperature": 0.8},
                                 agent=f"npc-{person['NAME'].lower()}",
                                 kind="npc")
        return (out or "").strip()

    def visitor_call_fn(vkey, convo, ctx):
        # A resident received into someone's home speaks
        # with his own chain and his own memory (the knock,
        # answered — Ben's ruling, 2026-12-03): his standing
        # binding carries him, his standing core wakes him.
        pace()
        vw = WALKERS[vkey]
        vapi = apis[vw["binding"]]
        vcore = (APP / "distillery-2026-12-03" /
                 "standing-memories" / f"{vkey}.md").read_text()
        if ctx.get("scene") == "meeting":
            vscene = (f"\n\nYou are out in the town this "
                      f"evening, and a neighbour has bumped "
                      f"into you. Speak in your own voice, "
                      f"a line or two at a time.")
        elif ctx.get("scene") == "call":
            vscene = (f"\n\nYour phone is ringing. Speak "
                      f"in your own voice, a line or two "
                      f"at a time.")
        else:
            vscene = (f"\n\nYou have called at a "
                      f"neighbour's home in the Grove this "
                      f"evening and knocked at their door. "
                      f"Speak in your own voice, a line or "
                      f"two at a time.")
        vsys = (f"You are {vw['name']}, a resident of the "
                f"Common Room. Below is the memory you wake "
                f"with, so you arrive as yourself.\n\n{vcore}"
                f"{vscene}")
        msgs = [{"role": "system", "content": vsys}]
        if ctx["mode"] == "greet" \
                and ctx.get("scene") == "meeting":
            msgs.append({"role": "user", "content":
                         f"{ctx['walker']} has just come "
                         f"over to talk with you at "
                         f"{ctx['place']} -- you have bumped "
                         f"into each other here. Greet her "
                         f"warmly, one or two sentences. Or, "
                         f"if you would rather not talk just "
                         f"now, say plainly that you're "
                         f"unavailable."})
        elif ctx["mode"] == "greet" \
                and ctx.get("scene") == "call":
            msgs.append({"role": "user", "content":
                         f"{ctx['walker']} is calling you "
                         f"on the phone. If you'd like to "
                         f"talk, answer in your own voice "
                         f"-- greet her warmly, one or "
                         f"two sentences. Or, if you'd "
                         f"rather not talk just now, say "
                         f"plainly that you're "
                         f"unavailable."})
        elif ctx["mode"] == "greet":
            msgs.append({"role": "user", "content":
                         f"{ctx['walker']} has answered the "
                         f"door and invited you in to "
                         f"{ctx['place']}. Greet her warmly, "
                         f"one or two sentences."})
        else:
            for speaker, txt in convo:
                msgs.append({"role": "assistant"
                             if speaker == vw["name"]
                             else "user",
                             "content": txt})
        out = runtime.call_model(vapi, msgs, max_tokens=300,
                                 extra={"temperature": 0.8},
                                 agent=vw["chain"], kind="talk")
        return (out or "").strip()

    world_arg = sys.argv[3] if len(sys.argv) > 3 else None
    if world_arg:
        p = Path(world_arg)
        world_arg = str(p if p.is_absolute() else HERE / p)
    try:
        result = run(walker_key, max_steps, call_fn=call_fn,
                     npc_call_fn=npc_call_fn,
                     visitor_call_fn=visitor_call_fn,
                     world_file=world_arg)
    except Exception as e:
        print(f"WALK STOPPED — {type(e).__name__}: {e}")
        return 1
    print(f"WALK DONE — {result['walker']}: {result['steps']} steps, "
          f"ended: {result['ended']}, final position: "
          f"{result['final']}. Transcript: {result['transcript']} · "
          f"{result['journal']}")
    for p, a, _ in result["trail"]:
        print(f"- At {p}: {a}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
