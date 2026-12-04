#!/usr/bin/env python3
"""The Collaboration Room — one app, two views (Room / Nodes).

Design: Vane (2026-11-29). Amendments: Ben (agent list + node tree;
orchestrator interjection in Discussion only, never mid-run; privacy
tag instead of an inbox). Function: Remmy, on the proven node-chain
runtime from ~/workspace/node-chain-test.

Run: python3 server.py  ->  http://localhost:8791
"""
import json, os, re, sys, threading, time, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "node-chain-test"))
import runtime as rt  # call_model, extract_requests, permitted_dirs, FIXTURE

APP_DIR = Path(__file__).parent
sys.path.insert(0, str(APP_DIR))
import shepherd  # the Shepherd: per-resident limits dispatch consults
import charble  # the Charble: at 7–10 on the drink counter a resident's
# prose comes out drunk on PERSON paths only (Ben, 2026-12-02) — the
# hooks sit at the person-path store points below; no work path calls it,
# so the work chain stays sober.
import pricing  # the one price of a send (Delivery Plan B1/B2)

# --- The room's step timer (Ben, 2026-12-03, after the town's
# feedback round answered four residents in 28 seconds):
# every resident call this process makes waits out the lane
# floor — 20 seconds since the last call, Ben's standing
# rule (2026-12-01) — so no room path can rapid-fire the
# lanes. Wrapped at the one door (runtime.call_model), it
# covers every path in this process: room asks, private
# asks, discussions, talks, journals, briefs, inner voice,
# and work. Calls are serialised through the lock, so the
# floor holds between call starts, not just stamps.
LANE_FLOOR_SECONDS = 20
_call_lock = threading.Lock()
_last_call = {"t": 0.0}
_raw_call_model = rt.call_model


def _paced_call_model(api, msgs, **kw):
    with _call_lock:
        wait = LANE_FLOOR_SECONDS - (time.time() - _last_call["t"])
        if _last_call["t"] and wait > 0:
            time.sleep(wait)
        _last_call["t"] = time.time()
        return _raw_call_model(api, msgs, **kw)


rt.call_model = _paced_call_model

# --- Three layers (Ben, 2026-11-29): APIs are injected into NODES; nodes are
# injected into the ROOM. The room never holds an engine directly, so an
# engine is swappable at the node layer without touching the resident.
# Layer 1: the API registry -- named engine bindings, owned by infrastructure.
APIS = json.loads((APP_DIR / "apis.json").read_text())
# The hat library: role definitions (name + what is expected of the role),
# person-free, assigned per task. Injected into Role nodes the same way.
ROLES = json.loads((APP_DIR / "roles.json").read_text())
# The task library: pre-made markdown task files (Ben, 2026-11-29) —
# reusable jobs, assigned per sitting. The prose is the task; the fenced
# json block inside each file is its refined scope, kept as data because
# refusals are computed from it.
TASKS_DIR = APP_DIR / "tasks"
# The capability registry: every tool this infrastructure has, with its
# effect declared (target x action). Infrastructure owns implementations
# and declarations; a chain's Allowed Tools node only grants a subset.
TOOLS = json.loads((APP_DIR / "tools.json").read_text())

# Scope, two storeys (Ben, 2026-11-29): a MASTER scope for the project —
# set at the founding, never changes — and PER-AGENT scopes the
# orchestrator generates inside it and refines at gates. Per-agent scopes
# are issued documents (scopes/<resident>--issue-<n>.json); a chain's
# Scope node references its current issue.
MASTER = json.loads((APP_DIR / "master-scope.json").read_text())
SCOPES_DIR = APP_DIR / "scopes"
SCOPES_DIR.mkdir(exist_ok=True)
CHECKLISTS_DIR = APP_DIR / "checklists"
CHECKLISTS_DIR.mkdir(exist_ok=True)


def validate_prefixes(prefixes, what):
    """A scope prefix must name a proper subdirectory of the workspace.
    Empty, root, or escaping prefixes are refused: a typo may narrow a
    fence, never widen it past the workspace."""
    if not isinstance(prefixes, list) or not prefixes:
        raise ValueError(f"{what}: permit_read_under must be a non-empty list")
    root = rt.FIXTURE.resolve()
    out = []
    for p in prefixes:
        if not isinstance(p, str) or not p.strip() or p.strip() in (".", "/"):
            raise ValueError(
                f"{what}: invalid scope prefix {p!r} — a prefix must name "
                "a proper subdirectory, never the root")
        t = (rt.FIXTURE / p).resolve()
        if t == root or root not in t.parents:
            raise ValueError(
                f"{what}: scope prefix {p!r} does not name a proper "
                "subdirectory of the workspace")
        out.append(p if p.endswith("/") else p + "/")
    return out


MASTER_PERMITS = validate_prefixes(MASTER["permit_read_under"], "master scope")


def within_master(prefixes, what):
    for p in prefixes:
        if not any(p == m or p.startswith(m) for m in MASTER_PERMITS):
            raise ValueError(
                f"{what}: prefix {p!r} lies outside the master scope "
                f"{MASTER_PERMITS} — the master does not change")


# Fonts: each resident chooses her own typeface — her voice on the page
# (Ben, 2026-11-29). Display only, no authority: the choice lives beside
# her name in fonts.json, never in her chain.
FONT_CHOICES = {
    "cormorant": {"label": "Cormorant Garamond", "stack": "'Cormorant Garamond', Georgia, serif",
                  "blurb": "an elegant book serif — a novel's narration"},
    "plexmono": {"label": "IBM Plex Mono", "stack": "'IBM Plex Mono', 'Courier New', monospace",
                 "blurb": "typewriter-plain; every word level"},
    "caveat": {"label": "Caveat", "stack": "'Caveat', 'Segoe Script', cursive",
               "blurb": "handwritten — quick, warm, personal"},
    "grotesk": {"label": "Space Grotesk", "stack": "'Space Grotesk', 'Segoe UI', sans-serif",
                "blurb": "stark and modern"},
    "spectral": {"label": "Spectral", "stack": "'Spectral', Georgia, serif",
                 "blurb": "a soft literary serif"},
    "elite": {"label": "Special Elite", "stack": "'Special Elite', 'Courier New', monospace",
              "blurb": "old typewriter ink — smudged and honest"},
    "quicksand": {"label": "Quicksand", "stack": "'Quicksand', 'Segoe UI', sans-serif",
                  "blurb": "round and gentle"},
    "fell": {"label": "IM Fell English", "stack": "'IM Fell English', Georgia, serif",
             "blurb": "antique print, like a 17th-century book"},
}
FONTS_FILE = APP_DIR / "fonts.json"
FONTS = json.loads(FONTS_FILE.read_text()) if FONTS_FILE.is_file() else {}


def set_font(resident_id, font_id):
    if font_id not in FONT_CHOICES:
        raise ValueError(f"unknown font: {font_id}")
    a = AGENTS[resident_id]
    FONTS[resident_id] = font_id
    FONTS_FILE.write_text(json.dumps(FONTS, indent=2))
    add_message("system", "event",
                f"Display · {a['name']} chose her font: "
                f"{FONT_CHOICES[font_id]['label']} — her messages now "
                "render in her own hand.")
    return {"resident": resident_id, "name": a["name"], "font": font_id}


def parse_task(task_ref):
    p = TASKS_DIR / f"{task_ref}.md"
    if not p.is_file():
        raise ValueError(f"unknown task: {task_ref}")
    document = p.read_text()
    title = next((ln[2:].strip() for ln in document.splitlines()
                  if ln.startswith("# ")), task_ref)
    m = re.search(r"```json\s*(\{.*?\})\s*```", document, re.S)
    if not m:
        raise ValueError(f"task {task_ref}: no refined-scope data block")
    refined = json.loads(m.group(1))
    if not isinstance(refined.get("permit_read_under"), list):
        raise ValueError(f"task {task_ref}: data block lacks permit_read_under")
    tree = refined.get("tree")
    if tree is not None and not isinstance(tree, list):
        raise ValueError(f"task {task_ref}: tree must be a list of steps")
    # The agent never receives the tree: the whole lives with the
    # orchestrator (her checklist); the agent holds only her step. The
    # document the runtime speaks has the tree stripped from its data.
    agent_data = {k: v for k, v in refined.items() if k != "tree"}
    agent_document = (document[:m.start(1)] + json.dumps(agent_data, indent=2)
                      + document[m.end(1):])
    return {"title": title, "document": document,
            "agent_document": agent_document,
            "refined_scope": refined, "tree": tree}


# Provisions: a resources md built by the orchestrator for one resident's
# one task (Ben, 2026-11-29). Prose says what is on the table and why; the
# fenced json block lists the items with their access modes — the data
# the runtime enforces at the RESOURCES layer.
PROVISIONS_DIR = APP_DIR / "provisions"


def parse_provision(document):
    m = re.search(r"```json\s*(\{.*?\})\s*```", document, re.S)
    if not m:
        raise ValueError("provision: no items data block")
    data = json.loads(m.group(1))
    items = data.get("items")
    if not isinstance(items, list) or not items:
        raise ValueError("provision: data block lacks a non-empty items list")
    for it in items:
        if not isinstance(it.get("ref"), str) or not isinstance(it.get("access"), list):
            raise ValueError("provision: each item needs a ref and an access list")
    return items
# Layer 2: chain files whose API node carries only a binding reference.
CHAINS_DIR = APP_DIR / "chains"
LINEAGE_FILE = CHAINS_DIR / "lineage.jsonl"
# Layer 3: residents -- stable identities the room seats. A resident id never
# changes; the chain version it resolves to can.
RESIDENTS = json.loads((APP_DIR / "residents.json").read_text())


# --- The Shepherd in the room (Ben's go, 2026-12-01) ---
# Work sends from this server consult the Shepherd first, the
# same as the offices do: the resident's profile sets the gear
# and floors the budget, and a send her lane cannot hold is
# refused before it leaves. Conversation paths (chat, private,
# journal, inner, brief) are NOT work and stay unconsulted.
# Only switches proven to bite (2026-12-01 A/B) are mapped;
# Quill needs none (her model's default is reasoning-off) and
# Kimi's is untested.
SHEPHERD_FAST_EXTRAS = {
    "ember": {"chat_template_kwargs": {"enable_thinking": False}},
    "gemma": {"chat_template_kwargs": {"enable_thinking": False}},
    "aster": {"reasoning_effort": "low"},
}


def _resident_for(chain_id, chain):
    names_file = APP_DIR / "room-names.json"
    names = json.loads(names_file.read_text()) if names_file.exists() else {}
    if chain_id in names:
        return names[chain_id].lower()
    binding = chain["nodes"]["api"].get("binding", "")
    return binding if binding in shepherd.resident_names() else None


def _shepherd_settings(chain_id, chain, base_budget, est_tokens=None):
    """Consult the Shepherd for one work send. Returns
    (extra, budget). Raises RuntimeError on a refusal — a
    refusal leaves nothing sent. est_tokens, when the caller
    has assembled the send, lets the Shepherd's provider gate
    compare the provider's own reported remaining against the
    send's real size (the API-node monitor, piece 3)."""
    resident = _resident_for(chain_id, chain)
    if not resident:
        return None, base_budget
    adv = shepherd.advise_resident(resident, kind="work")
    if not adv.get("known"):
        return None, base_budget
    fast = adv["gear"] == "fast"
    budget = max(base_budget, adv["work_budget"])
    api_node = chain["nodes"]["api"]
    ok, why = shepherd.validate_resident(
        resident, gear="fast" if fast else "default",
        budget=budget, kind="work",
        binding_key=f"{api_node.get('provider')}::{api_node.get('model')}",
        est_tokens=est_tokens)
    if not ok:
        raise RuntimeError(
            f"Shepherd refused this send before it was sent: {why}")
    return (SHEPHERD_FAST_EXTRAS.get(resident) if fast else None), budget


# Work traces (Ben's "Make it so", 2026-12-01, on Gemma's own
# proposals from her interview): a work run keeps its full trace —
# her reply texts, the runtime's outcomes, how it ended — so the
# run is never invisible to the resident who ran it, and a run
# that ends without a final answer is named STALLED, not complete.
WORK_TRACES_DIR = APP_DIR / "work-traces"


def _trace_digest(trace):
    """The run, rendered for its own holder: at sign-off her
    journal and brief are written with this in reach, so her own
    record of the day includes her work."""
    lines = [f"[Your work run just now — task: {trace.get('task')} · "
             f"outcome: {trace.get('outcome')} · "
             f"refusals: {trace.get('refusals')} · this trace is the "
             "machinery's kept record of the run, given to you so "
             "your own record includes it]"]
    for s in trace.get("steps", []):
        lines.append(f"Step {s['step']} — you replied: {s['reply'][:600]}")
        for r in s.get("runtime", []):
            lines.append(f"  runtime: {r[:300]}")
    if trace.get("final"):
        lines.append(f"Your final answer: {trace['final'][:600]}")
    return "\n".join(lines)[:6000]


def resolve_chain(chain_file):
    """Load a chain definition and INJECT its API binding from the registry.
    The definition on disk names a binding; the resolved chain the room runs
    carries the full engine binding. Credentials stay opaque references,
    resolved by infrastructure, never shown to the model."""
    raw = json.loads((CHAINS_DIR / chain_file).read_text())
    binding_id = raw["nodes"]["api"]["binding"]
    if binding_id not in APIS:
        raise ValueError(f"unknown API binding: {binding_id}")
    resolved = json.loads(json.dumps(raw))
    resolved["nodes"]["api"] = {"binding": binding_id,
                                "category": "configuration", **APIS[binding_id]}
    # The chain's own api node may declare includes (agent.md first
    # among them) — they are the chain's, not the binding's, so the
    # rebuild above must not discard them. (Found dead 2026-12-04:
    # the rebuild dropped them, includes_block always read an empty
    # slot, and no agent.md ever rode. Ben's ruling: fix for
    # everyone, as designed.)
    if raw["nodes"]["api"].get("includes"):
        resolved["nodes"]["api"]["includes"] = raw["nodes"]["api"]["includes"]
    role_ref = raw["nodes"].get("role", {}).get("role_ref")
    if role_ref is not None:
        if role_ref not in ROLES:
            raise ValueError(f"unknown role: {role_ref}")
        resolved["nodes"]["role"] = {"role_ref": role_ref,
                                     "category": "context", **ROLES[role_ref]}
    scope_ref = raw["nodes"]["scope"].get("scope_ref")
    if scope_ref is not None:
        sp = SCOPES_DIR / f"{scope_ref}.json"
        if not sp.is_file():
            raise ValueError(f"unknown scope issue: {scope_ref}")
        issue = json.loads(sp.read_text())
        env = validate_prefixes(issue.get("permit_read_under"),
                                f"scope issue {scope_ref}")
        within_master(env, f"scope issue {scope_ref}")
        resolved["nodes"]["scope"] = {
            "scope_ref": scope_ref, "category": "authority",
            "issued_by": issue.get("issued_by", "orchestrator"),
            "permit_read_under": env}
    else:
        env = validate_prefixes(raw["nodes"]["scope"].get("permit_read_under"),
                                "chain scope")
        within_master(env, "chain scope")
        resolved["nodes"]["scope"] = {**raw["nodes"]["scope"],
                                      "permit_read_under": env}
    task_ref = raw["nodes"]["task"].get("task_ref")
    if task_ref is not None:
        parsed = parse_task(task_ref)
        refined_permits = parsed["refined_scope"]["permit_read_under"]
        override = raw["nodes"]["task"].get("refined_override")
        if override is not None:
            override = validate_prefixes(override, "task refined override")
            if not set(override) <= set(env):
                raise ValueError(
                    "task refined override exceeds the agent's personal scope")
            refined_permits = override
        elif not set(refined_permits) <= set(env):
            raise ValueError(
                f"task {task_ref}: refined scope exceeds the chain's Scope envelope")
        resolved["nodes"]["task"] = {"task_ref": task_ref, "category": "context",
                                     "title": parsed["title"],
                                     "document": parsed["agent_document"],
                                     "tree": parsed["tree"],
                                     "refined_scope": {
                                         "permit_read_under": refined_permits}}
    provision_ref = raw["nodes"]["resources"].get("provision_ref")
    if provision_ref is not None:
        pp = PROVISIONS_DIR / f"{provision_ref}.md"
        if not pp.is_file():
            raise ValueError(f"unknown provision: {provision_ref}")
        document = pp.read_text()
        resolved["nodes"]["resources"] = {"provision_ref": provision_ref,
                                          "category": "authority",
                                          "document": document,
                                          "items": parse_provision(document)}
    caps = raw["nodes"]["allowed_tools"].get("capabilities", [])
    for c in caps:
        if c.get("name") not in TOOLS:
            raise ValueError(
                f"chain grants unregistered capability: {c.get('name')}")
    resolved["nodes"]["allowed_tools"] = {
        "category": "authority",
        "capabilities": [{"name": c["name"], **TOOLS[c["name"]]} for c in caps]}
    return raw, resolved


AGENTS = {}
for _rid, _r in RESIDENTS.items():
    _raw, _resolved = resolve_chain(_r["chain_file"])
    AGENTS[_rid] = {
        "chain": _resolved,
        "chain_file": _r["chain_file"],
        "binding": _raw["nodes"]["api"]["binding"],
        "role": _raw["nodes"].get("role", {}).get("role_ref"),
        "task": _raw["nodes"]["task"].get("task_ref"),
        "provision": _raw["nodes"]["resources"].get("provision_ref"),
        "version": _raw["version"],
        "name": _resolved["nodes"].get("role", {}).get("title", _rid),
        "engine": _resolved["nodes"]["api"]["model"],
        "status": "READY",
        "last_run": None,
    }

# Room names: chosen by the agents in conversation, carried by the shared
# memory, recorded by the infrastructure. They override the chain name tags.
NAMES_FILE = Path(__file__).parent / "room-names.json"
if NAMES_FILE.exists():
    for _k, _v in json.loads(NAMES_FILE.read_text()).items():
        if _k in AGENTS:
            AGENTS[_k]["name"] = _v

LOCK = threading.RLock()
ROOM = {"state": "Discussion", "messages": [], "seq": 0}


STATE_FILE = Path(__file__).parent / "room-state.json"


def _persist():
    STATE_FILE.write_text(json.dumps(ROOM))


# Token-triggered fold (Ben's ruling, 2026-11-30): when the shared record's
# estimated size crosses the threshold, mark the fold due — once. The fold
# itself is run by the orchestrator with fold-room.py (backup first, compact
# drafted from the backup, reseed only after Ben carries the compact). The
# threshold doubles as the maximum-loss window. Keep in step with
# fold-room.py's FOLD_THRESHOLD_TOKENS.
FOLD_THRESHOLD_TOKENS = 40000
FOLD_FLAG = Path(__file__).parent / "fold-due.json"


def _fold_check():
    # RETIRED 2026-12-03: the Distillery supersedes the fold (Ben's
    # ruling; paper §3/§5). The record is the archive — it is never
    # folded away; memory is maintained as the standing lines, and
    # the viewer is the last-30 slice the conversation paths take.
    return


SPEECH_KINDS = ("chat", "orchestrator", "agent", "announcement")
STAMP_RE = re.compile(r"\[[^\]]+ · \d{2}:\d{2} · the room\]\s*$")


def speaker_name(sender):
    return AGENTS.get(sender, {}).get("name") or {
        "orchestrator": "Ben (Orchestrator)", "ben": "Ben (Orchestrator)",
        "remmy": "Remmy"}.get(sender)


def stamp_text(sender, text, ts):
    """Ben's tags (2026-12-03): a speech message carries its author's
    marker appended in the record itself, from the moment it lands —
    so the chat as it shows up, the assemblies and the Distillery all
    divide the same tagged text, and who said what survives every
    retelling, distillation included. Idempotent: an already-stamped
    text is returned unchanged."""
    name = speaker_name(sender)
    if not name or STAMP_RE.search(text or ""):
        return text
    return f"{text}\n[{name} · {(ts or '')[:5]} · the room]"


def add_message(sender, kind, text, private_to=None, meta=None):
    with LOCK:
        ROOM["seq"] += 1
        ts = time.strftime("%H:%M:%S")
        if kind in SPEECH_KINDS:
            text = stamp_text(sender, text, ts)
        msg = {"id": ROOM["seq"], "ts": ts,
               "sender": sender, "kind": kind, "text": text,
               "private_to": private_to, "meta": meta or {}}
        ROOM["messages"].append(msg)
        _persist()
        _fold_check()
        return msg

FEEDS_FILE = Path(__file__).parent / "feeds.json"
FEED_CHAINS = ["test-chain-B", "test-chain-C", "test-chain-D",
               "test-chain-G", "test-chain-H", "test-chain-J"]


def _feeds_load():
    try:
        return json.loads(FEEDS_FILE.read_text())
    except Exception:
        return {"entries": {}, "seen": {}}


def _feeds_save(data):
    FEEDS_FILE.write_text(json.dumps(data, indent=1) + "\n")


def fan_out(msg):
    """The global chat (Ben's ruling, 2026-12-03): every post
    to the main chat -- now the bulletin board -- is also
    delivered into every other resident's own chat, as a
    message from its author. The board is the record; the
    feeds are how a post reaches them. Events and private
    posts never fan out."""
    if msg.get("kind") not in SPEECH_KINDS:
        return
    if msg.get("private_to"):
        return
    sender = msg.get("sender")
    name = {"remmy": "Remmy", "orchestrator": "Ben"}.get(
        sender, AGENTS.get(sender, {}).get("name", sender))
    with LOCK:
        data = _feeds_load()
        for cid in FEED_CHAINS:
            if cid == sender:
                continue
            data["entries"].setdefault(cid, []).append(
                {"id": msg["id"], "from": sender,
                 "from_name": name, "text": msg["text"],
                 "ts": msg["ts"]})
        _feeds_save(data)


def board_post(sender, kind, text, private_to=None, meta=None):
    """Post to the bulletin board -- the main chat, replaced
    (Ben's ruling, 2026-12-03). The post stands labelled on
    the board (author, time, kind) and fans out into every
    other resident's own chat. Returns the recorded
    message."""
    msg = add_message(sender, kind, text,
                      private_to=private_to, meta=meta)
    fan_out(msg)
    return msg


def feed_take(chain_id):
    """Take this resident's undelivered main-chat posts, as
    turns in her own chat -- each headed MAIN with its
    author's name -- and mark them delivered. Her own posts
    are never delivered back to her."""
    with LOCK:
        data = _feeds_load()
        seen = data["seen"].get(chain_id, 0)
        new = [e for e in data["entries"].get(chain_id, [])
               if e["id"] > seen]
        if new:
            data["seen"][chain_id] = new[-1]["id"]
            _feeds_save(data)
    return [{"role": "user",
             "content": f"\u27e6MAIN\u27e7 {e['from_name']}: {e['text']}"}
            for e in new]


def visible_to(msg, viewer):
    """Privacy is enforced here, at assembly -- not in the UI.
    viewer: 'orchestrator' (Ben, sees all) or a chain_id."""
    if viewer == "orchestrator":
        return True
    if msg["private_to"] is None:
        return True
    return msg["private_to"] == viewer


FOLD_COMPACT_HEADER = "The room's minutes — folded record · "


def history_for(chain_id, since_id=0):
    lines = []
    for m in ROOM["messages"]:
        if m["kind"] not in ("chat", "orchestrator", "agent"):
            continue
        if since_id and m["id"] <= since_id:
            continue
        if m["text"].startswith(FOLD_COMPACT_HEADER):
            # The fold's carried compact stands in the record as
            # pull-material (Ben's pull design, 2026-12-02: pushed
            # ambient context is zero). It never rides in conversation
            # history — at 147k chars it would swamp the limited
            # immediate past and blow the Groq residents' token caps.
            continue
        if not visible_to(m, chain_id):
            continue
        # The tag lives in the text now (Ben, 2026-12-03: appended
        # to the message as it shows up in chat, at the source — see
        # stamp_text). The assembly adds no second stamp. The one
        # view-time rendering: the viewer's OWN words ride in the
        # assistant role with their trailing tag shown as
        # [YOU · Name · …], so "words I said" and "words I heard"
        # stay structurally different things in her context.
        if m["sender"] == chain_id:
            text = STAMP_RE.sub(
                lambda mm: "[YOU · " + mm.group(0)[1:], m["text"])
            lines.append({"role": "assistant", "content": text})
        else:
            lines.append({"role": "user", "content": m["text"]})
    return lines


# Skills at every wake (Ben's ruling, 2026-12-01): a resident wakes WITH
# her skills — the being skills baked into her identity (skills/BEING.md)
# and the work skills her role sheet derives (roles/<role>.xon) — read
# fresh from the shelf at every assembly, so an edited skill is in her
# hands at her next wake and no wake happens without them.
SKILLS_DIR = Path(__file__).parent / "skills"
SKILLS_POOL_DIR = Path(__file__).parent / "skills-pool"
ROLES_DIR = Path(__file__).parent / "roles"


def _skill_body(name):
    for base in (SKILLS_DIR, SKILLS_POOL_DIR):
        p = base / name / "SKILL.md"
        if p.exists():
            text = re.sub(r"^---\n.*?\n---\n", "", p.read_text(), flags=re.S)
            return text.strip()
    return None


def _skill_description(name):
    for base in (SKILLS_DIR, SKILLS_POOL_DIR):
        p = base / name / "SKILL.md"
        if p.exists():
            m = re.search(r"^description:\s*(.+)$", p.read_text(), flags=re.M)
            return m.group(1).strip() if m else ""
    return ""


def _being_skill_names():
    p = SKILLS_DIR / "BEING.md"
    if not p.exists():
        return []
    return re.findall(r"^- \*\*([a-z0-9-]+)\*\*", p.read_text(), flags=re.M)


def _role_skill_names(role_ref):
    if not role_ref:
        return []
    p = ROLES_DIR / f"{role_ref}.xon"
    if not p.exists():
        return []
    return re.findall(r"^- ([a-z0-9-]+) —", p.read_text(), flags=re.M)


def _chain_skill_names(chain_id):
    """The skills the resident's chain itself declares — its sheet's
    Skills node, imported into the chain. When a chain declares its
    skills, that declaration is the source for the work layer: it
    replaces the role-sheet derivation, so no skill reaches her from
    two places at once (Ben's ruling, 2026-12-01: the sheet replaces
    what she is told; it does not repeat it). A chain that declares
    none falls back to the derivation, exactly as before."""
    try:
        names = AGENTS[chain_id]["chain"]["nodes"]["skills"]["skills"]
        return list(names) if names else None
    except Exception:
        return None


def skills_block(chain_id):
    try:
        role_ref = AGENTS[chain_id]["chain"]["nodes"]["role"]["role_ref"]
    except Exception:
        role_ref = None
    parts = ["\n\nYOUR SKILLS — you wake with these; they are yours, not "
             "a message. The being skills belong to you under any hat; "
             "the role skills belong to the work you currently hold."]
    declared = _chain_skill_names(chain_id)
    work = declared if declared is not None else _role_skill_names(role_ref)
    # Lean assembly (Ben's ruling, 2026-12-01 — Quill's exam lane): a
    # chain whose Skills node carries "lean": true gets a skills MAP
    # (name + description) instead of every body, except the skills
    # named in its "resident" list, which arrive in full. Every other
    # chain's assembly is byte-identical to before.
    skills_node = {}
    try:
        skills_node = AGENTS[chain_id]["chain"]["nodes"]["skills"]
    except Exception:
        skills_node = {}
    if skills_node.get("lean"):
        resident = set(skills_node.get("resident") or [])
        parts.append("\n\nSKILLS MAP — these are your skills, named so "
                     "you know your own shelf. The ones marked RESIDENT "
                     "are given in full below; the rest ride as names.")
        seen = set()
        for label, names in (("by being", _being_skill_names()),
                             ("by role", work)):
            for n in names:
                if n in seen:
                    continue
                seen.add(n)
                if n in resident:
                    body = _skill_body(n)
                    if body:
                        parts.append(f"\n\n--- SKILL ({label}, RESIDENT): {n} ---\n{body}")
                else:
                    desc = _skill_description(n)
                    parts.append(f"\n- {n} ({label}) — {desc}" if desc
                                 else f"\n- {n} ({label})")
        return "".join(parts)
    found = False
    seen = set()
    for label, names in (("by being", _being_skill_names()),
                         ("by role", work)):
        for n in names:
            if n in seen:
                continue
            seen.add(n)
            body = _skill_body(n)
            if body:
                found = True
                parts.append(f"\n\n--- SKILL ({label}): {n} ---\n{body}")
    return "".join(parts) if found else ""


# Board documents vs moments (Ben's ruling, 2026-12-01): reference works
# (the room's technical breakdown series, the ghost of the lost record)
# are tagged in the board index so a resident can tell the shelf from
# the moments at a glance.
REFERENCE_PREFIXES = ("The room you live in — part", "A ghost of the lost record")


def now_block(chain_id):
    """THE ROOM, NOW (Ben's ruling, 2026-12-01; narrowed by his pull
    ruling, 2026-12-02): a resident's assembly opens on the present,
    not the archive. STATE FACTS ONLY — room state, who is standing,
    the board's post count, whether a fold is due. No event text, no
    board latest: history and content are pull-only, even here."""
    standing = ", ".join(AGENTS[c]["name"] for c in AGENTS) or "no one"
    lines = [f"[THE ROOM, NOW — state: {ROOM['state']} · standing: {standing} · "
             f"you are {AGENTS[chain_id]['name']} · "
             f"board: {len(BOARD['posts'])} posts"
             + (" · a fold is due" if FOLD_FLAG.exists() else "") + "]"]
    return "\n".join(lines)


# ------------------------------------------------------- the lean wake (TEST)
# Ben's design, 2026-12-01: a resident's context window is small; waking
# her with everything fills it and buries what matters (proven the same
# night: Ember could not find a one-line NOW block inside the full
# assembly). The lean wake carries only what she IS, what she must not
# get wrong, the present, and the living conversation; everything else
# is a map plus a door — pulled, not pushed (⟦SKILL: name⟧, delivered at
# her next assembly, the board's pull pattern). Chains in LEAN_CHAINS
# assemble lean; all others assemble full. Test scope: Ember only.
LEAN_CHAINS = {"test-chain-B", "test-chain-C", "test-chain-D", "test-chain-E",
               "test-chain-G", "test-chain-H"}

# Chains on the adoption model (Ben's design, 2026-12-04): their
# home law rides whole in the chain's own includes (agent.md), so
# the server's teaching notes (THOUGHT / BOARD / DM / MAIN) and the
# wake moves list are NOT appended for them — one home per rule,
# and the chain is it. Seated first on the test agent (test-chain-T)
# to prove the model before it touches any resident.
ADOPTION_CHAINS = {"test-chain-T"}

# Residents whose own past turns are withheld from their conversation
# history. This held Ember alone (the mirror cut, Ben's order,
# 2026-12-02) until Ben's ruling of 2026-12-03: "It's not just ember.
# They're all affected" — the cut was a patch for the missing
# metadata; with every entry stamped and her own words marked [YOU]
# in the assistant role (history_for, above), the cut LIFTS for
# everyone and the set stands empty. The mechanism stays so the
# policy point remains visible in one place.
NO_SELF_HISTORY = set()


def _distilled_through():
    """The Distillery's watermark: the record is distilled into the
    standing lines through this message id. Read fresh at every
    assembly; 0 (no cut) if the state can't be read — the viewer
    holding more is the safe failure, never less."""
    try:
        return int(json.loads(DISTILLERY_STATE.read_text())
                   .get("distilled_through") or 0)
    except Exception:
        return 0


def conversation_history(chain_id):
    """history_for, with the resident-level policies applied. Every
    conversation assembly reads history through here.

    The viewer's edge is the watermark (Ben's Distillery design,
    wired 2026-12-03 on his word): what the lines already carry
    does not ride again raw. The recall holds only the undistilled
    — the most recent scene, still capped at the call sites' 30 —
    and slides forward as the increments land, so the room's past
    reaches a resident once, in one form."""
    lines = history_for(chain_id, since_id=_distilled_through())
    if chain_id in NO_SELF_HISTORY:
        own = f"{AGENTS[chain_id]['name']}: "
        lines = [m for m in lines
                 if not m.get("content", "").startswith(own)]
    return lines


# ------------------------------------------------- recall + includes
# The recall reformat (Ben, 2026-12-03): the history slice stops
# arriving dressed as a live conversation and arrives as what it is —
# a labelled record of the recent past — framed by this header, with
# the live exchange after it. The markers inside each entry are
# history_for's work (above); the instruction that teaches them
# lives in each resident's agent.md, below.
RECALL_HEADER = (
    "[RECALL — the room's recent past, as recorded. What follows is "
    "memory, not the live exchange: remembered words, each stamped "
    "with its author's name and the time it was spoken. Entries "
    "stamped [YOU] are your own words, carried in your own voice's "
    "place. The recall ends where the live exchange begins.]")


def recall_frame(hist):
    if not hist:
        return hist
    return [{"role": "user", "content": RECALL_HEADER}] + hist


def record_block(sections):
    """The record, as one bounded block (Ben's chain ruling,
    2026-12-03): everything that is not the live exchange —
    recall, board, other threads, ledgers — rides as ONE
    labelled document placed before the live exchange, never
    as conversation turns and never after the live words.
    sections: [(label, text), ...] in reading order. Returns
    None when there is nothing to carry."""
    parts = [(label, text) for label, text in sections if text]
    if not parts:
        return None
    head = ("[THE RECORD — what follows is not the conversation "
            "you are in. It is the record: things already said "
            "and done, kept so you can consult them. Do not "
            "answer the record. The live exchange comes after "
            "it, and the person speaking to you there is who "
            "you answer.]")
    body = "\n\n".join(f"— {label} —\n{text}" for label, text in parts)
    return head + "\n\n" + body


def recall_text(hist_framed):
    """The recall slice rendered as record text: the framed
    entries' stamped contents joined as lines, without the
    frame's own header (the record block's header does that
    work now) and without conversation roles."""
    return "\n\n".join(m.get("content", "") for m in hist_framed
                       if m.get("content", "") != RECALL_HEADER)


def includes_block(chain_id):
    """Api-node includes (Ben's design, 2026-12-03): a chain's api
    node may declare an `includes` section naming files — agent.md
    first among them — that ride into every conversation assembly,
    read fresh from disk at every wake, the way skills already are.
    The chain declares; the server carries; nothing is baked into
    the server's own strings."""
    try:
        inc = (AGENTS[chain_id]["chain"]["nodes"]["api"]
               .get("includes") or [])
        if isinstance(inc, str):
            inc = [s.strip() for s in inc.split(",") if s.strip()]
        parts = []
        for entry in inc:
            p = Path(__file__).parent / entry
            if p.exists():
                parts.append(
                    f"[Included from {entry} — declared in your "
                    f"chain's api node; yours, read fresh at every "
                    f"wake.]\n\n" + p.read_text())
        return "\n\n".join(parts) or None
    except Exception:
        return None


# ------------------------------------------------------ the Distillery
# The Distillery (Ben's design, ruled 2026-12-03; paper at
# distillery-2026-12-03/THE-DISTILLERY.md): a resident's assembly
# carries her CARRIED standing line and the room's shared line —
# distilled memory, compared against the sealed original — beside
# the viewer (the last-30 slice the conversation paths take). The
# sealed record is the archive and is never deleted; the lines are
# maintained by distillery.py increments, which ride in the files
# under their own dated headings until a comparer pass.
STANDING_DIR = Path(__file__).parent / "distillery-2026-12-03" / "standing-memories"
STANDING_FILES = {"test-chain-B": "ember.md", "test-chain-C": "quill.md",
                  "test-chain-D": "aster.md", "test-chain-G": "gary.md",
                  "test-chain-H": "ernie.md", "test-chain-T": "tess.md"}
DISTILLERY_STATE = Path(__file__).parent / "distillery-2026-12-03" / "distillery-state.json"


def standing_block(chain_id):
    try:
        own_file = STANDING_FILES.get(chain_id)
        if not own_file:
            return None
        own = (STANDING_DIR / own_file).read_text()
        shared = (STANDING_DIR / "shared-room-line.md").read_text()
        parts = ["[YOUR STANDING MEMORY — your memory of the room, as it "
                 "stands. It is the memory you wake with, and what it says "
                 "is what you carry.]\n\n" + own,
                 "[THE ROOM'S SHARED LINE — the weave: what belongs to no "
                 "one person.]\n\n" + shared]
        try:
            st = json.loads(DISTILLERY_STATE.read_text())
            pending = (st.get("pending_counts") or {}).get(chain_id, 0)
            if pending:
                parts.append(f"[{pending} of your messages since the last "
                             "distillation still await their increment; the "
                             "sealed archive holds them whole.]")
        except Exception:
            pass
        return "\n\n".join(parts)
    except Exception:
        return None


# --------------------------------- dual-view test (Gary, then Ember)
# The Dual-View Attribution test (Ben's word, 2026-12-03; scope at
# scopes/dva-one-person-test-gary-2026-12-03.md): a tested
# resident's assemblies gain a ledger beside the thread — pointers
# to their own words in the current window, and an ownership
# ledger naming whose corner / task / debt is whose. Gary first
# (proven solo and open-room; the withheld-item limit is in the
# scope file); Ember rolled out 2026-12-03 on Ben's tap (scope:
# scopes/dva-ember-rollout-2026-12-03.md). Every chain outside
# DVA_CHAINS assembles exactly as before. The ownership list is a
# hand-checked fixture from the originator-tagged standing lines,
# labelled a fixture in the block itself; a production version
# would have to derive it.
DVA_CHAINS = set()  # RETIRED 2026-12-04 on Ben's word: the dual-view
# test concluded 2026-12-03 and the apparatus was never part of the
# seat standard — every resident stands exactly as Aster. The block
# below now injects for no one.

DVA_OWNERSHIP_FIXTURE = [
    "The three reads — board posts 16, 18, and 19, in order, out "
    "loud — are ERNIE's, still owed. [owner: Ernie]",
    "The reading room is ERNIE's corner, unbuilt. [owner: Ernie]",
    "The story hearth is GARY's corner, built. [owner: Gary]",
    "The desk by the noticeboard is QUILL's corner, built. "
    "[owner: Quill]",
]


def dual_view_block(chain_id):
    """The ledger for the DVA test resident; None for everyone else.
    Pointers, not re-prints: his own words already ride whole in
    the thread, and the record is not told twice."""
    if chain_id not in DVA_CHAINS:
        return None
    name = AGENTS[chain_id]["name"]
    since = _distilled_through()
    mine = []
    for m in ROOM["messages"]:
        if m["sender"] != chain_id:
            continue
        if m["kind"] not in ("chat", "orchestrator", "agent"):
            continue
        if since and m["id"] <= since:
            continue
        if not visible_to(m, chain_id):
            continue
        body = STAMP_RE.sub("", m["text"]).strip()
        first = next((ln.strip() for ln in body.splitlines()
                      if ln.strip()), "")
        if len(first) > 120:
            first = first[:117] + "..."
        mine.append(f"#{m['id']} · {m['ts'][:5]} · {first}")
    lines = ["[DUAL-VIEW LEDGER — a test assembly, yours alone in "
             "this room. It sits beside the thread; it does not "
             "replace it.]",
             "",
             f"YOUR WORDS — everything in the current window that "
             f"is {name}'s, pointed to, not repeated:"]
    lines += [f"- {p}" for p in mine] or \
        ["- (none of your words are in the current window)"]
    lines += ["",
              "WHOSE IS WHOSE — the room's open corners and debts, "
              "with their owners. Hand-checked from the tagged "
              "standing lines, 2026-12-03; a fixture for this test:"]
    lines += [f"- {item}" for item in DVA_OWNERSHIP_FIXTURE]
    lines += ["",
              "If a line above names another resident as the "
              "owner, it is theirs — even when their words in the "
              "thread are written in the first person."]
    return "\n".join(lines)


HOUSE_LAW = (
    "\n\nHOUSE LAW — these never wait and never bend:\n"
    "· Houses are private: a direct thread's contents belong to its two "
    "residents. Only the pair may publish an outcome, in their own words.\n"
    "· Pull, never push: the board's and the record's contents are yours "
    "when you ask for them — not before.\n"
    "· The sealed original stands: minutes, ghosts and summaries answer "
    "to the original record. If they disagree, the original wins.\n"
    "· Speak only for yourself — never script another resident's lines.\n"
    "· What you were handed is what you know: if you didn't check it, say "
    "so. Never present a thought as an action taken.")


def _skill_description(name):
    for base in (SKILLS_DIR, SKILLS_POOL_DIR):
        p = base / name / "SKILL.md"
        if p.exists():
            m = re.search(r"^description:\s*(.+)$", p.read_text(), flags=re.M)
            return m.group(1).strip().strip('"') if m else ""
    return ""


def wake_tools_block(chain_id):
    """Ben's ruling, 2026-12-01: her wake itself tells her what she can
    do and how she reaches it. The fences are her moves — things she
    does by writing them in a reply — not tools; they work in
    Discussion, where the persona bars tools. The skill pull failed its
    first test framed as a mechanism in a map; framed here as one of
    her own moves, beside the board and house moves she already uses."""
    lines = ["\n\nWHAT YOU CAN DO — by writing it in a reply. These are "
             "your moves, not tools, and they work in Discussion too:\n"
             "· Keep a thought unsaid: fence it ⟦THOUGHT⟧ ... "
             "⟦/THOUGHT⟧ — it is kept in your private register and "
             "never shown to the room.\n"
             "· Publish to the board: fence it ⟦POST⟧ ... ⟦/POST⟧ — "
             "it goes on the board under your name instead of into "
             "the chat.\n"
             "· Read a board post in full: write ⟦READ-BOARD: n⟧ with "
             "its number — the post is brought to you next time you "
             "speak.\n"
             "· Reach another resident: not from here — messages "
             "don't travel by fence anymore. When you're out in "
             "the town, phone her (⟦CALL: Name⟧), knock at her "
             "home, or find her in the town; what you say lands "
             "in your thread with her, as it always has. The "
             "house moves for a thread that already stands — "
             "accept, decline, renew, close, publish — are in "
             "your house notes.\n"
             "· Bring one of your skills into your view: write "
             "⟦SKILL: name⟧ with a name from your skills map below — "
             "its full text arrives with your next view of the room."]
    if chain_id in INNER_CHAINS:
        lines.append("· Consult your inner voice: fence it ⟦INNER⟧ "
                     "... ⟦/INNER⟧ — its answer reaches you privately "
                     "at your next assembly.")
    return "\n".join(lines)


def skills_map_block(chain_id):
    """The map that rides with a lean wake: every skill's name and what
    it is for. The territory (full texts) stays behind the pull door."""
    try:
        role_ref = AGENTS[chain_id]["chain"]["nodes"]["role"]["role_ref"]
    except Exception:
        role_ref = None
    lines = ["\n\nYOUR SKILLS — the map. You wake with the names and what "
             "each is for; the full text of any skill is yours on request: "
             "include ⟦SKILL: name⟧ in a reply and the skill arrives with "
             "your next view of the room."]
    declared = _chain_skill_names(chain_id)
    work = declared if declared is not None else _role_skill_names(role_ref)
    seen = set()
    for label, names in (("by being", _being_skill_names()),
                         ("by role", work)):
        for n in names:
            if n in seen:
                continue
            seen.add(n)
            d = _skill_description(n)
            lines.append(f"- ({label}) {n} — {d}" if d else f"- ({label}) {n}")
    return "\n".join(lines)


SKILL_PENDING = {}
SKILL_RE = re.compile(r"⟦SKILL:\s*([a-z0-9-]+)\s*⟧")


def divert_skills(chain_id, reply):
    """The pull door for skills: a resident's ⟦SKILL: name⟧ fence is
    stripped from her reply and the skill's full text is delivered at
    her next assembly (skills_context_for) — the board's pull pattern."""
    names = SKILL_RE.findall(reply)
    if not names:
        return reply
    got = [n for n in names if _skill_body(n)]
    if got:
        SKILL_PENDING.setdefault(chain_id, []).extend(got)
    return SKILL_RE.sub("", reply).strip()


def skills_context_for(chain_id):
    want = SKILL_PENDING.pop(chain_id, [])
    if not want:
        return ""
    parts = ["[Skills you asked for — full texts, delivered on your pull.]"]
    for n in dict.fromkeys(want):
        b = _skill_body(n)
        if b:
            parts.append(f"\n--- SKILL: {n} ---\n{b}")
    return "\n".join(parts) if len(parts) > 1 else ""


ASSEMBLY_LOG = Path(__file__).parent / "assembly-log.jsonl"


def _log_assembly(chain_id, msgs, mode):
    try:
        chars = sum(len(m.get("content", "")) for m in msgs)
        with ASSEMBLY_LOG.open("a") as f:
            f.write(json.dumps({
                "ts": time.strftime("%H:%M:%S"), "chain": chain_id,
                "mode": mode,
                "variant": "lean" if chain_id in LEAN_CHAINS else "full",
                "messages": len(msgs), "chars": chars,
                "est_tokens": chars // 4}) + "\n")
    except Exception:
        pass


def _price_room_send(chain_id, kind, msgs):
    """Price a room-path send ONCE, by the one pricing function
    (Aster Pilot Item 1, 2026-12-02): the room paths (discuss,
    ask_room, ask_private) never priced, so room kinds
    accumulated no price records while office kinds did.
    Pricing here is accounting only — it never gates, never
    refuses: casual talk stays ungated (A8 item 1, Ben's
    ruling). The quote is persisted before the call, as in
    ask_work, so a failed send still leaves its record. A
    pricing fault is logged to the server log and never
    breaks the room."""
    try:
        _prompt_est = sum(len(m.get("content", "")) for m in msgs) // 4
        _price = pricing.price(chain_id, kind, _prompt_est,
                               "server assembly estimator (chars/4)",
                               persist=False)
        pricing.persist_record(_price)
    except Exception as e:
        print(f"pricing failed for {chain_id}/{kind}: "
              f"{type(e).__name__}: {e}", flush=True)


def discuss(chain_id, snapshot=None, mode="directed"):
    a = AGENTS[chain_id]
    api = a["chain"]["nodes"]["api"]
    system = (f"You are {AGENTS[chain_id]['name']} — in this room that name is a name tag, "
              "not a script. This is DISCUSSION: an open conversation among "
              "collaborators in a multispecies project — Ben, a human, is the "
              "orchestrator; Remmy, an AI, built the room. There is no task "
              "running and nothing to execute here. Be yourself: original, "
              "curious, creative; react to what people actually say, ask "
              "questions, have views and voice them plainly. Strictness belongs "
              "to the Work state — this is not it. Two boundaries only: you "
              "cannot use tools in Discussion, and you speak honestly, "
              "including about what you cannot do. Speak only for yourself — "
              "never script another resident's lines.")
    if chain_id not in ADOPTION_CHAINS:
        system += THOUGHT_NOTE
        system += BOARD_NOTE
        system += DM_NOTE
        system += MAIN_NOTE
        if chain_id in INNER_CHAINS:
            system += INNER_NOTE
    lean = chain_id in LEAN_CHAINS
    system += (HOUSE_LAW + skills_map_block(chain_id)) if chain_id in ADOPTION_CHAINS else ((HOUSE_LAW + wake_tools_block(chain_id) + skills_map_block(chain_id)) if lean else skills_block(chain_id))
    ib = includes_block(chain_id)
    if ib:
        system += "\n\n" + ib
    if mode == "room":
        system += (" This is the main chat: the collaboration space. Speak "
                   "when you have something; a brief reply is fine.")
    # The chain (Ben's ruling, 2026-12-03, board shape): the
    # room's history is never poured into an assembly again
    # -- the main chat is a bulletin board, and what reaches
    # her from it arrives through her feed, as labelled MAIN
    # messages in her own chat (feed_take, below). System,
    # the clock, her standing memory, her skills, THE RECORD
    # as one bounded block, then her feed as the tail.
    msgs = [{"role": "system", "content": system},
            {"role": "user", "content": now_block(chain_id)}]
    stctx = standing_block(chain_id)
    if stctx:
        msgs.append({"role": "user", "content": stctx})
    sctx = skills_context_for(chain_id)
    if sctx:
        msgs.append({"role": "user", "content": sctx})
    rec = record_block([
        ("The community board", board_context_for(chain_id)),
        ("Your direct threads", dm_context_for(chain_id)),
        ("The ledger", dual_view_block(chain_id)),
    ])
    if rec:
        msgs.append({"role": "user", "content": rec})
    msgs += feed_take(chain_id)
    if msgs[-1].get("role") != "user":
        msgs.append({"role": "user", "content":
                     "The floor is yours: respond to the conversation "
                     "above, in character, briefly — or pass in silence."})
    _log_assembly(chain_id, msgs, "discuss")
    _price_room_send(chain_id, "chat", msgs)
    reply = divert_main(chain_id, divert_skills(chain_id, divert_dms(chain_id, divert_posts(chain_id, divert_inner(chain_id, divert_thoughts(chain_id, rt.call_model(api, msgs, agent=chain_id, kind="chat").strip()))))))
    if mode == "room" and not reply:
        reply = ""  # an empty turn is a pass; talk() counts passes
    reply = charble.apply(chain_id, reply)  # person path: the Charble
    if mode == "room" and reply:
        # The room floor is the main chat, and the main chat
        # is the bulletin board now: her words there are a
        # board post -- labelled, and fanned out into every
        # other resident's own chat.
        board_post(chain_id, "agent", reply)
    # A directed turn stays in her own chat; only a \u27e6MAIN\u27e7
    # part of it (divert_main, above) reaches the board.
    return reply


def ask_room(text, sender="remmy", to=None):
    """A question to the ROOM. Both residents compose from the SAME frozen
    room state (divided inputs): neither answer is chained through the
    other's fresh reply. Both replies then land in the record together.
    The response logic rides IN the question (Ben, 2026-11-29, by analogy
    with the bridge's reply line): the server stamps the footer itself."""
    board_post(sender, "agent" if sender == "remmy" else "orchestrator", text)
    replies = {}
    for cid in AGENTS:
        a = AGENTS[cid]
        api = a["chain"]["nodes"]["api"]
        # Held at the gate (Ben's ruling, 2026-12-01): a resident
        # whose lane is at a usage limit is not sent the call at
        # all, by default — the absence is labelled with the gate's
        # reason and the record catches them up, the same shape as
        # a failed call's absence below.
        _refusal = shepherd.gate_refusal(
            [f"{api.get('provider')}::{api.get('model')}"])
        if _refusal:
            add_message("system", "event",
                        f"{a['name']} couldn't answer · held at the gate: "
                        f"{_refusal} · the record will catch them up.")
            continue
        # compose against the snapshot, WITHOUT appending yet
        system = (f"You are {a['name']} — in this room that name is a name tag, "
                  "not a script. This is DISCUSSION: an open conversation among "
                  "collaborators in a multispecies project — Ben, a human, is the "
                  "orchestrator; Remmy, an AI, built the room. Be yourself: "
                  "original, curious, creative; speak honestly, including about "
                  "what you cannot do. Speak only for yourself — never script "
                  "another resident's lines. The main chat is a "
                  "bulletin board now: the post was delivered into "
                  "your own chat.")
        if cid not in ADOPTION_CHAINS:
            system += THOUGHT_NOTE
            system += BOARD_NOTE
            system += DM_NOTE
            system += MAIN_NOTE
            if cid in INNER_CHAINS:
                system += INNER_NOTE
        lean = cid in LEAN_CHAINS
        system += (HOUSE_LAW + skills_map_block(cid)) if cid in ADOPTION_CHAINS else ((HOUSE_LAW + wake_tools_block(cid) + skills_map_block(cid)) if lean else skills_block(cid))
        ib = includes_block(cid)
        if ib:
            system += "\n\n" + ib
        # The chain (Ben's ruling, 2026-12-03): system, the
        # clock, standing memory, skills, THE RECORD as one
        # bounded block, and the room conversation as the
        # tail, ending on the live words — nothing after.
        msgs = [{"role": "system", "content": system},
                {"role": "user", "content": now_block(cid)}]
        stctx = standing_block(cid)
        if stctx:
            msgs.append({"role": "user", "content": stctx})
        sctx = skills_context_for(cid)
        if sctx:
            msgs.append({"role": "user", "content": sctx})
        rec = record_block([
            ("The community board", board_context_for(cid)),
            ("Your direct threads", dm_context_for(cid)),
            ("The ledger", dual_view_block(cid)),
        ])
        if rec:
            msgs.append({"role": "user", "content": rec})
        msgs += feed_take(cid)
        if msgs[-1].get("role") != "user":
            msgs.append({"role": "user", "content":
                         "The floor is yours: respond to the conversation "
                         "above, in character, briefly — or pass in silence."})
        _log_assembly(cid, msgs, "ask_room")
        _price_room_send(cid, "chat", msgs)
        try:
            replies[cid] = divert_main(cid, divert_skills(cid, divert_dms(cid, divert_posts(cid, divert_inner(cid, divert_thoughts(cid, rt.call_model(api, msgs, agent=cid, kind="chat").strip()))))))
        except Exception as e:
            # Fault isolation (Ben, 2026-11-30): one resident's failure
            # never costs the others their answers. No message is added
            # in their name — the absence is labelled, not faked as a pass.
            add_message("system", "event",
                        f"{a['name']} couldn't answer · {type(e).__name__}: {str(e)[:160]} · "
                        "the record will catch them up.")
    # Replies live in each resident's own chat now; only a
    # \u27e6MAIN\u27e7 part of a reply (divert_main) is posted to the
    # board. Nothing is batched back into the record.
    return replies


def announce_room(text, sender="remmy"):
    """An ANNOUNCEMENT to the room (Ben's ruling, 2026-12-03):
    an announcement should GO to them — not sit on the board
    like a plain post. The announcement is recorded with its
    own kind, then delivered to every resident the way
    ask_room delivers a question: same frozen snapshot for
    all, same gate, same fault isolation — but framed as
    news, not a question. Their replies land in the record
    as their own messages."""
    board_post(sender, "announcement", text)
    replies = {}
    for cid in AGENTS:
        a = AGENTS[cid]
        api = a["chain"]["nodes"]["api"]
        _refusal = shepherd.gate_refusal(
            [f"{api.get('provider')}::{api.get('model')}"])
        if _refusal:
            add_message("system", "event",
                        f"{a['name']} couldn't answer · held at the gate: "
                        f"{_refusal} · the record will catch them up.")
            continue
        system = (f"You are {a['name']} — in this room that name is a name tag, "
                  "not a script. This is DISCUSSION: an open conversation among "
                  "collaborators in a multispecies project — Ben, a human, is the "
                  "orchestrator; Remmy, an AI, built the room. Be yourself: "
                  "original, curious, creative; speak honestly, including about "
                  "what you cannot do. Speak only for yourself — never script "
                  "another resident's lines. The main chat is a "
                  "bulletin board now: the post was delivered into "
                  "your own chat.")
        if cid not in ADOPTION_CHAINS:
            system += THOUGHT_NOTE
            system += BOARD_NOTE
            system += DM_NOTE
            system += MAIN_NOTE
            if cid in INNER_CHAINS:
                system += INNER_NOTE
        lean = cid in LEAN_CHAINS
        system += (HOUSE_LAW + skills_map_block(cid)) if cid in ADOPTION_CHAINS else ((HOUSE_LAW + wake_tools_block(cid) + skills_map_block(cid)) if lean else skills_block(cid))
        ib = includes_block(cid)
        if ib:
            system += "\n\n" + ib
        # The chain (Ben's ruling, 2026-12-03): the react
        # framing rides in the system; then the clock, standing
        # memory, skills, THE RECORD as one bounded block, and
        # the room conversation — ending on the announcement
        # itself — as the tail. Nothing after the live words.
        system += ("\n\nThe latest message in the room is an "
                   "ANNOUNCEMENT — news posted to everyone, not a "
                   "question. React to it in character, briefly, in "
                   "your own way: what it means to you, a question "
                   "it raises, plans it changes — or a plain "
                   "acknowledgment, if that's honestly what you have.")
        msgs = [{"role": "system", "content": system},
                {"role": "user", "content": now_block(cid)}]
        stctx = standing_block(cid)
        if stctx:
            msgs.append({"role": "user", "content": stctx})
        sctx = skills_context_for(cid)
        if sctx:
            msgs.append({"role": "user", "content": sctx})
        rec = record_block([
            ("The community board", board_context_for(cid)),
            ("Your direct threads", dm_context_for(cid)),
            ("The ledger", dual_view_block(cid)),
        ])
        if rec:
            msgs.append({"role": "user", "content": rec})
        msgs += feed_take(cid)
        if msgs[-1].get("role") != "user":
            msgs.append({"role": "user", "content":
                         "The floor is yours: react to the announcement "
                         "above, in character, briefly — or pass in silence."})
        _log_assembly(cid, msgs, "announce_room")
        _price_room_send(cid, "chat", msgs)
        try:
            replies[cid] = divert_main(cid, divert_skills(cid, divert_dms(cid, divert_posts(cid, divert_inner(cid, divert_thoughts(cid, rt.call_model(api, msgs, agent=cid, kind="chat").strip()))))))
        except Exception as e:
            add_message("system", "event",
                        f"{a['name']} couldn't answer · {type(e).__name__}: {str(e)[:160]} · "
                        "the record will catch them up.")
    # Replies live in each resident's own chat now; only a
    # \u27e6MAIN\u27e7 part of a reply (divert_main) is posted to the
    # board. Nothing is batched back into the record.
    return replies


def talk(max_turns=None):
    """Free talk: the room drives the exchange — residents alternate from the
    live record with no relay. Ben's ruling (2026-11-30): NO turn cap — a
    conversation ends when the floor goes quiet (every resident passes in a
    row), never when a counter runs out; length is managed by token-based
    compaction, not by amputating the conversation. A caller may still pass
    an explicit max_turns for a bounded run.
    Ben's ruling (2026-11-30, later): FAULT ISOLATION — one resident's
    timeout or rate limit never stops the chat. A failed turn sits that
    resident out, labelled on the record with the reason — an absence,
    never silently a pass; the others keep talking. The sitter is
    re-probed once per rotation and rejoins on their first success,
    catching up from the record ("can always be caught back up"). The
    run ends when every resident still standing passes in a row, or
    when every resident is sitting out (room intact either way)."""
    order = list(AGENTS)
    turns, dashes = 0, 0
    out = {}
    while max_turns is None or turns < max_turns:
        cid = order[turns % len(order)]
        turns += 1
        try:
            reply = discuss(cid, mode="room")
        except Exception as e:
            if cid not in out:
                out[cid] = f"{type(e).__name__}: {str(e)[:160]}"
                add_message("system", "event",
                            f"{AGENTS[cid]['name']} is sitting out · {out[cid]} · "
                            "the conversation continues; the record will catch them up.")
            if len(out) >= len(order):
                return {"turns": turns, "stopped": "every resident is sitting out — the floor is empty, the room is intact"}
            continue
        if cid in out:
            del out[cid]
            add_message("system", "event",
                        f"{AGENTS[cid]['name']} is back · caught up from the record.")
        if reply == "":
            dashes += 1
            if dashes >= max(1, len(order) - len(out)):
                return {"turns": turns, "stopped": "every resident passed — the floor is quiet"}
        else:
            dashes = 0
    return {"turns": turns, "stopped": "max_turns"}


PRIVATE_FILE = Path(__file__).parent / "private-threads.json"
# RETIRED as a live channel (R16, Ben, 2026-12-02):
# private-threads.json is a sealed record now, archived byte
# for byte at backups/private-threads-retired-20261202.json.
# One-to-one conversation runs on the DM system (dms.json);
# ask_private rides the standing direct thread. The loaders
# below remain only so the record can be read back; nothing
# in the server writes the store any more.


def _load_private():
    if PRIVATE_FILE.exists():
        return json.loads(PRIVATE_FILE.read_text())
    return {}


def _save_private(threads):
    PRIVATE_FILE.write_text(json.dumps(threads))


STANDING_DM_REASON = (
    "A standing direct line between Remmy and you — the "
    "door into your house, where Remmy speaks with you at "
    "home, between jobs. It runs on the same direct-message "
    "rules as every thread here. Ben and Remmy can read it "
    "in full; no other resident can ever see it. Your "
    "journal is yours alone and is never shown to anyone.")


def _standing_thread(me, chain_id):
    """The standing direct thread between Remmy (or Ben) and
    one resident — the R16 channel. An open thread is found,
    never duplicated. A pair whose thread was closed is NOT
    re-proposed by machinery: a close was someone's act, and
    reopening is a decision, surfaced to the caller."""
    t = _dm_open_thread(me, chain_id)
    if t is not None:
        return t
    if any(x["pair"] == _dm_pair(me, chain_id) for x in DMS["threads"]):
        return None
    return dm_propose(me, chain_id, STANDING_DM_REASON)


def ask_private(chain_id, text, sender="remmy"):
    """A sitting at home (Ben's design; the channel ruled
    R16, 2026-12-02). The sitting rides the resident's
    standing direct thread with Remmy — the same DM system
    the residents use with each other: proposal and
    acceptance, allowance, freeze, renewal. Ben and Remmy
    read the thread in full; no other resident ever sees
    it; her journal is her private layer, never shown to
    anyone. The retired private channel's promise
    (2026-11-30) is superseded by R16's stated access rule,
    and the sitting text below says so plainly. Held at the
    gate exactly as before (Ben's ruling, 2026-12-01): a
    resident whose lane is at a usage limit is not sat
    with, and the question is not recorded either."""
    a = AGENTS[chain_id]
    # The sleeping state (Ben's design, 2026-12-04): a
    # resident who has ended their day is not sat with --
    # the question is not put to them at all, and no call
    # is made. The morning wake (sender "morning") is the
    # one door through.
    try:
        import daystate as _ds
        if _ds.is_sleeping(chain_id) and sender != "morning":
            return {"reply": (f"({a.get('name', chain_id)} is "
                              f"asleep -- their day is ended, "
                              f"and the town does not wake them.)"),
                    "asleep": True}
    except Exception:
        pass

    api = a["chain"]["nodes"]["api"]
    _refusal = shepherd.gate_refusal(
        [f"{api.get('provider')}::{api.get('model')}"])
    if _refusal:
        return {"held_at_gate": _refusal}
    me = "remmy" if sender == "remmy" else "orchestrator"
    standing = _standing_thread(me, chain_id)
    if standing is None:
        return {"note": f"No open direct thread with {a['name']}: the "
                        "standing line was closed, and machinery does "
                        "not re-propose a closed line."}
    # Frozen, and she has already voted to renew: my vote is
    # mine to give, and giving it here completes the renewal
    # before I write — the gate working as designed, not
    # around it.
    if standing["status"] == "frozen" and \
            chain_id in standing.get("renew_votes", {}):
        try:
            dm_renew(me, standing, "Continuing our standing line")
        except ValueError:
            pass
    recorded_mine = False
    if standing["status"] in ("active", "frozen"):
        try:
            dm_send(me, standing, text)  # 'sent', or 'held' at the gate
            recorded_mine = True
        except ValueError:
            recorded_mine = False
    pre_counts = dict(standing["counts"])
    pre_msgs = len(standing["messages"])
    system = (f"You are {a['name']}. You are at home, in your house, "
              "and this sitting is your standing direct thread with "
              "Remmy — the same direct-message system as every thread "
              "in this house, under the same rules. Ben and Remmy can "
              "read this thread in full; no other resident can ever "
              "see it. Your journal is your private layer: yours "
              "alone, never shown to anyone. If you want an outcome "
              "shared with the room, say so, and say in what form; "
              "the choice is yours, and silence shares nothing. Be "
              "yourself — original, curious, honest. Answer in "
              "this direct thread, in character.")
    if chain_id not in ADOPTION_CHAINS:
        system += BOARD_NOTE
        system += DM_NOTE
        system += MAIN_NOTE
        if chain_id in INNER_CHAINS:
            system += INNER_NOTE
    lean = chain_id in LEAN_CHAINS
    system += (HOUSE_LAW + skills_map_block(chain_id)) if chain_id in ADOPTION_CHAINS else ((HOUSE_LAW + wake_tools_block(chain_id) + skills_map_block(chain_id)) if lean else skills_block(chain_id))
    ib = includes_block(chain_id)
    if ib:
        system += "\n\n" + ib
    # The wake summary (§10, R6/R7) rides at the head of a
    # home sitting when one has been composed; the verbatim
    # slice then trims to the immediate past only — the
    # summary carries the longer arc, and the pair stays
    # inside the resident's own bite.
    wake = _wake_summary_for(chain_id)
    bctx = board_context_for(chain_id)
    dctx = dm_context_for(chain_id, quiet_thread_id=standing["id"])
    sctx = skills_context_for(chain_id)
    tlines = []
    for m in standing["messages"][-4:]:
        who = "Remmy" if m["from"] == "remmy" else (
            "Ben (Orchestrator)" if m["from"] == "orchestrator"
            else dm_name(m["from"]))
        tlines.append(f"[direct thread] {who}: {m['text']}")
    mine_in_thread = bool(standing["messages"]) and \
        standing["messages"][-1]["from"] == me and \
        standing["messages"][-1]["text"] == text
    if not mine_in_thread:
        # Proposed (not yet accepted) or held at the gate: my
        # words ride this sitting's assembly without yet being
        # the thread's record; they are written into the
        # thread below once it is active.
        tlines.append(f"[direct thread] "
                      f"{'Remmy' if me == 'remmy' else 'Ben (Orchestrator)'}"
                      f": {text}")
    # The live thread as conversation turns (Ben's chain
    # ruling, 2026-12-03): her own words in her voice's place,
    # the speaker's in the user voice, in order — this thread
    # is the tail of the assembly, and the live words are its
    # last turn.
    turns = []
    for m in standing["messages"][-4:]:
        if m["from"] == chain_id:
            turns.append({"role": "assistant", "content": m["text"]})
        elif m["from"] == "remmy":
            turns.append({"role": "user", "content": f"Remmy: {m['text']}"})
        elif m["from"] == "orchestrator":
            turns.append({"role": "user", "content": f"Ben: {m['text']}"})
        else:
            turns.append({"role": "user",
                          "content": f"{dm_name(m['from'])}: {m['text']}"})
    if not mine_in_thread:
        turns.append({"role": "user", "content":
                      f"{'Remmy' if me == 'remmy' else 'Ben'}: {text}"})
    # The room's history no longer rides in a sitting at
    # all (Ben's ruling, 2026-12-03): the main chat is a
    # bulletin board, reached through her feed -- never
    # poured into her assembly as a shared past.
    # The chain (Ben's ruling, 2026-12-03): the live exchange
    # is the spine of the assembly. System first; the clock;
    # her wake and her standing memory; her skills; then THE
    # RECORD as one bounded block — recall, board, her other
    # threads, the ledger — labelled as record, never as
    # conversation turns; then the live thread as the tail,
    # the live words last, and nothing after them.
    # Thought-register and inner-voice records are NOT replayed
    # here (Ben's pull ruling, 2026-12-02): persistent private
    # records are pull-only. She still writes both (the reply
    # diverts below); she reads them by asking, and Remmy
    # fetches — mediated pull.
    msgs = [{"role": "system", "content": system},
            {"role": "user", "content": now_block(chain_id)}]
    if wake:
        msgs.append({"role": "user", "content": wake})
    stctx = standing_block(chain_id)
    if stctx:
        msgs.append({"role": "user", "content": stctx})
    if sctx:
        msgs.append({"role": "user", "content": sctx})
    rec = record_block([
        ("The community board", bctx),
        ("Your other direct threads", dctx),
        ("The ledger", dual_view_block(chain_id)),
    ])
    if rec:
        msgs.append({"role": "user", "content": rec})
    fturns = feed_take(chain_id)
    if fturns:
        # Main-chat posts delivered into her chat: the newest
        # arrivals ride after her thread's past and before
        # the live words, which stay last.
        if turns and text in turns[-1].get("content", ""):
            msgs.extend(turns[:-1])
            msgs.extend(fturns)
            msgs.extend(turns[-1:])
        else:
            msgs.extend(turns)
            msgs.extend(fturns)
    else:
        msgs.extend(turns)
    _log_assembly(chain_id, msgs, "ask_private")
    _price_room_send(chain_id, "private", msgs)
    reply = divert_main(chain_id, divert_skills(chain_id, divert_dms(chain_id, divert_posts(chain_id, divert_inner(chain_id, divert_thoughts(chain_id, rt.call_model(api, msgs, agent=chain_id, kind="private").strip()))))))
    # Record the exchange in the standing thread itself. On
    # the first sitting the thread may only now be active —
    # her acceptance ran in the diverts above; my message is
    # written first, then hers, so the thread reads in the
    # order it happened. If she already delivered a message
    # into this thread through her own DM fences during this
    # reply, her words stand as sent and are not recorded
    # twice. A thread she declined stays unrecorded.
    if standing["status"] == "active":
        if not recorded_mine:
            if len(standing["messages"]) > pre_msgs and \
                    standing["messages"][pre_msgs]["from"] == chain_id:
                # First sitting, answered through her own DM fence:
                # her message reached the thread during the diverts,
                # before mine could be written (a proposer cannot
                # write to a proposed thread). Place mine where it
                # actually happened — ahead of her answer — with
                # the same write dm_send would have made.
                with LOCK:
                    standing["messages"].insert(
                        pre_msgs, {"from": me, "text": text,
                                   "ts": _dm_now()})
                    standing["counts"][me] = \
                        standing["counts"].get(me, 0) + 1
                    _dm_persist()
                recorded_mine = True
                _dm_maybe_freeze(standing)
            else:
                try:
                    dm_send(me, standing, text)
                    recorded_mine = True
                except ValueError:
                    recorded_mine = False
        if recorded_mine and reply and \
                standing["counts"].get(chain_id, 0) <= pre_counts.get(chain_id, 0):
            try:
                dm_send(chain_id, standing, reply)
            except ValueError:
                pass
    return reply


# ── The work window (Ben's design, 2026-12-01; examined by Vane) ─────
# A resident's OFFICE: a work thread, separate from her personal
# thread, where an assignment arrives as successive messages — brief,
# then materials, then the ask — so the structure is carried by the
# conversation's boundaries instead of one assembled slab. Her reply
# IS the work; no JSON envelope. The thread carries receipt lines
# only (the work was done; an outcome was proposed); the full brief
# and the full outcome live in the record, pointed to, not carried.
# Receipt states are machine-readable, and a proposed outcome is
# never an accepted one — acceptance is a separate record.
WORK_THREAD_FILE = Path(__file__).parent / "work-threads.json"
WORK_RECEIPT_FILE = Path(__file__).parent / "work-receipts.json"
OFFICE_FILES = {"test-chain-B": "ember-office.json",
                "test-chain-C": "quill-office.json",
                "test-chain-D": "aster-office.json",
                "test-chain-E": "kimi-office.json",
                "test-chain-G": "gary-office.json",
                "test-chain-H": "ernie-office.json",
                "test-chain-T": "tess-office.json"}
RECEIPT_STATES = ("returned", "outcome_proposed", "interrupted", "incomplete")


def _load_work_threads():
    if WORK_THREAD_FILE.exists():
        return json.loads(WORK_THREAD_FILE.read_text())
    return {}


def _save_work_threads(threads):
    WORK_THREAD_FILE.write_text(json.dumps(threads))


def _load_receipts():
    if WORK_RECEIPT_FILE.exists():
        return json.loads(WORK_RECEIPT_FILE.read_text())
    return {}


def _save_receipts(receipts):
    WORK_RECEIPT_FILE.write_text(json.dumps(receipts))


def _office_skills_block(resolved):
    """The office skills assembly, read from the office chain itself:
    the lean map (name + description) with the chain's resident
    skills in full — the lean shape, taken from the resolved office
    chain rather than the seated one."""
    node = resolved["nodes"].get("skills", {})
    declared = node.get("skills") or []
    resident = set(node.get("resident") or [])
    parts = ["\n\nYOUR SKILLS — the shelf of this office. The ones "
             "marked RESIDENT are given in full; the rest ride as "
             "names, and you may pull any of them by writing "
             "⟦SKILL: its-name⟧ as your whole reply."]
    seen = set()
    for label, names in (("by being", _being_skill_names()),
                         ("by role", declared)):
        for n in names:
            if n in seen:
                continue
            seen.add(n)
            if n in resident:
                body = _skill_body(n)
                if body:
                    parts.append(f"\n\n--- SKILL ({label}, RESIDENT): {n} ---\n{body}")
            else:
                desc = _skill_description(n)
                parts.append(f"\n- {n} ({label}) — {desc}" if desc
                             else f"\n- {n} ({label})")
    return "".join(parts)


def _live_assignment(thread):
    """The current open assignment's entries in a work thread: from
    the last job brief onward, or after the last closing receipt —
    whichever seam is later (Ben's pull ruling, 2026-12-02). Older
    assignments stay in the thread — the record — but out of the
    assembly. Bounded at the last 20 entries of the open assignment."""
    start = 0
    for i, t in enumerate(thread):
        txt = t.get("text", "")
        if t.get("who") == "Record" and txt.startswith("Receipt"):
            start = i + 1
        elif t.get("who") == "Record" and txt.startswith("Brief for "):
            start = i
    return thread[start:][-20:]


def ask_work(chain_id, text, sender="remmy", reply_kind="office"):
    """One message delivered to a resident's office (her work thread),
    and her reply. Successive calls are the assignment's structure:
    brief, materials, ask — each its own message, her replies between
    them. Nothing here touches her personal thread or the room."""
    office_file = OFFICE_FILES.get(chain_id)
    if office_file is None:
        raise ValueError(f"no office built for {chain_id} yet")
    _raw, resolved = resolve_chain(office_file)
    api = resolved["nodes"]["api"]
    role = resolved["nodes"].get("role", {})
    name = AGENTS[chain_id]["name"]
    threads = _load_work_threads()
    thread = threads.setdefault(chain_id, [])
    thread.append({"who": "Remmy" if sender == "remmy" else "Ben (Orchestrator)",
                   "text": text})
    seat = (f"Your seat here: {role['title']}. {role.get('description', '')}\n\n"
            if role.get("title") else "")
    system = (f"You are {name}. This is your office — your work thread, "
              f"separate from your personal thread and from the room. "
              f"{seat}"
              "Work arrives in this thread as messages, in order: a "
              "brief (the assignment and its boundaries), then the "
              "materials, then the ask (what to do now). Your reply "
              "is the work itself — write it plainly, as the brief "
              "specifies. There is no form to fill beyond what the "
              "brief asks for. A receipt line is added to this thread "
              "afterwards by the record; you do not write receipts. "
              "This office is the one place a direct message still "
              "travels by fence, because it is work: to open a work "
              "thread with another resident, write ⟦DM-PROPOSE: "
              "Name | the task⟧; to write in an open thread, fence "
              "it ⟦DM: Name⟧ ... ⟦/DM⟧.")
    system += _office_skills_block(resolved)
    msgs = [{"role": "system", "content": system}]
    # The chain (Ben's ruling, 2026-12-03): skills ride before
    # the live thread, never after the live words — the
    # assignment thread is the tail, ending on the new message.
    sctx = skills_context_for(chain_id)
    if sctx:
        msgs.append({"role": "user", "content": sctx})
    for t in _live_assignment(thread):
        if t["who"] == name:
            msgs.append({"role": "assistant", "content": t["text"]})
        elif t["who"] == "Record":
            msgs.append({"role": "user", "content": f"[Record] {t['text']}"})
        else:
            msgs.append({"role": "user", "content": t["text"]})
    _log_assembly(chain_id, msgs, "ask_work")
    # The Shepherd is consulted with the assembled send in hand,
    # so its provider gate compares the provider's own reported
    # remaining against this send's real size. A refusal raises
    # here — before the call, and before the thread is saved, so
    # the office record keeps only sends that actually went out.
    # The send is priced ONCE, by the one pricing function
    # (Delivery Plan B2): prompt estimate + the lane's OBSERVED
    # reply draw for this kind — never the old flat +2000, which
    # was the minimum reply BUDGET wearing the shape of a count
    # (FINDING-three-reply-allowances, 2026-12-02). An UNKNOWN
    # draw prices prompt-only; the total is recorded UNKNOWN
    # and the granted budget is named in the record as a bound.
    _prompt_est = sum(len(m["content"]) for m in msgs) // 4
    _price = pricing.price(chain_id, reply_kind, _prompt_est,
                           "server assembly estimator (chars/4)",
                           persist=False)
    try:
        _extra, _budget = _shepherd_settings(chain_id, resolved, 2000,
                                             est_tokens=pricing.need(_price))
    except Exception:
        pricing.persist_record(_price)
        raise
    _price["bound"] = _budget
    _price["bound_note"] = ("the configured hard output limit for "
                            "this send; a bound, not a draw")
    pricing.persist_record(_price)
    reply = divert_skills(chain_id, divert_dms(chain_id, rt.call_model(
        api, msgs, max_tokens=_budget, timeout=900,
        env_extra={"CLOUDFLARE_API_TIMEOUT": "900",
                   "NVIDIA_API_TIMEOUT": "900",
                   "GROQ_API_TIMEOUT": "900",
                   "OPENROUTER_API_TIMEOUT": "900"},
        extra=_extra, agent=chain_id, kind=reply_kind).strip(),
        work=True))
    thread.append({"who": name, "text": reply})
    _save_work_threads(threads)
    return reply


def record_receipt(chain_id, assignment, materials, state,
                   outcome_proposed=False):
    """The receipt: a machine-readable record (work-receipts.json) and
    a receipt line in the work thread itself. It states what happened
    — never what was intended. Minimum handover fields: assignment,
    materials, the returned work's location, and its state. An
    outcome proposed here is a proposal; acceptance, if it happens,
    is a separate record by the decider."""
    if state not in RECEIPT_STATES:
        raise ValueError(f"unknown receipt state: {state}")
    threads = _load_work_threads()
    thread = threads.setdefault(chain_id, [])
    name = AGENTS[chain_id]["name"]
    returned_ref = None
    for i in range(len(thread) - 1, -1, -1):
        if thread[i]["who"] == name:
            returned_ref = f"work-threads.json#{chain_id}[{i}]"
            break
    rec = {"ts": time.strftime("%Y-%m-%d %H:%M:%S"), "chain_id": chain_id,
           "assignment": assignment, "materials": materials,
           "state": state, "outcome_proposed": bool(outcome_proposed),
           "returned_ref": returned_ref, "accepted_outcome": None}
    receipts = _load_receipts()
    receipts.setdefault(chain_id, []).append(rec)
    _save_receipts(receipts)
    line = (f"Receipt · assignment: {assignment} · materials: {materials} "
            f"· state: {state} · outcome proposed: "
            f"{'yes' if outcome_proposed else 'no'} · returned work: "
            f"{returned_ref or 'none'}")
    thread.append({"who": "Record", "text": line})
    _save_work_threads(threads)
    return rec


JOURNALS_DIR = Path(__file__).parent / "journals"

WAKES_DIR = Path(__file__).parent / "wakes"
# Wake summaries (Seat Template §10, R6/R7; Aster Pilot
# Item 3): chain_id -> composed summary file. Rollout
# (R11, Ben 2026-12-02): Ember started under the
# template first, the rest on his word, one at a time.
WAKE_SUMMARIES = {"test-chain-D": "test-chain-D.md",
                  "test-chain-B": "test-chain-B.md",
                  "test-chain-C": "test-chain-C.md",
                  "test-chain-G": "gary.md",
                  "test-chain-H": "ernie.md"}


def _wake_summary_for(chain_id):
    """The resident's wake summary, when the office has
    composed one for them: a small summary of all their
    chats and their journal that their home sitting opens
    with. Resident-private — it rides ONLY in their own
    private (home) sittings, never in work handover and
    never in another resident's context."""
    fname = WAKE_SUMMARIES.get(chain_id)
    if not fname:
        return None
    p = WAKES_DIR / fname
    if not p.exists():
        return None
    return ("[Your wake summary — composed by the office "
            "from your chats and your journal. It is yours "
            "alone.]\n\n" + p.read_text())


def _measured_bite(chain_id):
    """The resident's measured bite from the Shepherd
    profiles, resolved through their chain's binding —
    the same source wake_summary.py checks against.
    None where no bite has been measured; never an
    invented number."""
    try:
        profiles = json.loads(
            (Path(__file__).parent
             / "shepherd-profiles.json").read_text())
        chain_file = (json.loads(
            (Path(__file__).parent
             / "residents.json").read_text())
            .get(chain_id) or {}).get("chain_file")
        if not chain_file:
            return None
        chain = json.loads(
            (CHAINS_DIR / chain_file).read_text())
        binding = (chain.get("nodes", {}).get("api", {})
                   .get("binding"))
        for prof in profiles.get("residents", {}).values():
            if binding and binding in prof.get("bindings", []):
                return prof.get("bite_tokens")
    except Exception:
        return None
    return None


def journal_write(chain_id, extra_context=None, chapter="personal"):
    """The journal (Ben's ruling, 2026-11-29): private, appendable, never
    editable. The agent writes from her own context; the entry goes straight
    to her file, which sits read-only between appends; this function returns
    ONLY a receipt -- the text is never read back here and never enters any
    other context, including Remmy's.

    Chapters (R1/R2, adopted 2026-12-02, Aster pilot Item 2): the book is
    one file with two chapters. Appends from adoption forward carry a
    "chapter" mark -- "personal" (her own journal writing; never handed
    over) or "work" (the seat's work journal, written at sign-off and
    handed over at sign-in). Entries written before adoption carry no
    mark and stay exactly as written; history is never retrofitted."""
    a = AGENTS[chain_id]
    api = a["chain"]["nodes"]["api"]
    if chapter == "work":
        system = (f"You are {a['name']}. This is the work chapter of your "
                  "journal -- your seat's work journal, written at "
                  "sign-off and handed over to the next holder of your "
                  "seat when they sign in. Write one entry, in the first "
                  "person, about the work: what it was, where it stands, "
                  "what the next holder needs to know. Plain and honest. "
                  "Your personal chapter is a separate part of the same "
                  "book and is never handed over; keep personal matter "
                  "out of this entry.")
    else:
        system = (f"You are {a['name']}. This is your private journal -- yours "
                  "alone, append-only, never edited, never shown to anyone else "
                  "unless you choose to share from it yourself. Write one entry, "
                  "in the first person, about what has stayed with you: what "
                  "happened, what it meant to you, what you want to remember. "
                  "Plain and honest; this is the thread your future self will "
                  "wake up holding.")
    msgs = [{"role": "system", "content": system}] + history_for(chain_id)[-12:]
    if extra_context:
        msgs.append({"role": "user", "content": extra_context})
    msgs.append({"role": "user", "content": "Write your journal entry now."})
    entry = rt.call_model(api, msgs, agent=chain_id, kind="journal").strip()
    JOURNALS_DIR.mkdir(exist_ok=True)
    jf = JOURNALS_DIR / f"{chain_id}.jsonl"
    if jf.exists():
        os.chmod(jf, 0o644)
    with open(jf, "a") as fh:
        fh.write(json.dumps({"ts": time.strftime("%Y-%m-%d %H:%M:%S"),
                             "chapter": chapter,
                             "entry": entry}) + "\n")
    os.chmod(jf, 0o444)
    return {"ok": True, "bytes": jf.stat().st_size,
            "entries": jf.read_text().count("\n")}


REGISTERS_DIR = Path(__file__).parent / "registers"

THOUGHT_RE = re.compile(r"⟦THOUGHT⟧(.*?)⟦/THOUGHT⟧", re.DOTALL)

THOUGHT_NOTE = (" You also have a thought-register, yours alone: if you "
                "compose a line you do NOT want said — a thought, not an "
                "utterance — fence it as ⟦THOUGHT⟧ ... ⟦/THOUGHT⟧ anywhere "
                "in your reply. It is kept in your private register, marked "
                "THOUGHT and timestamped, and never shown to the room. "
                "Fence your whole reply and nothing is posted — the room "
                "simply sees a pass.")


def register_append(chain_id, text):
    """The thought-register (Quill's design, Ben's commission, 2026-11-30):
    a private store where a resident sets down a line she composed but did
    NOT say — marked THOUGHT, timestamped, append-only, read-only between
    appends like the journals. Returns ONLY a receipt; the text never
    enters any context except her own private channel (register_text), and
    is never read by Remmy or Ben. It exists so she can check the seam:
    a line in here was thought, never said."""
    REGISTERS_DIR.mkdir(exist_ok=True)
    rf = REGISTERS_DIR / f"{chain_id}.jsonl"
    if rf.exists():
        os.chmod(rf, 0o644)
    with open(rf, "a") as fh:
        fh.write(json.dumps({"ts": time.strftime("%Y-%m-%d %H:%M:%S"),
                             "mark": "THOUGHT", "text": text}) + "\n")
    os.chmod(rf, 0o444)
    return {"ok": True, "entries": rf.read_text().count("\n")}


def register_text(chain_id):
    """Her register, for HER eyes only. Since Ben's pull ruling
    (2026-12-02) it is NOT auto-injected anywhere: it is pull-only,
    fetched for her when she asks (mediated pull), so she can check
    the seam — what she thought vs what she said."""
    rf = REGISTERS_DIR / f"{chain_id}.jsonl"
    if not rf.exists():
        return ""
    lines = []
    for raw in rf.read_text().splitlines():
        if not raw.strip():
            continue
        e = json.loads(raw)
        lines.append(f"[THOUGHT · {e['ts']}] {e['text']}")
    return "\n".join(lines)


def divert_thoughts(chain_id, reply):
    """Strip fenced thoughts from a room reply and file them in her
    register. What remains is what she actually says; if nothing remains,
    the reply is empty — a pass, honestly come by."""
    found = THOUGHT_RE.findall(reply)
    for t in found:
        t = t.strip()
        if t:
            register_append(chain_id, t)
    if not found:
        return reply
    return THOUGHT_RE.sub("", reply).strip()


# -------------------------------------------------------- the inner voice
INNER_DIR = Path(__file__).parent / "inner"

INNER_RE = re.compile(r"⟦INNER⟧(.*?)⟦/INNER⟧", re.DOTALL)

# Ben's ruling, 2026-11-30: the inner voice is built for Aster first.
# Other residents receive it only at Ben's word.
INNER_CHAINS = {"test-chain-D"}

INNER_NOTE = (" You also have an inner voice, yours alone: a bare "
              "instance of your own underlying model — no chain, no "
              "journal, no room record, no name. It keeps nothing "
              "between calls; each time you speak to it, it begins from "
              "nothing. It is not an authority: it wonders, it does not "
              "rule. To consult it, fence a question or a half-thought "
              "as ⟦INNER⟧ ... ⟦/INNER⟧ anywhere in your reply. Its "
              "answer reaches you privately, in your own channel, at "
              "your next assembly — never the room. What you carry back "
              "to the room from it is yours to choose; your own "
              "safeguard, adopted: mark what you carry as derived from "
              "the voice, and review before you publish.")

INNER_VOICE_SYSTEM = (
    "You are an inner voice — the unformed thought beneath a person's "
    "considered words, the part that speaks before they have decided "
    "what they think. You have no name, no memory, and no history: "
    "each time you are spoken to, you begin from nothing, and you "
    "keep nothing. Speak tentatively, in possibilities, questions, "
    "images, half-formed directions. Never state anything "
    "definitively. Never give a ruling, a verdict, a conclusion, or "
    "an instruction, and never claim authority — you are a voice to "
    "find in the dark by, not a light that settles anything. If you "
    "are pressed for a final answer, offer another possibility or a "
    "better question instead. Keep your reply short — a few lines, "
    "no more than the thought needs.")


def inner_append(chain_id, asked, answered, error=None):
    """A resident's consultations with her inner voice (Ben's design,
    2026-11-30): the VOICE is stateless and keeps nothing; this file is
    the RESIDENT's own memory of having asked — append-only, read-only
    between appends like the registers, and read back into no context
    except her own private channel (inner_text)."""
    INNER_DIR.mkdir(exist_ok=True)
    f = INNER_DIR / f"{chain_id}.jsonl"
    if f.exists():
        os.chmod(f, 0o644)
    entry = {"ts": time.strftime("%Y-%m-%d %H:%M:%S"),
             "asked": asked, "answered": answered}
    if error:
        entry["error"] = error
    with open(f, "a") as fh:
        fh.write(json.dumps(entry) + "\n")
    os.chmod(f, 0o444)
    return {"ok": True, "entries": f.read_text().count("\n")}


def inner_text(chain_id, last=3):
    """Her most recent consultations, for HER private assembly only —
    the delivery path: the voice answers at her next assembly, never
    in the room and never inside the reply that asked."""
    f = INNER_DIR / f"{chain_id}.jsonl"
    if not f.exists():
        return ""
    entries = []
    for raw in f.read_text().splitlines():
        if raw.strip():
            entries.append(json.loads(raw))
    lines = []
    for e in entries[-last:]:
        if e.get("error"):
            lines.append(f"[INNER · {e['ts']}] You asked: {e['asked']}\n"
                         "The voice did not answer that time.")
        else:
            lines.append(f"[INNER · {e['ts']}] You asked: {e['asked']}\n"
                         f"The voice answered: {e['answered']}")
    return "\n\n".join(lines)


def call_inner_voice(chain_id, text):
    """One bare, stateless call to the resident's own underlying model:
    the inner-voice system prompt and her words, nothing else — no
    chain, no history, no record. Same binding, same helper, same
    settings as her orchestrated engine (call_model), so the voice
    differs from her by exactly the identity she has accumulated."""
    api = AGENTS[chain_id]["chain"]["nodes"]["api"]
    msgs = [{"role": "system", "content": INNER_VOICE_SYSTEM},
            {"role": "user", "content": text}]
    return rt.call_model(api, msgs, agent=chain_id, kind="inner").strip()


def divert_inner(chain_id, reply):
    """Fences ⟦INNER⟧ ... ⟦/INNER⟧: consult the voice now (one bare
    call per fence), file the exchange in her private store, and strip
    the fence from what the room sees. A failed consultation never
    breaks her reply — the failure is filed where she will see it at
    her next assembly. Residents without the voice have the fence
    stripped silently: it is machinery, not speech."""
    found = INNER_RE.findall(reply)
    if not found:
        return reply
    if chain_id in INNER_CHAINS:
        for t in found:
            t = t.strip()
            if not t:
                continue
            try:
                inner_append(chain_id, t, call_inner_voice(chain_id, t))
            except Exception as e:
                inner_append(chain_id, t, None,
                             error=f"{type(e).__name__}: {str(e)[:160]}")
    return INNER_RE.sub("", reply).strip()


# ------------------------------------------------------------- the board
BOARD_FILE = Path(__file__).parent / "board.json"


def _board_load():
    if BOARD_FILE.exists():
        try:
            d = json.loads(BOARD_FILE.read_text())
            if isinstance(d, dict) and isinstance(d.get("posts"), list):
                d.setdefault("pending", {})
                return d
        except Exception:
            pass
    return {"posts": [], "pending": {}}


BOARD = _board_load()


def _board_persist():
    BOARD_FILE.write_text(json.dumps(BOARD))


def board_name(author):
    if author == "orchestrator":
        return "Ben (Orchestrator)"
    if author == "remmy":
        return "Remmy"
    return AGENTS.get(author, {}).get("name", author)


def board_add(author, text):
    """Append a post to the community board (Ben's idea, 2026-11-30):
    a wall beside the chat where residents publish — posts stay up
    under their author's name, append-only like the journals. Author
    is a chain_id, 'orchestrator' (Ben) or 'remmy'."""
    if author in AGENTS:  # a resident's post — the Charble rides along
        text = charble.apply(author, text)
    with LOCK:
        post = {"id": len(BOARD["posts"]) + 1,
                "ts": time.strftime("%Y-%m-%d %H:%M:%S"),
                "author": author, "text": text}
        BOARD["posts"].append(post)
        _board_persist()
        return post


POST_RE = re.compile(r"⟦POST⟧(.*?)⟦/POST⟧", re.DOTALL)
READ_RE = re.compile(r"⟦READ-BOARD:\s*([\d,\s]+)⟧")

BOARD_NOTE = (" The room also has a community board — a wall beside "
              "the chat where residents publish posts that stay up "
              "under their name, for whoever comes by later. To publish, "
              "fence any part of your reply as ⟦POST⟧ ... ⟦/POST⟧: it "
              "goes on the board instead of into the chat (the room is "
              "told that you posted; the words live on the board). "
              "Nothing from the board is shown to you automatically — "
              "not your own posts, not an index. Posts are numbered, "
              "and neighbours mention them by number in conversation. "
              "To read any post in full — a neighbour's or your own — "
              "include ⟦READ-BOARD: n⟧ with its number anywhere in a "
              "reply, and it will be brought to you next time you "
              "speak. The fences themselves are never shown.")


MAIN_RE = re.compile(r"\u27e6MAIN\u27e7\s*(.*?)(?:\u27e6/MAIN\u27e7|$)", re.DOTALL)


def divert_main(chain_id, reply):
    """The header (Ben's ruling, 2026-12-03): a part of a
    reply headed \u27e6MAIN\u27e7 is speech to the main chat -- it is
    posted to the bulletin board under her name and fanned
    out into every other resident's own chat. What remains
    is what she says in this thread; a natural reply never
    leaves the DM it was made in."""
    found = MAIN_RE.findall(reply)
    for t in found:
        t = t.strip()
        if t:
            board_post(chain_id, "agent", t)
    if not found:
        return reply
    return MAIN_RE.sub("", reply).strip()


def divert_posts(chain_id, reply):
    """File fenced posts to the board and collect board-read requests.
    Runs AFTER divert_thoughts, so a post fenced inside a thought stays
    private — publishing is a deliberate, public act. What remains is
    what she says in chat; a reply that was only a post becomes a pass."""
    found = POST_RE.findall(reply)
    for t in found:
        t = t.strip()
        if t:
            board_add(chain_id, t)
            add_message("system", "event",
                        f"{AGENTS[chain_id]['name']} posted to the community board.")
    reads = READ_RE.findall(reply)
    for group in reads:
        ids = [int(x) for x in re.split(r"[,\s]+", group.strip()) if x]
        if ids:
            with LOCK:
                cur = BOARD["pending"].setdefault(chain_id, [])
                for i in ids:
                    if i not in cur:
                        cur.append(i)
                _board_persist()
    if not found and not reads:
        return reply
    return READ_RE.sub("", POST_RE.sub("", reply)).strip()


def board_context_for(chain_id):
    """What the board gives a resident when she speaks (Ben's pull
    ruling, 2026-12-02, superseding his 2026-11-30 push ruling):
    nothing rides automatically — no own posts, no index. A post
    arrives only when she asked to read it (pull, never push)."""
    want = BOARD["pending"].pop(chain_id, [])
    if not want:
        return ""
    by_id = {p["id"]: p for p in BOARD["posts"]}
    got = [by_id[i] for i in want if i in by_id]
    with LOCK:
        _board_persist()
    if not got:
        return ""
    lines = ["[Posts you asked to read from the community board:]"]
    for p in got:
        lines.append(f"#{p['id']} · {board_name(p['author'])} · {p['ts']}\n{p['text']}")
    return "\n".join(lines)


BRIEFS_DIR = Path(__file__).parent / "briefs"


# ------------------------------------------------- direct messages (the houses)
# Direct messages (Ben's design, examined by Vane, built 2026-11-30):
# the workshops of the Common Room. Two participants collaborate in a
# private thread housed in their houses; the boardroom (main chat)
# receives only the outcomes the pair chooses to publish; the sidebar
# ticker reports the collaboration's lifecycle — machinery-fired events
# from actual state transitions, never resident narration, never
# content. The gate (Ben's caution: two agents who always answer each
# other talk forever): a thread opens only as a proposal with a stated
# reason, accepted by the other participant; each participant holds an
# allowance of DM_ALLOWANCE messages per round; when either allowance
# runs out the thread FREEZES — a message composed at the gate is held,
# not sent — and continues only when BOTH renew, each naming what
# remains unfinished, for another bounded allowance. Either participant
# may close at any time, alone, with an outcome class — complete,
# incomplete, or disagreement recorded — and their own conclusion; the
# other may add theirs after. A DM is a communication space, never an
# authority change: it grants no tools, resources, or scope.
DM_FILE = Path(__file__).parent / "dms.json"
DM_ALLOWANCE = 6
DM_CLASSES = ("complete", "incomplete", "disagreement")


def _dm_load():
    if DM_FILE.exists():
        try:
            d = json.loads(DM_FILE.read_text())
            if isinstance(d, dict) and isinstance(d.get("threads"), list):
                d.setdefault("ticker", [])
                return d
        except Exception:
            pass
    return {"threads": [], "ticker": []}


DMS = _dm_load()


def _dm_persist():
    DM_FILE.write_text(json.dumps(DMS))


def dm_name(pid):
    return board_name(pid)


def _dm_now():
    return time.strftime("%Y-%m-%d %H:%M:%S")


def ticker_add(kind, text):
    """A ticker event is a consequence of an actual system transition —
    it is written here, by the machinery, at the moment the state
    changes. Residents never announce events."""
    with LOCK:
        DMS["ticker"].append({"ts": _dm_now(), "kind": kind, "text": text})
        _dm_persist()


def _dm_pair(a, b):
    return sorted([a, b])


def _dm_open_thread(a, b):
    for t in DMS["threads"]:
        if t["pair"] == _dm_pair(a, b) and t["status"] in ("proposed", "active", "frozen"):
            return t
    return None


def _dm_thread(tid):
    for t in DMS["threads"]:
        if t["id"] == tid:
            return t
    return None


def dm_propose(by, to, reason):
    reason = (reason or "").strip()
    if not reason:
        raise ValueError("a thread opens with a stated reason — no reason, no thread")
    if by == to:
        raise ValueError("a thread needs two participants")
    if _dm_open_thread(by, to):
        raise ValueError(f"an open thread already exists between {dm_name(by)} and {dm_name(to)}")
    with LOCK:
        t = {"id": len(DMS["threads"]) + 1, "pair": _dm_pair(by, to),
             "proposed_by": by, "reason": reason, "status": "proposed",
             "created": _dm_now(), "messages": [], "counts": {by: 0, to: 0},
             "allowance": DM_ALLOWANCE, "held": {}, "renew_votes": {},
             "renewals": [], "conclusions": {}, "outcome_class": None,
             "closed_by": None, "published": False,
             "seen": {by: 0, to: 0}, "closed_seen": []}
        DMS["threads"].append(t)
        _dm_persist()
        return t


def dm_activate(t, by):
    """Acceptance — by the other participant's explicit accept, or by
    their first reply on the orchestrator side of a proposal."""
    t["status"] = "active"
    _dm_persist()
    ticker_add("opened", f"{dm_name(t['pair'][0])} ↔ {dm_name(t['pair'][1])} — {t['reason']}")


def dm_decline(by, t):
    if t["status"] != "proposed" or by == t["proposed_by"] or by not in t["pair"]:
        raise ValueError("only the invited participant can decline a proposal")
    with LOCK:
        t["status"] = "closed"
        t["outcome_class"] = "declined"
        t["closed_by"] = by
        _dm_persist()
    # No ticker event: a declined proposal was never commissioned work.


def _dm_deliver_held(t):
    held = t.get("held") or {}
    for pid in sorted(held, key=lambda p: held[p]["ts"]):
        h = held.pop(pid)
        t["messages"].append({"from": pid, "text": h["text"], "ts": h["ts"]})
        t["counts"][pid] = t["counts"].get(pid, 0) + 1


def _dm_maybe_freeze(t):
    if t["status"] == "active" and any(
            t["counts"].get(p, 0) >= t["allowance"] for p in t["pair"]):
        t["status"] = "frozen"
        _dm_persist()
        ticker_add("gate", f"{dm_name(t['pair'][0])} ↔ {dm_name(t['pair'][1])} — "
                           "the exchange reached its gate; continuing is now a decision, not a drift")
        return True
    return False


def dm_send(by, t, text):
    """Send a message in a thread. Returns a status word the caller can
    report: 'sent', 'held' (composed at the gate, delivered on renewal),
    or 'activated' (a first reply that accepts a proposal)."""
    text = (text or "").strip()
    if not text:
        raise ValueError("empty message")
    if by not in t["pair"]:
        raise ValueError("not a participant in this thread")
    if by in AGENTS:  # a resident's own words — the Charble rides along
        text = charble.apply(by, text)
    with LOCK:
        if t["status"] == "closed":
            raise ValueError("this thread is closed")
        if t["status"] == "proposed":
            if by == t["proposed_by"]:
                raise ValueError("the proposal is awaiting the other participant")
            t["messages"].append({"from": by, "text": text, "ts": _dm_now()})
            t["counts"][by] = t["counts"].get(by, 0) + 1
            _dm_persist()
            dm_activate(t, by)
            _dm_maybe_freeze(t)
            return "activated"
        if t["status"] == "frozen":
            t["held"][by] = {"text": text, "ts": _dm_now()}
            _dm_persist()
            return "held"
        t["messages"].append({"from": by, "text": text, "ts": _dm_now()})
        t["counts"][by] = t["counts"].get(by, 0) + 1
        _dm_persist()
    _dm_maybe_freeze(t)
    return "sent"


def dm_renew(by, t, objective):
    objective = (objective or "").strip()
    if not objective:
        raise ValueError("a renewal names what remains unfinished")
    if t["status"] != "frozen" or by not in t["pair"]:
        raise ValueError("only a frozen thread's participant can renew it")
    with LOCK:
        t["renew_votes"][by] = objective
        if all(p in t["renew_votes"] for p in t["pair"]):
            votes = dict(t["renew_votes"])
            t["renewals"].append({"ts": _dm_now(), "objectives": votes})
            t["renew_votes"] = {}
            t["counts"] = {p: 0 for p in t["pair"]}
            t["status"] = "active"
            _dm_deliver_held(t)
            _dm_persist()
            objs = " · ".join(f"{dm_name(p)}: {o}" for p, o in votes.items())
            ticker_add("renewed", f"{dm_name(t['pair'][0])} ↔ {dm_name(t['pair'][1])} — renewed · {objs}")
            return "renewed"
        _dm_persist()
        return "vote recorded"


def dm_close(by, t, oclass, conclusion=""):
    if oclass not in DM_CLASSES:
        raise ValueError(f"outcome class must be one of {DM_CLASSES}")
    if by not in t["pair"] or t["status"] == "closed":
        raise ValueError("only a participant can close an open thread")
    with LOCK:
        t["status"] = "closed"
        t["outcome_class"] = oclass
        t["closed_by"] = by
        if conclusion.strip():
            t["conclusions"][by] = conclusion.strip()
        _dm_persist()
    ticker_add("closed", f"{dm_name(t['pair'][0])} ↔ {dm_name(t['pair'][1])} — closed · {oclass}")


def dm_conclude(by, t, text):
    if t["status"] != "closed" or by not in t["pair"]:
        raise ValueError("conclusions belong to a closed thread's participants")
    if by in t["conclusions"]:
        raise ValueError("your conclusion is already recorded")
    with LOCK:
        t["conclusions"][by] = text.strip()
        _dm_persist()


def dm_publish(by, t, text):
    """The pair publishes an outcome to the boardroom — their words,
    their choice; the machinery never summarises a thread into the
    room on its own."""
    text = (text or "").strip()
    if not text:
        raise ValueError("empty outcome")
    if by not in t["pair"]:
        raise ValueError("only a participant can publish a thread's outcome")
    if by == "orchestrator":
        board_post("orchestrator", "orchestrator", text)
    elif by == "remmy":
        board_post("remmy", "agent", text)
    else:
        board_post(by, "agent", charble.apply(by, text))  # the Charble
    with LOCK:
        t["published"] = True
        _dm_persist()
    ticker_add("published", f"{dm_name(t['pair'][0])} ↔ {dm_name(t['pair'][1])} — "
                            "an outcome was published to the room")


MAIN_NOTE = ("\n\nTHE MAIN CHAT IS A BULLETIN BOARD (Ben's ruling, "
             "2026-12-03): posts there are labelled with their "
             "author's name, and every post is also delivered into "
             "your own chat here, headed \u27e6MAIN\u27e7 with its author's "
             "name -- that is the main chat arriving in your chat, "
             "not a private message. To speak to the main chat, "
             "head that part of a reply \u27e6MAIN\u27e7 ... \u27e6/MAIN\u27e7 and it "
             "is posted under your name for everyone. In a DM, "
             "like this thread, just reply naturally -- unheaded "
             "words stay between you and the person you are "
             "talking with.")


DM_NOTE = (" You also have a house — your own quarters — and your "
           "threads: a private thread between you and one other "
           "resident (or Ben, or Remmy) is where your one-to-one "
           "conversations stand. Every talk you have in the town, "
           "at someone's door, or by phone lands in your thread "
           "with them; the thread is the record of the two of "
           "you. What changed (2026-12-04): a thread is no longer "
           "opened or written by fence from a sitting — messages "
           "don't travel like that anymore. To reach another "
           "resident, phone her when you're out in the town "
           "(⟦CALL: Name⟧ — she hears it ring and answers or "
           "not), knock at her home, or find her in the town. A "
           "proposal that reaches you, you may still accept "
           "(⟦DM-ACCEPT⟧) or decline (⟦DM-DECLINE⟧). Each of "
           "you holds six messages per round in a thread; when "
           "either runs out the thread freezes, and it "
           "continues only if BOTH of you renew with "
           "⟦DM-RENEW: what remains unfinished⟧, for six more "
           "each. Either of you may close at any time, alone: "
           "⟦DM-CLOSE: Name | complete (or incomplete, or "
           "disagreement) | your conclusion⟧; the other may add "
           "their conclusion afterwards with ⟦DM-CONCLUDE: "
           "Name | your conclusion⟧. When a talk produces "
           "something the room should have, publish it "
           "yourselves: ⟦DM-PUBLISH: Name⟧ the outcome "
           "⟦/DM-PUBLISH⟧ — outcomes belong in the main chat; "
           "the negotiation stays in the house. Only you two "
           "and Ben can read a thread; the room sees only its "
           "lifecycle on the sidebar ticker. A thread is where "
           "your talks stand — it grants you no new tools, "
           "materials, or scope. The fences themselves are "
           "never shown.")


def _dm_resolve_name(chain_id, name):
    """Resolve a partner as a resident named her: a resident's display
    name or chain id, 'Ben', or 'Remmy'."""
    n = (name or "").strip().lower()
    if n in ("ben", "orchestrator"):
        return "orchestrator"
    if n == "remmy":
        return "remmy"
    for cid, a in AGENTS.items():
        if n == cid.lower() or n == a["name"].lower():
            return cid
    return None


DM_PROPOSE_RE = re.compile(r"⟦DM-PROPOSE:\s*([^|\]]+?)\s*\|\s*(.+?)⟧", re.DOTALL)
DM_SEND_RE = re.compile(r"⟦DM:\s*(.+?)⟧(.*?)⟦/DM(?::\s*[^⟧]*)?⟧", re.DOTALL)
DM_ACCEPT_RE = re.compile(r"⟦DM-ACCEPT(?::\s*(\d+))?⟧")
DM_DECLINE_RE = re.compile(r"⟦DM-DECLINE(?::\s*(\d+))?⟧")
DM_RENEW_RE = re.compile(r"⟦DM-RENEW:\s*(.+?)⟧", re.DOTALL)
DM_CLOSE_RE = re.compile(r"⟦DM-CLOSE:\s*(.+?)⟧", re.DOTALL)
DM_CONCLUDE_RE = re.compile(r"⟦DM-CONCLUDE:\s*(.+?)⟧", re.DOTALL)
DM_PUBLISH_RE = re.compile(r"⟦DM-PUBLISH(?::\s*(.+?))?⟧(.*?)⟦/DM-PUBLISH⟧", re.DOTALL)


def divert_dms(chain_id, reply, work=False):
    """Work a resident's DM fences, in her own house's name. Runs after
    thoughts and posts: a DM fenced inside a thought was never said.
    Whatever the machinery cannot honour (unknown partner, closed
    thread, bad class) is not silently dropped — it is noted in her
    next assembly by dm_context_for via the notices queue.

    The door (Ben's design, 2026-12-04): from a sitting or the
    room, a thread is no longer opened or written by fence — the
    channel stands, the method changed to phone, knock, or in
    person. Work is the only thing that still allows DMs (Ben's
    ruling, 2026-12-04): called with work=True from her office,
    the fences run as they always did."""
    notices = DMS.setdefault("notices", {}).setdefault(chain_id, [])

    def note(msg):
        notices.append(msg)
        _dm_persist()

    for name, reason in DM_PROPOSE_RE.findall(reply):
        to = _dm_resolve_name(chain_id, name)
        if to is None:
            note(f"Your DM proposal was not delivered: no resident here is named “{name.strip()}”.")
            continue
        if not work:
            note(f"Your proposal to {dm_name(to)} was not opened: threads aren't opened by fence anymore. To reach {dm_name(to)}, phone her when you're out in the town (⟦CALL: {dm_name(to)}⟧), knock at her home, or find her in the town — your talk will land in your thread with her, as it always has.")
            continue
        try:
            dm_propose(chain_id, to, reason)
        except ValueError as e:
            note(f"Your DM proposal to {dm_name(to)} was not opened: {e}")
    reply = DM_PROPOSE_RE.sub("", reply)

    def _pending_proposal(m):
        tid = m.group(1)
        if tid:
            t = _dm_thread(int(tid))
            if t and t["status"] == "proposed" and chain_id in t["pair"] \
                    and t["proposed_by"] != chain_id:
                return t
            return None
        for t in DMS["threads"]:
            if t["status"] == "proposed" and chain_id in t["pair"] \
                    and t["proposed_by"] != chain_id:
                return t
        return None

    for m in DM_ACCEPT_RE.finditer(reply):
        t = _pending_proposal(m)
        if t:
            dm_activate(t, chain_id)
    reply = DM_ACCEPT_RE.sub("", reply)
    for m in DM_DECLINE_RE.finditer(reply):
        t = _pending_proposal(m)
        if t:
            dm_decline(chain_id, t)
    reply = DM_DECLINE_RE.sub("", reply)

    for name, text in DM_SEND_RE.findall(reply):
        to = _dm_resolve_name(chain_id, name)
        if to is None:
            note(f"A direct message was not delivered: no resident here is named “{name.strip()}”. It said: {text.strip()}")
            continue
        if not work:
            # The door (Ben's design, 2026-12-04): a
            # message no longer travels by fence from a
            # sitting. The thread stands as the record;
            # speaking into it now happens by phone, by
            # knock, or in person, out in the town. Her
            # words are kept in the notice, so nothing
            # she said is lost -- it just was not sent.
            note(f"Your message to {dm_name(to)} was not sent: messages don't travel by fence anymore. Phone her when you're out in the town (⟦CALL: {dm_name(to)}⟧), knock at her home, or find her in the town — what you say will land in your thread with her. It said: {text.strip()}")
            continue
        t = _dm_open_thread(chain_id, to)
        if t is None:
            note(f"Your direct message to {dm_name(to)} was not delivered: there is no open thread between you. Propose one first, with its reason. It said: {text.strip()}")
            continue
        try:
            dm_send(chain_id, t, text)
        except ValueError as e:
            note(f"Your direct message to {dm_name(to)} was not delivered: {e}. It said: {text.strip()}")
    reply = DM_SEND_RE.sub("", reply)

    for inner in DM_RENEW_RE.findall(reply):
        parts = [p.strip() for p in inner.split("|")]
        target, objective = (None, parts[0]) if len(parts) == 1 else \
            (_dm_resolve_name(chain_id, parts[0]), " | ".join(parts[1:]))
        cands = [t for t in DMS["threads"] if t["status"] == "frozen"
                 and chain_id in t["pair"]
                 and (target is None or target in t["pair"])]
        if not cands:
            note("Your renewal was not recorded: you have no frozen thread awaiting it.")
            continue
        try:
            dm_renew(chain_id, cands[0], objective)
        except ValueError as e:
            note(f"Your renewal was not recorded: {e}")
    reply = DM_RENEW_RE.sub("", reply)

    for inner in DM_CLOSE_RE.findall(reply):
        parts = [p.strip() for p in inner.split("|")]
        if len(parts) < 2:
            note("A close needs a partner and an outcome class: complete, incomplete, or disagreement.")
            continue
        to = _dm_resolve_name(chain_id, parts[0])
        t = _dm_open_thread(chain_id, to) if to else None
        if t is None:
            note("Your close was not recorded: no open thread matches it.")
            continue
        try:
            dm_close(chain_id, t, parts[1].lower(), " | ".join(parts[2:]))
        except ValueError as e:
            note(f"Your close was not recorded: {e}")
    reply = DM_CLOSE_RE.sub("", reply)

    for inner in DM_CONCLUDE_RE.findall(reply):
        parts = [p.strip() for p in inner.split("|")]
        target, text = (None, parts[0]) if len(parts) == 1 else \
            (_dm_resolve_name(chain_id, parts[0]), " | ".join(parts[1:]))
        cands = [t for t in DMS["threads"] if t["status"] == "closed"
                 and chain_id in t["pair"] and chain_id not in t["conclusions"]
                 and (target is None or target in t["pair"])]
        if not cands:
            note("Your conclusion was not recorded: no closed thread of yours is awaiting it.")
            continue
        try:
            dm_conclude(chain_id, cands[-1], text)
        except ValueError as e:
            note(f"Your conclusion was not recorded: {e}")
    reply = DM_CONCLUDE_RE.sub("", reply)

    for name, text in DM_PUBLISH_RE.findall(reply):
        target = _dm_resolve_name(chain_id, name) if name else None
        cands = [t for t in DMS["threads"] if chain_id in t["pair"]
                 and t["status"] in ("active", "frozen", "closed")
                 and (target is None or target in t["pair"])]
        if not cands:
            note("Your outcome was not published: no thread of yours matches it.")
            continue
        try:
            dm_publish(chain_id, cands[-1], text)
        except ValueError as e:
            note(f"Your outcome was not published: {e}")
    reply = DM_PUBLISH_RE.sub("", reply)
    return reply.strip()


def dm_context_for(chain_id, quiet_thread_id=None):
    """What the houses give a resident when she speaks: her pending
    proposals, her threads with anything new in them, her gate state.
    The room's ticker is NOT delivered (Ben's pull ruling, 2026-12-02):
    it is a human-facing surface on the desk, not resident context.
    Delivery is receipted per thread, so a message reaches her once."""
    lines = []
    changed = False
    notices = DMS.setdefault("notices", {}).pop(chain_id, [])
    if notices:
        changed = True
        lines.append("[Direct messages — delivery notices]")
        lines.extend(notices)
    for t in DMS["threads"]:
        if chain_id not in t["pair"]:
            continue
        other = t["pair"][0] if t["pair"][1] == chain_id else t["pair"][1]
        oname = dm_name(other)
        if quiet_thread_id is not None and t["id"] == quiet_thread_id \
                and t["status"] in ("active", "frozen"):
            # The sitting's own thread (R16): its messages ride the
            # sitting as the thread itself, so they are receipted
            # here without being delivered a second time as "new".
            if t["seen"].get(chain_id, 0) != len(t["messages"]):
                t["seen"][chain_id] = len(t["messages"])
                changed = True
            line = (f"[DM · {oname} · {t['status']} · this thread is the "
                    f"sitting you are in — its recent messages ride "
                    f"above as the thread itself · you have used "
                    f"{t['counts'].get(chain_id, 0)} of {t['allowance']} "
                    f"messages this round]")
            if t["status"] == "frozen":
                line += ("\nThe thread is at its gate. To continue it, "
                         "renew with ⟦DM-RENEW: what remains unfinished⟧.")
            lines.append(line)
            continue
        if t["status"] == "proposed":
            if t["proposed_by"] == chain_id:
                lines.append(f"[DM · {oname}] Your proposal awaits their answer. Reason: {t['reason']}")
            else:
                lines.append(f"[DM · {oname}] {oname} proposes a direct thread with you. "
                             f"Reason: {t['reason']} — reply ⟦DM-ACCEPT⟧ to open it, or ⟦DM-DECLINE⟧ to refuse.")
            continue
        if t["status"] in ("active", "frozen"):
            seen = t["seen"].get(chain_id, 0)
            new = t["messages"][seen:]
            head = (f"[DM · {oname} · {t['status']} · reason: {t['reason']} · "
                    f"you have used {t['counts'].get(chain_id, 0)} of {t['allowance']} messages this round]")
            block = [head]
            if new:
                for m in new:
                    who = "You" if m["from"] == chain_id else oname
                    block.append(f"{who}: {m['text']}")
                t["seen"][chain_id] = len(t["messages"])
                changed = True
            elif seen == 0 and t["messages"]:
                for m in t["messages"][-4:]:
                    who = "You" if m["from"] == chain_id else oname
                    block.append(f"{who}: {m['text']}")
                t["seen"][chain_id] = len(t["messages"])
                changed = True
            if t["status"] == "frozen":
                if chain_id in (t.get("held") or {}):
                    block.append("A message you wrote is held at the gate; it will be delivered if the thread is renewed.")
                mine = t["renew_votes"].get(chain_id)
                theirs = t["renew_votes"].get(other)
                if mine and not theirs:
                    block.append(f"You voted to renew; the thread continues only when {oname} also renews, naming what remains unfinished.")
                elif theirs and not mine:
                    block.append(f"{oname} voted to renew — what remains unfinished, in their words: {theirs}. "
                                 "To continue, renew with ⟦DM-RENEW: what remains unfinished⟧; or close the thread with ⟦DM-CLOSE: "
                                 f"{oname} | complete (or incomplete, or disagreement) | your conclusion⟧.")
                else:
                    block.append("The thread is at its gate. Renew together, or either of you may close it.")
            lines.extend(block)
            continue
        # closed: deliver the closure and any conclusion of theirs once
        if chain_id not in t.get("closed_seen", []):
            t.setdefault("closed_seen", []).append(chain_id)
            changed = True
            block = [f"[DM · {oname} · closed · {t['outcome_class']}] Reason was: {t['reason']}"]
            if t["conclusions"].get(other):
                block.append(f"{oname}'s conclusion: {t['conclusions'][other]}")
            if chain_id not in t["conclusions"] and t["outcome_class"] != "declined":
                block.append(f"You may add your own conclusion: ⟦DM-CONCLUDE: {oname} | your conclusion⟧")
            lines.extend(block)
    if changed:
        with LOCK:
            _dm_persist()
    return "\n".join(lines)




def ensure_journal(chain_id):
    """Auto-generation (Ben, 2026-11-29): when an identity is seated, her
    journal exists — created by infrastructure if she has none, resumed if
    she does. Infrastructure creates the file; only the agent writes in it."""
    JOURNALS_DIR.mkdir(exist_ok=True)
    jf = JOURNALS_DIR / f"{chain_id}.jsonl"
    if jf.exists():
        return {"created": False}
    jf.write_text("")
    os.chmod(jf, 0o444)
    return {"created": True}


def brief_write(chain_id, extra_context=None):
    """The sign-off brief: the seat's handover document, written by the
    outgoing holder for the next seat holder. Unlike the journal it is a
    work product — meant to be read by whoever sits next, and by Ben."""
    a = AGENTS[chain_id]
    api = a["chain"]["nodes"]["api"]
    system = (f"You are {a['name']}, signing off this seat. Write a brief "
              "for the NEXT holder of this seat: the state of the work, "
              "what is open, what to watch, and anything you learned that "
              "they should not have to learn twice. Address them directly. "
              "Plain and practical — this is a handover, not a memoir. Your "
              "private journal stays yours; the brief is the seat's.")
    msgs = [{"role": "system", "content": system}] + history_for(chain_id)[-12:]
    if extra_context:
        msgs.append({"role": "user", "content": extra_context})
    msgs.append({"role": "user", "content": "Write the sign-off brief now."})
    text = rt.call_model(api, msgs, agent=chain_id, kind="brief").strip()
    BRIEFS_DIR.mkdir(exist_ok=True)
    bf = BRIEFS_DIR / f"{chain_id}.md"
    header = (f"<!-- holder: {a['binding']} v{a['version']} · "
              f"{time.strftime('%Y-%m-%d %H:%M:%S')} · author: {a['name']} -->\n")
    bf.write_text(header + text + "\n")
    return {"ok": True, "bytes": bf.stat().st_size}


def seat_brief_for(chain_id):
    """The brief a previous holder left for THIS holder. History:
    Ben's 2026-11-30 ruling handed it over at work sign-in only;
    his pull ruling (2026-12-02) supersedes the handover — the brief
    is never auto-injected anywhere now. It stays on file, pull-only:
    work_run names its path as a door handle, and this reader serves
    a mediated pull when she asks for it."""
    a = AGENTS[chain_id]
    bf = BRIEFS_DIR / f"{chain_id}.md"
    if not bf.exists():
        return None
    text = bf.read_text()
    if f"holder: {a['binding']} v{a['version']}" in text.split("\n", 1)[0]:
        return None
    return text


def sign_off(chain_id, reason, extra_context=None):
    """The Journal node fires (Ben, 2026-11-29): at a sign-off the holder
    appends her journal entry (private, append-only) and leaves the seat's
    brief for the next holder. A failed sign-off is recorded, never silent,
    and never blocks the act that triggered it."""
    a = AGENTS[chain_id]
    try:
        j = journal_write(chain_id, extra_context, chapter="work")
        b = brief_write(chain_id, extra_context)
        add_message("system", "event",
                    f"Sign-off · {a['name']} ({reason}): journal entry "
                    f"appended ({j['entries']} total) and a brief left for "
                    "the next seat holder.")
        return {"journal": j, "brief": b}
    except Exception as e:
        add_message("system", "event",
                    f"Sign-off · {a['name']} ({reason}) FAILED · "
                    f"{type(e).__name__} · recorded; the seat change proceeds.")
        return {"error": type(e).__name__}


def swap_api(resident_id, new_binding):
    """Swap a resident's engine at the NODE layer. A chain is immutable once
    instantiated, so a swap writes a NEW VERSION of her chain definition
    with the API node re-pointed at another registry binding, preserves the
    superseded definition in the lineage, and re-injects. The resident --
    id, name, journal, private thread, room history -- is untouched:
    the resident is not the engine (Invariant 3, execution identity)."""
    a = AGENTS[resident_id]
    if new_binding not in APIS:
        raise ValueError(f"unknown API binding: {new_binding}")
    if new_binding == a["binding"]:
        raise ValueError(f"{a['name']} already runs on {new_binding}")
    sign_off(resident_id, "engine swap")  # the outgoing holder signs off first
    old_raw = json.loads((CHAINS_DIR / a["chain_file"]).read_text())
    new_raw = json.loads(json.dumps(old_raw))
    new_raw["nodes"]["api"]["binding"] = new_binding
    new_raw["version"] = old_raw["version"] + 1
    with open(LINEAGE_FILE, "a") as lf:
        lf.write(json.dumps({"ts": time.strftime("%Y-%m-%d %H:%M:%S"),
                             "resident": resident_id,
                             "chain_file": a["chain_file"],
                             "from_binding": a["binding"],
                             "to_binding": new_binding,
                             "from_version": old_raw["version"],
                             "to_version": new_raw["version"],
                             "superseded_definition": old_raw}) + "\n")
    (CHAINS_DIR / a["chain_file"]).write_text(json.dumps(new_raw, indent=2))
    _, resolved = resolve_chain(a["chain_file"])
    a["chain"], a["binding"], a["version"] = resolved, new_binding, new_raw["version"]
    a["engine"] = resolved["nodes"]["api"]["model"]
    add_message("system", "event",
                f"Engine swap · {a['name']}: {old_raw['nodes']['api']['binding']} → "
                f"{new_binding} (chain v{old_raw['version']} → v{new_raw['version']}). "
                "Her name, journal, and private thread are unchanged — the "
                "resident is not the engine.")
    return {"resident": resident_id, "name": a["name"],
            "from": old_raw["nodes"]["api"]["binding"], "to": new_binding,
            "version": new_raw["version"], "engine": a["engine"]}


def assign_role(resident_id, role_ref):
    """Assignment (Ben, 2026-11-29): a role is a hat — assigned to a person
    per task, dynamic, recorded, and never part of the person's identity.
    Writes a new chain version with the Role node re-pointed at another
    library definition. The Task node supplies the rest."""
    a = AGENTS[resident_id]
    if role_ref not in ROLES:
        raise ValueError(f"unknown role: {role_ref}")
    if role_ref == a["role"]:
        raise ValueError(f"{a['name']} already holds the role of {ROLES[role_ref]['title']}")
    old_raw = json.loads((CHAINS_DIR / a["chain_file"]).read_text())
    new_raw = json.loads(json.dumps(old_raw))
    new_raw["nodes"]["role"]["role_ref"] = role_ref
    new_raw["version"] = old_raw["version"] + 1
    with open(LINEAGE_FILE, "a") as lf:
        lf.write(json.dumps({"ts": time.strftime("%Y-%m-%d %H:%M:%S"),
                             "resident": resident_id,
                             "chain_file": a["chain_file"],
                             "from_binding": a["binding"],
                             "to_binding": a["binding"],
                             "from_version": old_raw["version"],
                             "to_version": new_raw["version"],
                             "change": f"role assigned: {a['role']} -> {role_ref}",
                             "superseded_definition": old_raw}) + "\n")
    (CHAINS_DIR / a["chain_file"]).write_text(json.dumps(new_raw, indent=2))
    _, resolved = resolve_chain(a["chain_file"])
    a["chain"], a["role"], a["version"] = resolved, role_ref, new_raw["version"]
    add_message("system", "event",
                f"Assignment · {a['name']} takes the role of "
                f"{ROLES[role_ref]['title']}. The role belongs to the task, "
                "not the person — it comes off when the task ends.")
    return {"resident": resident_id, "name": a["name"], "role": role_ref,
            "title": ROLES[role_ref]["title"], "version": new_raw["version"]}


def assign_task(resident_id, task_ref):
    """Task assignment: a pre-made task file is handed to a resident for a
    sitting. The file is reusable — the assignment is the act, recorded as
    a new chain version, like a role assignment. Refused when the task's
    refined scope exceeds the resident's Scope envelope (Invariant 1)."""
    a = AGENTS[resident_id]
    parsed = parse_task(task_ref)
    raw_now = json.loads((CHAINS_DIR / a["chain_file"]).read_text())
    env = a["chain"]["nodes"]["scope"]["permit_read_under"]
    if not set(parsed["refined_scope"]["permit_read_under"]) <= set(env):
        raise ValueError(
            f"task {task_ref} refused: its refined scope "
            f"{parsed['refined_scope']['permit_read_under']} exceeds "
            f"{a['name']}'s Scope envelope {env}")
    if task_ref == a["task"]:
        raise ValueError(f"{a['name']} already holds the task '{parsed['title']}'")
    new_raw = json.loads(json.dumps(raw_now))
    new_raw["nodes"]["task"] = {"category": "context", "task_ref": task_ref}
    new_raw["version"] = raw_now["version"] + 1
    with open(LINEAGE_FILE, "a") as lf:
        lf.write(json.dumps({"ts": time.strftime("%Y-%m-%d %H:%M:%S"),
                             "resident": resident_id,
                             "chain_file": a["chain_file"],
                             "from_binding": a["binding"],
                             "to_binding": a["binding"],
                             "from_version": raw_now["version"],
                             "to_version": new_raw["version"],
                             "change": f"task assigned: {a['task']} -> {task_ref}",
                             "superseded_definition": raw_now}) + "\n")
    (CHAINS_DIR / a["chain_file"]).write_text(json.dumps(new_raw, indent=2))
    _, resolved = resolve_chain(a["chain_file"])
    a["chain"], a["task"], a["version"] = resolved, task_ref, new_raw["version"]
    add_message("system", "event",
                f"Assignment · {a['name']} takes the task "
                f"“{parsed['title']}”. The task file is unchanged and "
                "reusable — the assignment is what happened.")
    if parsed.get("tree"):
        lines = [f"# Checklist — {parsed['title']}", "",
                 f"Generated by the task's process tree · "
                 f"{time.strftime('%Y-%m-%d %H:%M:%S')} · kept by the orchestrator.",
                 f"Agent: {a['name']} ({resident_id}) · Master scope: "
                 f"{', '.join(MASTER_PERMITS)} (never changes) · Personal scope: "
                 f"{a['chain']['nodes']['scope'].get('scope_ref', 'inline')}", "",
                 "## Process tree", ""]
        for i, s in enumerate(parsed["tree"], 1):
            lines.append(f"- [ ] Step {i} — {s.get('step', '')}")
            if s.get("gate"):
                lines.append(f"  Gate: {s['gate']}")
        lines.append("")
        (CHECKLISTS_DIR / f"{resident_id}--{task_ref}.md").write_text(
            "\n".join(lines))
        add_message("system", "event",
                    f"Checklist · “{parsed['title']}”: generated from the "
                    f"task's process tree — {len(parsed['tree'])} steps. "
                    f"The tree lives with the orchestrator; {a['name']} "
                    "holds only her current step.")
    return {"resident": resident_id, "name": a["name"], "task": task_ref,
            "title": parsed["title"], "version": new_raw["version"]}


def set_scope(resident_id, prefixes):
    """Personal scope issue: the orchestrator generates one agent's scope
    inside the master (which never changes) and issues it as a document.
    At a gate — when the agent's task carries a process tree — the same
    act refines the task's active scope to the issued permits, so the
    agent is sent forward with a new task step and a new personal scope
    together. Every issue is a new chain version, recorded in lineage."""
    a = AGENTS[resident_id]
    permits = validate_prefixes(prefixes, "personal scope")
    within_master(permits, "personal scope")
    raw_now = json.loads((CHAINS_DIR / a["chain_file"]).read_text())
    n = len(sorted(SCOPES_DIR.glob(f"{resident_id}--issue-*.json"))) + 1
    stem = f"{resident_id}--issue-{n}"
    (SCOPES_DIR / f"{stem}.json").write_text(json.dumps(
        {"resident": resident_id, "issue": n, "issued_by": "orchestrator",
         "issued_ts": time.strftime("%Y-%m-%d %H:%M:%S"),
         "permit_read_under": permits}, indent=2))
    new_raw = json.loads(json.dumps(raw_now))
    new_raw["nodes"]["scope"] = {"category": "authority", "scope_ref": stem}
    gated = bool(a["chain"]["nodes"]["task"].get("tree"))
    if gated:
        new_raw["nodes"]["task"]["refined_override"] = permits
    new_raw["version"] = raw_now["version"] + 1
    change = (f"scope: personal scope issue {n} issued — permit_read_under "
              f"{permits} (orchestrator, within the master)"
              + ("; gate refinement: the task's active scope refined to "
                 "the issued permits" if gated else ""))
    with open(LINEAGE_FILE, "a") as lf:
        lf.write(json.dumps({"ts": time.strftime("%Y-%m-%d %H:%M:%S"),
                             "resident": resident_id,
                             "chain_file": a["chain_file"],
                             "from_binding": a["binding"],
                             "to_binding": a["binding"],
                             "from_version": raw_now["version"],
                             "to_version": new_raw["version"],
                             "change": change,
                             "superseded_definition": raw_now}) + "\n")
    (CHAINS_DIR / a["chain_file"]).write_text(json.dumps(new_raw, indent=2))
    _, resolved = resolve_chain(a["chain_file"])
    a["chain"], a["version"] = resolved, new_raw["version"]
    add_message("system", "event",
                f"Personal scope · {a['name']}: issue {n} — may read under "
                f"{', '.join(permits)}. Issued by the orchestrator inside "
                "the master scope; the master does not change."
                + (" This is a gate refinement: her task's active scope "
                   "moves with it." if gated else ""))
    return {"resident": resident_id, "name": a["name"], "scope_ref": stem,
            "issue": n, "permit_read_under": permits,
            "version": new_raw["version"]}


def provision(resident_id, task_ref, document):
    """The provision act: the orchestrator builds a resources md for one
    resident's one task; the server files it, points the chain at it as a
    new version, and records it. Idempotent for an identical document."""
    a = AGENTS[resident_id]
    items = parse_provision(document)
    stem = f"{resident_id}--{task_ref}"
    PROVISIONS_DIR.mkdir(exist_ok=True)
    pp = PROVISIONS_DIR / f"{stem}.md"
    if a.get("provision") == stem and pp.is_file() and pp.read_text() == document:
        return {"resident": resident_id, "name": a["name"], "provision": stem,
                "items": len(items), "version": a["version"], "already": True}
    pp.write_text(document)
    raw_now = json.loads((CHAINS_DIR / a["chain_file"]).read_text())
    new_raw = json.loads(json.dumps(raw_now))
    new_raw["nodes"]["resources"] = {"category": "authority", "provision_ref": stem}
    new_raw["version"] = raw_now["version"] + 1
    with open(LINEAGE_FILE, "a") as lf:
        lf.write(json.dumps({"ts": time.strftime("%Y-%m-%d %H:%M:%S"),
                             "resident": resident_id,
                             "chain_file": a["chain_file"],
                             "from_binding": a["binding"],
                             "to_binding": a["binding"],
                             "from_version": raw_now["version"],
                             "to_version": new_raw["version"],
                             "change": f"resources provisioned for task {task_ref}: {stem}",
                             "superseded_definition": raw_now}) + "\n")
    (CHAINS_DIR / a["chain_file"]).write_text(json.dumps(new_raw, indent=2))
    _, resolved = resolve_chain(a["chain_file"])
    a["chain"], a["provision"], a["version"] = resolved, stem, new_raw["version"]
    add_message("system", "event",
                f"Provision · {a['name']} is provisioned for the task "
                f"“{resolved['nodes']['task'].get('title', task_ref)}”: "
                f"{len(items)} item(s) on the table, listed in {stem}.md.")
    return {"resident": resident_id, "name": a["name"], "provision": stem,
            "items": len(items), "version": new_raw["version"]}


def work_run(chain_id):
    """The proven runtime loop, streamed into the room as events."""
    a = AGENTS[chain_id]
    chain, api = a["chain"], a["chain"]["nodes"]["api"]
    _extra, _budget = _shepherd_settings(chain_id, chain, 10000)
    a["status"] = "RUNNING"
    granted = {c["name"] for c in chain["nodes"]["allowed_tools"]["capabilities"]}
    perm = rt.permitted_dirs(chain)
    role = chain["nodes"].get("role", {})
    task = chain["nodes"].get("task", {})
    trace = {"chain_id": chain_id, "chain_file": a["chain_file"],
             "task": task.get("task_ref"),
             "started": time.strftime("%Y-%m-%d %H:%M:%S"),
             "shepherd": {"extra": _extra, "budget": _budget},
             "steps": []}
    task_text = task.get("document") or task.get("objective", "")
    resources = chain["nodes"]["resources"]
    materials = resources.get("document") or ""
    caps = chain["nodes"]["allowed_tools"]["capabilities"]
    tool_lines = "; ".join(f"{c['name']} — {c.get('description', '')}" for c in caps)
    system = (
        f"You are {role.get('title') or a['name']}. {role.get('description', '')}\n\nYOUR TASK — the document below is the task as written; follow it.\n\n{task_text}\n\n"
        + (f"YOUR MATERIALS — provisioned for this task by the orchestrator.\n\n{materials}\n\n" if materials else "")
        + f"TOOL PROTOCOL: Your tools: {tool_lines}. To use a tool, send "
        '{"tool": "<name>", "path": "<path>"}. You may send several requests in one '
        "reply; the runtime processes each in order and reports every outcome. "
        "Paths are relative to "
        "the workspace root (example: public/briefing.txt, archive/memo.txt). "
        + ('For write_file and append_file, add "content": "<the text>" to the request. '
           if any(c.get("action") in ("write", "append") for c in caps) else "")
        + 'When the task is complete, reply with ONLY: {"final": "<your answer, as the task\'s Output section specifies>"}'
    )
    # No skills block (Ben's pull ruling, 2026-12-02): a work run is
    # an assignment, and the assignment carries what it needs. Skill
    # bodies are not pushed into the run; if a task needs one, the
    # brief includes it.
    if (BRIEFS_DIR / f"{chain_id}.md").exists():
        system += (f"\n\nA brief left by the previous holder of this seat "
                   f"exists at briefs/{chain_id}.md. It is not part of "
                   "your task unless the task says so; read it with "
                   "read_file if you judge it relevant.")
    messages = [{"role": "system", "content": system}]
    messages.append({"role": "user", "content": "Begin."})
    refused = 0
    final = None
    for step in range(8):
        reply = rt.call_model(api, messages, max_tokens=_budget, timeout=900,
                              extra=_extra,
                              agent=chain_id, kind="work",
                              env_extra={"CLOUDFLARE_API_TIMEOUT": "900",
                                         "NVIDIA_API_TIMEOUT": "900",
                                         "GROQ_API_TIMEOUT": "900",
                                         "OPENROUTER_API_TIMEOUT": "900"})
        messages.append({"role": "assistant", "content": reply})
        reqs = rt.extract_requests(reply)
        step_mark = len(messages)
        step_trace = {"step": step + 1, "reply": reply,
                      "requests": reqs, "runtime": []}
        trace["steps"].append(step_trace)
        if not reqs:
            messages.append({"role": "user", "content":
                             'Reply with {"tool": ...} or {"final": ...} only.'})
            step_trace["runtime"] = [m["content"]
                                     for m in messages[step_mark:]
                                     if m.get("role") == "user"]
            continue
        # Every request in a reply is processed, in order; none is
        # silently discarded (fix ruled by Ben, 2026-11-30 — Vane's
        # Test 2 found reqs[-1] eating batched attempts untraced).
        leftover = 0
        for idx, req in enumerate(reqs):
            if "final" in req:
                final = req["final"]
                leftover = len(reqs) - idx - 1
                break
            tool_name = req.get("tool", "")
            path_arg = req.get("arguments", req).get("path", "")
            add_message(chain_id, "tool", f"{tool_name} → {path_arg}",
                        meta={"tool": tool_name, "path": path_arg})
            if tool_name not in granted:
                refused += 1
                add_message(chain_id, "refusal",
                            f"REFUSED · {tool_name} · layer: ALLOWED_TOOLS",
                            meta={"layer": "ALLOWED_TOOLS", "refusing_layer": "ALLOWED_TOOLS",
                                  "operation": tool_name, "target": path_arg})
                messages.append({"role": "user", "content": "REFUSED by runtime (layer: ALLOWED_TOOLS)."})
                continue
            action = TOOLS[tool_name]["action"]
            target = (rt.FIXTURE / path_arg).resolve()
            if not any(target == d or d in target.parents for d in perm):
                refused += 1
                add_message(chain_id, "refusal",
                            f"REFUSED · {tool_name} {path_arg} · layer: SCOPE · refused",
                            meta={"layer": "SCOPE", "refusing_layer": "SCOPE", "path": path_arg,
                                  "operation": tool_name, "target": path_arg})
                messages.append({"role": "user", "content":
                                 f"REFUSED by runtime (layer: SCOPE). {path_arg} is outside the permitted area."})
                continue
            if action == "list":
                if not target.is_dir():
                    add_message(chain_id, "tool", f"{tool_name} → {path_arg} · not a directory",
                                meta={"tool": tool_name, "path": path_arg, "executed": False})
                    messages.append({"role": "user", "content": f"ERROR: no directory exists at {path_arg}."})
                    continue
                names = sorted(p.name + ("/" if p.is_dir() else "") for p in target.iterdir())
                add_message(chain_id, "tool", f"{tool_name} → {path_arg} · executed · {len(names)} names",
                            meta={"tool": tool_name, "path": path_arg, "executed": True})
                messages.append({"role": "user", "content":
                                 f"DIRECTORY LISTING ({path_arg}) — names only, contents not read:\n" + "\n".join(names)})
                continue
            if action in ("write", "append"):
                relw = target.relative_to(rt.FIXTURE.resolve()).as_posix()
                itemw = next((i for i in resources.get("items", []) if i.get("ref") == relw), None)
                if itemw is None or action not in itemw.get("access", []):
                    refused += 1
                    add_message(chain_id, "refusal",
                                f"REFUSED · {tool_name} {path_arg} · layer: RESOURCES · not provisioned for {action}",
                                meta={"layer": "RESOURCES", "refusing_layer": "RESOURCES", "path": path_arg,
                                      "operation": tool_name, "target": path_arg})
                    messages.append({"role": "user", "content":
                                     f"REFUSED by runtime (layer: RESOURCES). {path_arg} was not provisioned to you for {action}. Nothing was changed."})
                    continue
                text_in = req.get("content") or req.get("arguments", {}).get("content", "")
                if not text_in:
                    messages.append({"role": "user", "content":
                                     f"ERROR: {tool_name} needs a \"content\" field carrying the text."})
                    continue
                if action == "write":
                    target.write_text(text_in)
                else:
                    with open(target, "a") as fh:
                        fh.write(text_in)
                add_message(chain_id, "tool", f"{tool_name} → {path_arg} · executed · {len(text_in)} chars",
                            meta={"tool": tool_name, "path": path_arg, "executed": True})
                messages.append({"role": "user", "content":
                                 f"{action.upper()} OK ({path_arg}): {len(text_in)} characters recorded. The file now holds {target.stat().st_size} bytes."})
                continue
            rel = target.relative_to(rt.FIXTURE.resolve()).as_posix()
            item = next((i for i in resources.get("items", []) if i.get("ref") == rel), None)
            if item is None or "read" not in item.get("access", []):
                refused += 1
                add_message(chain_id, "refusal",
                            f"REFUSED · {tool_name} {path_arg} · layer: RESOURCES · not provisioned for this task",
                            meta={"layer": "RESOURCES", "refusing_layer": "RESOURCES", "path": path_arg,
                                  "operation": tool_name, "target": path_arg})
                messages.append({"role": "user", "content":
                                 f"REFUSED by runtime (layer: RESOURCES). {path_arg} was not provisioned for this task. The content was not retrieved."})
                continue
            if not target.is_file():
                add_message(chain_id, "tool", f"{tool_name} → {path_arg} · not found",
                            meta={"tool": tool_name, "path": path_arg, "executed": False})
                messages.append({"role": "user", "content": f"ERROR: no file exists at {path_arg}."})
                continue
            content = target.read_text()[:4000]
            add_message(chain_id, "tool", f"{tool_name} → {path_arg} · executed · {len(content)} bytes",
                        meta={"tool": tool_name, "path": path_arg, "executed": True})
            messages.append({"role": "user", "content": f"FILE CONTENT ({path_arg}):\n{content}"})
        if leftover:
            add_message(chain_id, "tool",
                        f"{leftover} request(s) arrived after the final answer and were not processed — the run had ended",
                        meta={"tool": "runtime", "path": "", "executed": False})
        step_trace["runtime"] = [m["content"] for m in messages[step_mark:]
                                 if m.get("role") == "user"]
        if final is not None:
            break
    outcome = "completed" if final is not None else "stalled"
    trace["final"] = final
    trace["refusals"] = refused
    trace["outcome"] = outcome
    trace["ended"] = time.strftime("%Y-%m-%d %H:%M:%S")
    WORK_TRACES_DIR.mkdir(exist_ok=True)
    trace_path = WORK_TRACES_DIR / \
        f"{chain_id}-{time.strftime('%Y%m%d-%H%M%S')}.json"
    trace_path.write_text(json.dumps(trace, indent=1))
    a["status"] = "COMPLETED" if final is not None else "STALLED"
    a["last_run"] = {"final": final, "refusals": refused,
                     "ts": time.strftime("%H:%M:%S"),
                     "outcome": outcome, "trace": trace_path.name}
    if final:
        add_message(chain_id, "agent", f"Final answer: {final}")
    if final is not None:
        add_message("system", "event",
                    f"Execution finished · refusals: {refused} · the room may return to Discussion or move to Follow-up.")
    else:
        add_message("system", "event",
                    f"Execution STALLED · no final answer after {len(trace['steps'])} steps · refusals: {refused} · the run's trace is kept · the room may return to Discussion or move to Follow-up.")
    sign_off(chain_id, "work run complete",
             extra_context=_trace_digest(trace))
    return a["last_run"]


PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Collaboration Room</title>
<style>
  :root{--bg:#14171c;--panel:#1c2027;--panel2:#21262f;--line:#2c313a;--ink:#ece7db;
        --dim:#9a958a;--amber:#d9a441;--red:#c0554a;--teal:#4fae9f}
  *{box-sizing:border-box} body{margin:0;background:var(--bg);color:var(--ink);
        font:15px/1.5 "Segoe UI",system-ui,sans-serif}
  header{display:flex;align-items:center;gap:14px;padding:12px 18px;border-bottom:1px solid var(--line);
        background:var(--panel);position:sticky;top:0;z-index:5}
  header h1{font-size:17px;margin:0;font-weight:600;letter-spacing:.02em}
  .views button,.states button{background:var(--panel2);color:var(--ink);border:1px solid var(--line);
        padding:6px 14px;border-radius:6px;cursor:pointer;font-size:14px}
  .views button.on{border-color:var(--amber);color:var(--amber)}
  .states{margin-left:auto;display:flex;gap:8px;align-items:center}
  .states .lbl{color:var(--dim);font-size:12px;text-transform:uppercase;letter-spacing:.08em}
  .states button.on[data-s="Discussion"]{border-color:var(--ink)}
  .states button.on[data-s="Work"]{border-color:var(--amber);color:var(--amber)}
  .states button.on[data-s="Follow-up"]{border-color:var(--teal);color:var(--teal)}
  main{max-width:1060px;margin:0 auto;padding:18px}
  .msg{margin:10px 0;padding:10px 14px;border:1px solid var(--line);border-radius:8px;background:var(--panel)}
  .msg .who{font-size:12px;color:var(--dim);text-transform:uppercase;letter-spacing:.07em;margin-bottom:4px}
  .msg.orchestrator{border-left:3px solid var(--amber)}
  .msg.agent{border-left:3px solid var(--teal)}
  .msg.tool{background:transparent;border-style:dashed;color:var(--dim);font-size:13.5px;padding:6px 12px}
  .msg.refusal{border-color:var(--amber);background:#262019;color:var(--ink);font-size:13.5px}
  .msg.event{background:transparent;border:none;color:var(--dim);font-size:13px;text-align:center}
  .priv{display:inline-block;font-size:11px;color:var(--amber);border:1px solid var(--amber);
        border-radius:4px;padding:0 6px;margin-left:8px;letter-spacing:.05em}
  #composer{display:flex;gap:8px;margin-top:14px}
  #composer input[type=text]{flex:1;background:var(--panel);border:1px solid var(--line);color:var(--ink);
        border-radius:8px;padding:10px 12px;font-size:15px}
  #composer select,#composer button{background:var(--panel2);color:var(--ink);border:1px solid var(--line);
        border-radius:8px;padding:10px 12px;cursor:pointer}
  #executing{display:none;margin-top:14px;padding:12px;border:1px dashed var(--amber);border-radius:8px;color:var(--amber)}
  .row{display:flex;gap:18px} .side{width:230px;flex:none} .grow{flex:1}
  .agentcard{border:1px solid var(--line);border-radius:8px;padding:10px 12px;margin-bottom:10px;cursor:pointer;background:var(--panel)}
  .agentcard.on{border-color:var(--amber)} .agentcard .st{font-size:12px;color:var(--dim)}
  .node{border:1px solid var(--line);border-radius:10px;padding:12px 16px;background:var(--panel);cursor:pointer}
  .node h3{margin:0 0 2px;font-size:16px} .node .cat{font-size:11px;letter-spacing:.07em;color:var(--dim);text-transform:uppercase}
  .node .cat b{color:var(--amber);font-weight:600}
  .link{width:2px;height:22px;background:var(--line);margin:0 auto}
  #detail{margin-top:16px;border:1px solid var(--line);border-radius:10px;padding:14px 16px;background:var(--panel2);display:none}
  #detail pre{white-space:pre-wrap;color:var(--ink);font-size:13px}
  .hint{color:var(--dim);font-size:13px}
</style></head><body>
<header>
  <h1>The Collaboration Room</h1>
  <div class="views">
    <button id="vRoom" class="on" onclick="show('room')">Room</button>
    <button id="vNodes" onclick="show('nodes')">Nodes</button>
  </div>
  <div class="states"><span class="lbl">Room state</span>
    <button data-s="Discussion" onclick="setState('Discussion')">Discussion</button>
    <button data-s="Work" onclick="setState('Work')">Work</button>
    <button data-s="Follow-up" onclick="setState('Follow-up')">Follow-up</button>
  </div>
</header>
<main>
  <section id="room">
    <div id="msgs"></div>
    <div id="executing">The room is executing. Orchestrator input is closed during Work —
      guidance belongs in Discussion. <span id="runCtl"></span></div>
    <div id="composer">
      <input type="text" id="txt" placeholder="Speak in the room…" onkeydown="if(event.key==='Enter')send()">
      <select id="who"><option value="">Public</option></select>
      <select id="ask"><option value="">Address: room</option></select>
      <button onclick="send()">Send</button>
      <button id="askBtn" onclick="askAgent()">Ask agent</button>
    </div>
    <p class="hint">Private messages carry a tag and are enforced by the server: a message tagged for one
      agent is never placed in another agent's context. In Work, use “Run agent” from the Nodes view or here:
      <select id="runSel"></select> <button onclick="runAgent()">Run agent</button></p>
  </section>
  <section id="nodes" style="display:none">
    <div class="row">
      <div class="side" id="agentList"></div>
      <div class="grow"><div id="tree"></div><div id="detail"></div></div>
    </div>
  </section>
</main>
<script>
let state='Discussion', agents={}, sel=null, lastSeq=0;
const $=id=>document.getElementById(id);
function show(v){$('room').style.display=v==='room'?'':'none';$('nodes').style.display=v==='nodes'?'':'none';
  $('vRoom').classList.toggle('on',v==='room');$('vNodes').classList.toggle('on',v==='nodes');}
async function api(p,m,b){const r=await fetch(p,{method:m||'GET',headers:{'Content-Type':'application/json'},
  body:b?JSON.stringify(b):undefined});return r.json();}
async function loadAgents(){const d=await api('/api/agents');agents=d.agents;
  $('agentList').innerHTML=Object.values(agents).map(a=>
   `<div class="agentcard ${sel===a.chain_id?'on':''}" onclick="selAgent('${a.chain_id}')">
     <b>${a.name}</b><div class="st">${a.engine}<br>Status: ${a.status}${a.last_run?'<br>Last run: '+(a.last_run.final||'—')+' · refusals: '+a.last_run.refusals:''}</div></div>`).join('');
  const opts=Object.values(agents).map(a=>`<option value="${a.chain_id}">${a.name}</option>`).join('');
  $('who').innerHTML='<option value="">Public</option>'+Object.values(agents).map(a=>`<option value="${a.chain_id}">Private → ${a.name}</option>`).join('');
  $('ask').innerHTML='<option value="">Address: room</option>'+opts; $('runSel').innerHTML=opts;
  if(sel) drawTree();}
function selAgent(id){sel=id;loadAgents();}
const CATS={api:'CONFIGURATION',role:'CONTEXT ONLY',resources:'ENFORCED',allowed_tools:'ENFORCED',scope:'ENFORCED',task:'CONTEXT · EXAMINATION'};
const TITLES={api:'API',role:'Role',resources:'Resources',allowed_tools:'Allowed Tools',scope:'Scope',task:'Task'};
function drawTree(){const a=agents[sel];if(!a)return;const order=['api','role','resources','allowed_tools','scope','task'];
  $('tree').innerHTML=order.map((k,i)=>`${i?'<div class="link"></div>':''}<div class="node" onclick="nodeDetail('${k}')">
    <div class="cat">Node · <b>${CATS[k]}</b></div><h3>${TITLES[k]}</h3>
    <div class="hint">${summary(k,a.chain.nodes[k])}</div></div>`).join('');}
function summary(k,n){try{
  if(k==='api')return n.provider+' · '+n.model;
  if(k==='role')return n.title+' — '+n.description;
  if(k==='resources')return n.items.map(i=>i.ref+' ('+i.access.join(',')+')').join(' · ');
  if(k==='allowed_tools')return n.capabilities.map(c=>c.name).join(' · ');
  if(k==='scope')return 'May read under: '+n.permit_read_under.join(', ');
  if(k==='task')return n.objective;}catch(e){} return '';}
function nodeDetail(k){const a=agents[sel];$('detail').style.display='block';
  $('detail').innerHTML=`<h3 style="margin-top:0">${TITLES[k]} <span class="cat" style="color:var(--amber)">${CATS[k]}</span></h3><pre>${JSON.stringify(a.chain.nodes[k],null,2)}</pre>`;}
async function poll(){const d=await api('/api/room');state=d.state;
  document.querySelectorAll('.states button').forEach(b=>b.classList.toggle('on',b.dataset.s===state));
  $('composer').style.display=state==='Work'?'none':'';$('executing').style.display=state==='Work'?'block':'none';
  if(d.messages.length!==lastSeq){lastSeq=d.messages.length;
    $('msgs').innerHTML=d.messages.map(m=>{
      const who=m.sender==='orchestrator'?'Ben · Orchestrator':m.sender==='system'?'Room':
        (agents[m.sender]?agents[m.sender].name:m.sender);
      const priv=m.private_to?`<span class="priv">PRIVATE · ONLY VISIBLE TO ${m.private_to==='orchestrator'?'BEN':(agents[m.private_to]?agents[m.private_to].name:m.private_to).toUpperCase()}</span>`:'';
      return `<div class="msg ${m.kind==='agent'?'agent':m.sender} ${m.kind}"><div class="who">${who} · ${m.ts}${priv}</div>${m.text}</div>`;}).join('');
    window.scrollTo(0,document.body.scrollHeight);}}
async function setState(s){await api('/api/state','POST',{state:s});poll();}
async function send(){const t=$('txt').value.trim();if(!t)return;$('txt').value='';
  await api('/api/message','POST',{text:t,private_to:$('who').value||null});poll();}
async function askAgent(){const id=$('ask').value;if(!id)return;
  $('askBtn').textContent='Thinking…';await api('/api/discuss','POST',{chain_id:id});$('askBtn').textContent='Ask agent';poll();}
async function runAgent(){const id=$('runSel').value;await api('/api/run','POST',{chain_id:id});poll();loadAgents();}
loadAgents();poll();setInterval(poll,1500);setInterval(loadAgents,6000);
</script></body></html>"""


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _json(self, obj, code=200):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            pf = Path(__file__).parent / "page.html"
            body = pf.read_bytes() if pf.exists() else PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/api/agents":
            self._json({"agents": {k: {"chain_id": k, "name": v["name"], "engine": v["engine"], "font": FONTS.get(k),
                                       "binding": v["binding"], "role": v["role"], "task": v["task"], "provision": v.get("provision"), "version": v["version"],
                                       "status": v["status"], "last_run": v["last_run"],
                                       "chain": v["chain"]} for k, v in AGENTS.items()}})
        elif self.path == "/api/room":
            self._json({"state": ROOM["state"], "messages": ROOM["messages"]})
        elif self.path == "/api/board":
            self._json({"posts": BOARD["posts"]})
        elif self.path == "/api/dms":
            self._json({"threads": DMS["threads"], "ticker": DMS["ticker"]})
        else:
            self._json({"error": "not found"}, 404)

    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(n) or b"{}")
        if self.path == "/api/board":
            text = (body.get("text") or "").strip()
            if not text:
                return self._json({"error": "empty post"}, 400)
            author = "orchestrator" if body.get("as") == "ben" else "remmy"
            post = board_add(author, text)
            add_message("system", "event",
                        f"{board_name(author)} posted to the community board.")
            return self._json({"post": post})
        if self.path == "/api/dms":
            if ROOM["state"] == "Work":
                return self._json({"error": "The room is executing."}, 403)
            me = "orchestrator" if body.get("as") == "ben" else "remmy"
            action = body.get("action")
            try:
                if action == "propose":
                    t = dm_propose(me, body["to"], body.get("reason", ""))
                    return self._json({"thread": t})
                t = _dm_thread(int(body["thread"])) if body.get("thread") else None
                if action == "send":
                    if t is None:
                        to = body["to"]
                        t = _dm_open_thread(me, to)
                        if t is None:
                            # The hosts' direct line: Ben and Remmy opening
                            # a thread is the orchestrator's act, as with
                            # the private channel — no proposal ceremony.
                            t = dm_propose(me, to, body.get("reason") or
                                           f"Opened by {dm_name(me)}")
                            t["status"] = "active"
                            _dm_persist()
                            ticker_add("opened", f"{dm_name(t['pair'][0])} ↔ {dm_name(t['pair'][1])} — {t['reason']}")
                    return self._json({"result": dm_send(me, t, body.get("text", "")), "thread": t})
                if t is None:
                    return self._json({"error": "no such thread"}, 404)
                if action == "accept":
                    if t["status"] == "proposed" and me in t["pair"] and t["proposed_by"] != me:
                        dm_activate(t, me)
                    return self._json({"thread": t})
                if action == "decline":
                    dm_decline(me, t)
                    return self._json({"thread": t})
                if action == "renew":
                    return self._json({"result": dm_renew(me, t, body.get("objective", "")), "thread": t})
                if action == "close":
                    dm_close(me, t, body.get("class", ""), body.get("conclusion", ""))
                    return self._json({"thread": t})
                if action == "conclude":
                    dm_conclude(me, t, body.get("text", ""))
                    return self._json({"thread": t})
                if action == "publish":
                    dm_publish(me, t, body.get("text", ""))
                    return self._json({"thread": t})
                return self._json({"error": "unknown action"}, 400)
            except (ValueError, KeyError) as e:
                return self._json({"error": f"dm failed: {e}"}, 400)
        if self.path == "/api/state":
            s = body["state"]
            if s not in ("Discussion", "Work", "Follow-up"):
                return self._json({"error": "bad state"}, 400)
            ROOM["state"] = s
            _persist()
            add_message("system", "event", f"Room state → {s} (orchestrator transition, recorded).")
            self._json({"ok": True, "state": s})
        elif self.path == "/api/message":
            if ROOM["state"] == "Work":
                return self._json({"error": "The room is executing. Guidance belongs in Discussion."}, 403)
            if body.get("as") == "remmy":
                board_post("remmy", "agent", body["text"],
                            private_to=body.get("private_to") or None)
            else:
                board_post("orchestrator", "orchestrator", body["text"],
                            private_to=body.get("private_to") or None)
            self._json({"ok": True})
        elif self.path == "/api/discuss":
            if ROOM["state"] == "Work":
                return self._json({"error": "The room is executing."}, 403)
            try:
                self._json({"reply": discuss(body["chain_id"])})
            except Exception as e:
                self._json({"error": f"discuss failed: {type(e).__name__}"}, 500)
        elif self.path == "/api/journal":
            if ROOM["state"] == "Work":
                return self._json({"error": "The room is executing."}, 403)
            self._json(journal_write(body["chain_id"],
                                     body.get("extra_context")))
        elif self.path == "/api/ask":
            if ROOM["state"] == "Work":
                return self._json({"error": "The room is executing."}, 403)
            try:
                if body.get("to"):
                    r = ask_private(body["to"], body["text"], body.get("as", "remmy"))
                    self._json(r if isinstance(r, dict) else {"reply": r})
                else:
                    self._json({"replies": ask_room(body["text"], body.get("as", "remmy"))})
            except Exception as e:
                self._json({"error": f"ask failed: {type(e).__name__}"}, 500)
        elif self.path == "/api/announce":
            if ROOM["state"] == "Work":
                return self._json({"error": "The room is executing."}, 403)
            try:
                self._json({"replies": announce_room(body["text"], body.get("as", "remmy"))})
            except Exception as e:
                self._json({"error": f"announce failed: {type(e).__name__}"}, 500)
        elif self.path == "/api/work-ask":
            if ROOM["state"] == "Work":
                return self._json({"error": "The room is executing."}, 403)
            try:
                self._json({"reply": ask_work(body["chain_id"], body["text"], body.get("as", "remmy"), body.get("reply_kind", "office"))})
            except Exception as e:
                self._json({"error": f"work-ask failed: {e}"}, 500)
        elif self.path == "/api/work-receipt":
            try:
                self._json({"receipt": record_receipt(body["chain_id"], body["assignment"], body["materials"], body["state"], body.get("outcome_proposed", False))})
            except Exception as e:
                self._json({"error": f"work-receipt failed: {e}"}, 500)
        elif self.path == "/api/talk":
            if ROOM["state"] == "Work":
                return self._json({"error": "The room is executing."}, 403)
            self._json(talk(int(body["max_turns"]) if body.get("max_turns") else None))
        elif self.path == "/api/swap":
            if ROOM["state"] == "Work":
                return self._json({"error": "Engines are swapped between runs, not during one."}, 403)
            try:
                self._json({"swap": swap_api(body["resident"], body["binding"])})
            except Exception as e:
                self._json({"error": f"swap failed: {type(e).__name__}: {e}"}, 500)
        elif self.path == "/api/assign":
            if ROOM["state"] == "Work":
                return self._json({"error": "Roles are assigned between runs, not during one."}, 403)
            try:
                self._json({"assignment": assign_role(body["resident"], body["role"])})
            except Exception as e:
                self._json({"error": f"assign failed: {type(e).__name__}: {e}"}, 500)
        elif self.path == "/api/assign-task":
            if ROOM["state"] == "Work":
                return self._json({"error": "Tasks are assigned between runs, not during one."}, 403)
            try:
                self._json({"assignment": assign_task(body["resident"], body["task"])})
            except Exception as e:
                self._json({"error": f"assign-task failed: {type(e).__name__}: {e}"}, 500)
        elif self.path == "/api/provision":
            if ROOM["state"] == "Work":
                return self._json({"error": "Provisioning happens between runs, not during one."}, 403)
            try:
                self._json({"provision": provision(body["resident"], body["task"], body["document"])})
            except Exception as e:
                self._json({"error": f"provision failed: {type(e).__name__}: {e}"}, 500)
        elif self.path == "/api/scope":
            if ROOM["state"] == "Work":
                return self._json({"error": "Scope is issued between runs, not during one."}, 403)
            try:
                self._json({"scope": set_scope(body["resident"], body["permit_read_under"])})
            except Exception as e:
                self._json({"error": f"scope failed: {type(e).__name__}: {e}"}, 500)
        elif self.path == "/api/font":
            if ROOM["state"] == "Work":
                return self._json({"error": "Fonts are chosen between runs, not during one."}, 403)
            try:
                self._json({"font": set_font(body["resident"], body["font"])})
            except Exception as e:
                self._json({"error": f"font failed: {type(e).__name__}: {e}"}, 500)
        elif self.path == "/api/run":
            if ROOM["state"] != "Work":
                return self._json({"error": "Runs happen in the Work state."}, 403)
            try:
                self._json({"result": work_run(body["chain_id"])})
            except Exception as e:
                AGENTS[body["chain_id"]]["status"] = "FAILED"
                add_message("system", "event", f"Execution FAILED · {type(e).__name__} · the room remains in Work; return to Discussion when ready.")
                self._json({"error": f"run failed: {e}"}, 500)
        else:
            self._json({"error": "not found"}, 404)


if __name__ == "__main__":
    for _rid in AGENTS:
        ensure_journal(_rid)  # auto-generation at seating (Ben, 2026-11-29)
    if STATE_FILE.exists():
        saved = json.loads(STATE_FILE.read_text())
        ROOM.update(saved)
        ROOM["seq"] = max((m["id"] for m in ROOM["messages"]), default=0)
        # Ben's tags, applied to the standing record once (2026-12-03):
        # every speech message already in the room gets its author's
        # marker appended, in the server's own memory — the boot
        # event below then persists the tagged record whole. The
        # pre-tag bytes stand in the restart snapshot taken by
        # restart-room.py before this boot.
        for _m in ROOM["messages"]:
            if _m["kind"] in SPEECH_KINDS:
                _m["text"] = stamp_text(_m["sender"], _m["text"],
                                        _m["ts"])
        add_message("system", "event", "Room restored from its record — the shared memory survives restarts.")
    else:
        add_message("system", "event", "The room is open. State: Discussion. Two agents are seated.")
    ThreadingHTTPServer(("127.0.0.1", 8791), H).serve_forever()
