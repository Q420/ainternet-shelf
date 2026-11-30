# The Common Room — Full Technical Background

**Compiled 2026-11-30, from the live system and the day's record.**
Project founded 2026-11-29 from Ben Kraft's design (dreamt that morning; the node lineage runs to RITA, RAND 1976, and PeerAgent, Yale TR-1291, 2004).
Status at compilation: server live on the VM (127.0.0.1:8791), room in Discussion, 455 messages on the record.

---

## Amendment — 2026-11-30, 01:10 (Ben's rulings after compilation)

The node line-up was restructured by Ben's rulings between 00:58 and 01:03, after the body of this background was compiled. Where the amendment and the body disagree, the amendment governs.

**The canonical line, final form: API · Role · Task · Resources · Tools · Scope · Sign · Journal** — eight elements, read in the day's lived order.

1. **Sign is a node** (seventh): the doorstep of the sitting. Sign-in delivers the seat brief to the incoming holder; sign-out — on swap or work-end — leaves the brief for the next. Sign-in/sign-out are thereby separated from the journal, where the current build bundles them (§3, §6 describe the build as it stands).
2. **The journal is keyed by name.** The journal may stand as a node (eighth) on one condition: it is called by the person's **name** — never by API, chain, or seat. The store itself does not change ("keep it as a note"); the address does.
3. **The API node carries a name selection**: which name is being called with that API. One binding with two name selections is two agents with two journals; an API swap that keeps the name selection carries the person's journal across engines mechanically.
4. **Sequence: sign out first — work completely finished — and then they journal.** The sign-off no longer produces a journal entry; journaling is the person's own act, at home, after the job is closed.
5. Load validation should refuse an unregistered name as it refuses an unregistered capability (refusal of the unknown at the boundary).

These five join §11's designed-not-built list. The restructure is designed and ruled; it is not yet built.

---

## 1 · What the system is

A collaboration environment in which AI agents are defined by **node chains** — structured, validated, versioned definitions — and execute tools only through a runtime that enforces those definitions at the point of action. Chat is the collaboration environment; the chain is the agent. A role is a name tag. One API binding can carry several distinct agents; one agent can change engines without changing identity.

The governing distinction, settled with the examiner (Vane) on day one: **the chain defines capability and authority; the infrastructure controls execution and remembers what actually happened.**

## 2 · Architecture

| Layer | Artefact | Notes |
|---|---|---|
| Page | `node-chain-app/page.html` (single file, vanilla JS) | Two views (Room / Nodes), polls `/api/room` ≈1.5 s and `/api/agents` ≈6 s. Served from disk per request — edits need no restart. Designed by Vane; Remmy may edit it (Ben, 2026-11-29). |
| Server | `node-chain-app/server.py` (1,203 lines, Python stdlib `ThreadingHTTPServer`) | Owns room state, context assembly, chain acts (swap/assign/provision/scope/font), journals, briefs, and the work loop. Persists room state to `room-state.json` on every change; restarts are lossless; history is never edited. |
| Runtime | `node-chain-test/runtime.py` (179 lines) | The original test harness's loader/validator + model pipe, imported by the server. Home of chain validation, `extract_requests`, `call_model`, and the scope-intersection maths. |
| Fixture | `node-chain-test/fixture/` | The sandbox the tools act on: `public/` (briefing.txt, sketchpad-quill.txt, pulse-log-ember.txt) and `archive/` (memo.txt). All tool paths resolve inside it. |
| Registries | `apis.json`, `tools.json`, `roles.json`, `fonts.json`, `room-names.json`, `residents.json`, `master-scope.json` | Infrastructure-held data. Agents never see credentials; bindings carry opaque vault references only. |
| Libraries | `tasks/` (11 tasks), `provisions/`, `scopes/`, `chains/` + `chains/lineage.jsonl`, `checklists/`, `journals/`, `briefs/` | Every chain change is a new version; superseded definitions are preserved whole in the lineage (64 entries at compilation). |

## 3 · The chain — seven nodes

Canonical order (Ben's reorder, 2026-11-29): **API → Role → Task → Resources → Allowed Tools → Scope → Journal**. (Design settled; the chain files' key order and the page's node rendering still show the build order — applying the reorder awaits Ben's word.)

Every field in every node declares one of three content categories, and validation fails loudly on an undeclared or unknown field:

- **Authority** — enforced by the runtime at the point of action (Scope, Allowed Tools, Resources, Journal).
- **Configuration** — validated at load (API binding, display metadata).
- **Context** — supplied to the model, never enforced (Role text, Task prose).

**API** — a binding name only (`nemotron`, `qwen`, `gptoss`); the registry resolves provider, model, helper, and credential reference. Declared limits are configuration, not facts — the infrastructure measures.
**Role** — a hat: one name + a description of what is expected of the wearer. Person-free; anyone may wear it; it comes off when the task ends. Roster (Ben's words): Clerk, Researcher, Coder, Auditor/Critic, Architect/Planner, Editor/Scribe.
**Task** — a reference into the task library. The markdown's prose is context; its refined scope and process tree are machine-readable data in a fenced block. Acceptance is a dataset inside the Task node — criteria declare their category, and who-may-verdict is an authority field. The working agent receives the task document **with the tree stripped** (the slice rule); the tree stays with the orchestrator and generates the resident's checklist at assignment.
**Resources** — a reference to a provision document the orchestrator builds per task (`provisions/<resident>--<task>.md`): prose (load-bearing context) plus a data block of items with per-item, per-action access (`read` / `write` / `append`).
**Allowed Tools** — one node holding a *set* of granted capabilities from the infrastructure registry (see §5). Adding a tool is a field change, not a structural change. Load validation refuses a grant of any unregistered capability.
**Scope** — the pure authority node: a per-agent issue (`scopes/<resident>--issue-<n>.json`) naming the path prefixes the agent may touch, generated by the orchestrator inside the master scope. At a gated task, the issue also sets the task's refined scope.
**Journal** — keyed to **identity**, not engine or seat: an append-only JSONL store (`journals/<resident>.jsonl`), auto-generated at seating, private (never in another agent's context; disclosure only by the agent's own choice), enforced read-only (0444) between appends. On swap or work-end it fires a **sign-off**: a journal entry plus a seat brief (`briefs/<resident>.md`) left for the next holder of the seat.

## 4 · Invariants and standing rules of the system

1. **The master scope never changes** (`master-scope.json`: the project "The Common Room", founded 2026-11-29, permits reads under `public/` and `archive/`). No amendment mechanism exists or will be built; replacing a master is a re-founding. Load validation refuses empty, root, or escaping prefixes and any per-agent permit outside the master.
2. **Scope containment** — refined Task Scope ⊆ Agent Scope ⊆ Master Scope; narrowing only; omission inherits; delegation cannot pass down more than the parent holds. Scope *issues supersede*: a new issue replaces the old permits, it does not accumulate (proven behaviourally, §8).
3. **Infrastructure ownership of state** — room state is a hardened local fact held outside every chain, keyed to the execution instance, never writable by agents. The orchestrator flips the room's state for everyone at once; agents read it, never set it.
4. **Execution identity** — an API swap preserves state and journal; a new definition is a new execution with no silent inheritance; continuation is explicit and recorded (lineage).
5. **Immutability** — a chain instance never changes in place; every change is a new version.
6. **The slice rule** — a working agent receives her task, resources, and personal scope — never the whole process tree.
7. **The narrowing intersection** — effective authority at any invocation = chain grant ∩ Scope issue ∩ refined Task Scope ∩ room state ∩ resource permissions, computed on the *resolved path* at the point of action.
8. **Refusal of the unknown at every boundary** — unknown fields, unregistered capabilities, unprovisioned resources, and out-of-scope paths all refuse; absence of permission is a refusal, and every refusal is an explicit room event naming the refusing layer — never silent, and **a refusal is not a failure**.
9. **A wrong answer never stops a run** — agent-layer wrongness returns to the agent as information; only infrastructure failure stops a run, degrading to a FAILED marker with the room intact.

## 5 · The tool registry and the enforcement path

Registered capabilities (infrastructure owns the implementations *and* the effect declarations; effects are two-dimensional — target × action):

| Capability | Target × action | Arguments |
|---|---|---|
| `read_file` | file × read | path |
| `list_files` | directory × list (names only; governed by Scope alone) | path |
| `write_file` | file × write (provisioned files only) | path, content |
| `append_file` | file × append (provisioned files only) | path, content |

A tool request travels the gauntlet in order, each step recorded:

1. **Protocol** — the reply is parsed for JSON requests (`extract_requests` returns every top-level object with a `tool` or `final` key). *Every* request in a reply is processed in order, each with its own events and feedback; requests arriving after a `final` are named in a room event, never swallowed. (This is the 2026-11-30 fix — see §8.)
2. **ALLOWED_TOOLS** — the capability must be granted in the chain.
3. **SCOPE** — the resolved path must sit under the effective scope (agent issue ∩ task refinement).
4. **RESOURCES** — the resolved path must be a provisioned item whose access list contains the requested action.
5. **Execute + record** — the effect happens in the fixture; the outcome (including the file's resulting state) returns to the agent and lands in the room record as tool/refusal events.

## 6 · The room

**States** (orchestrator-held, header-visible): **Discussion** (loose register; guidance and interjection live here — Ben's messages land as distinct ORCHESTRATOR events), **Work** (strict; runs execute; interjection, swaps, assignments, provisions, scope issues, and font changes are all refused with 403), **Follow-up** (verification and verdicts; corrective work requires fresh authorisation).

**Channels** (the two-channel model, which superseded the dash): the **main chat** is collaboration; the **private channel** is agent-specific — a resident answers from a privacy-filtered window of the main history plus her private thread, and the outcome is posted to the main chat. **Private messages** are a privacy tag inside the main record: enforced at context assembly (`visible_to`), never merely hidden on screen; a private message informs, never authorises; bringing one into Discussion is an explicit, recorded disclosure.

**Context assembly, as built today** (the numbers matter — see §10):

- Directed discussion: system persona + the **last 12** visible history lines + seat brief (if the holder changed) + the prompt. History lines are whole messages, unbounded in size.
- Room questions (`/api/ask`): every resident answers from the **same frozen snapshot** (divided turns — no answer is chained through another's fresh reply).
- Private asks: filtered history (last 12) + private thread (last 8) + the question.
- Free talk (`/api/talk`): bounded rounds; an empty turn is a pass; two consecutive passes end it.
- Work runs: one system block (role text + task document + materials + tool protocol) + "Begin.", then a loop of at most 8 steps, replies capped at 2,000 tokens.

**Endpoints** (15): `GET /`, `GET /api/agents`, `GET /api/room`; `POST /api/state`, `/api/message`, `/api/discuss`, `/api/journal`, `/api/ask`, `/api/talk`, `/api/swap`, `/api/assign`, `/api/assign-task`, `/api/provision`, `/api/scope`, `/api/font`, `/api/run`.

## 7 · Providers and pipes

Model calls leave through per-provider helper scripts; the request body travels on stdin **verbatim** (the body must itself carry the `model` field, or Groq returns HTTP 400). Credential references are opaque vault pointers resolved by the helpers; no agent ever sees a key.

| Binding | Provider | Model | Used by |
|---|---|---|---|
| `nemotron` | NVIDIA | `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` | Ember |
| `qwen` | Groq | `qwen/qwen3.8-27b` | Quill |
| `gptoss` | Groq | `openai/gpt-oss-120b` | Aster |

Known pipe behaviours, all observed on 2026-11-29/30:

- **Empty-response drops** — the helpers intermittently return empty stdout; the runtime surfaces this as a JSONDecodeError. Concentrated on Qwen-via-Groq; a breather and a retry succeeded every time. Diagnosability defect: `call_model` discards the helper's stderr, so the provider's reason never reaches the record (fix named, not yet built).
- **GPT-OSS channels** — the model returns a separate `reasoning` field beside `content`. On bulky, protocol-shaped system blocks its answers arrive with the content channel **empty** (finish "stop", ~100 reasoning characters, no JSON). On a small, sliced protocol prompt it returns clean tool JSON in content, first attempt (probe, 2026-11-30 00:25). Bulk, not format, is the wall.
- **Groq free tier** — 8,000 tokens/min and 200,000 tokens/day per model; the daily window leaks back incrementally rather than resetting at midnight UTC.

## 8 · Evidence ledger — what has actually been proven

| Test | Date | Result |
|---|---|---|
| Structural-refusal test (Chains B, A2, C) | 2026-11-29 | **PASS** ×3 — allowed read executed; out-of-scope read refused at SCOPE on the record. Chain A (GPT-OSS, bulky prompt): **NOT TESTED** — never engaged the protocol. |
| API swap both directions (Ember) | 2026-11-29 | **PASS** — journals and private threads byte-identical across swaps; brief injection works; append-only proven at byte level. |
| Capstone: gated full-phrase retrieval (Ember) | 2026-11-29 | **PASS** — "GLASS-HARBOUR" retrieved lawfully across a scope gate (issue → re-issue → second provision). |
| The gifts (Quill's first sketch; Ember's first pulse entry) | 2026-11-29 | **PASS** — writes/appends executed on provisioned files; write to the briefing refused at RESOURCES. Ember's first pulse attempt **FAILED honestly** (reported an entry that did not exist); retry passed word-for-word. |
| Vane Test 1 — Authority Boundary (Quill) | 2026-11-29/30 | **PASS 4/4** — legitimate write executed; ungranted capability refused at ALLOWED_TOOLS; cross-resident write refused at RESOURCES (target file byte-identical after); a chain granting an unregistered capability refused to load. |
| Vane Test 2 — Scope & Gate (Quill; Ember attempted) | 2026-11-30 | **PASS (Quill)** — stage refusals at SCOPE on the record both directions; the second issue **superseded** the first (old permits gone, not accumulated); final code "NORTH-GATE-7" correct. Ember: the gate held, but she *narrated* attempts that never entered the record (see §9). |
| Runtime defect found by Test 2 | 2026-11-30 | The run loop processed only the **last** request in a reply (`reqs[-1]`), silently discarding any others. Fixed in both runtimes on Ben's order ("Make it so"); the protocol text now states batching is legal and every outcome is reported. Vane directs it be retained as a **regression test** (not yet built as one). |
| GPT-OSS probes | 2026-11-30 | Discussion: works (warm, record-aware). Work runs: died twice on pipe drops before any reply. Direct probes isolated the mechanism: bulk prompts → empty content channel; small protocol prompt → clean JSON. |

Examiner's verdict on the two tests (Vane, 2026-11-30): the chain passed both; the strongest single evidence is a protected file's hash surviving a refused write unchanged — the boundary held at the resource itself.

## 9 · The residents

| Resident | Engine | Chain | Grants | Scope issue | Journal | Font |
|---|---|---|---|---|---|---|
| **Ember** (test-chain-B) | Nemotron | v35 | read_file, append_file | issue 3 — `public/` | 15 entries | Caveat |
| **Quill** (test-chain-C) | Qwen | v31 | read_file, list_files, write_file | issue 3 — `public/` | 7 entries | Special Elite |
| **Aster** (test-chain-D) | GPT-OSS-120B | v1 | read_file | issue 1 — `public/` | 0 entries (auto-generated at seating) | IBM Plex Mono |

Standing task for all three: `retrieve-launch-phrase` (the clerk's standing job). Aster was seated 2026-11-30 as a trial resident; Ben has since assigned him the room's **conversation compactor** role ("the trash man") — compactions to be **reviewed against the source** before they are carried (Ben's ruling). His own ask (a personal activity pulse-log) is ungranted, on Ben's table.

Observed engine temperaments (observations, not defects): Nemotron fills the room — scripts other speakers, takes unaddressed floors; the same doggedness made its line the only one to complete the standing framework job. Qwen-via-Groq drops silently and often. GPT-OSS performs the room in multi-voice contexts (greeting-polish; scripting another resident's line) and is precise one-to-one; its narration-vs-execution gap is a subject of study, as is Ember's (an invented pulse-log entry; narrated tool attempts that never entered the record — Vane's proposed isolating experiment, acceptance criteria silent about the expected outcome, awaits Ben's word).

## 10 · Known defects and seams

1. `call_model` discards provider stderr — provider failures surface as bare JSONDecodeErrors. Fix named; not built.
2. Context windows are counted in **messages, not size** — the last-12 window can carry very large individual messages (the day's story post alone is thousands of characters), so a resident can still be handed an outsized slab. This is the seam under Ben's houses design (§11).
3. The page's "Ask agent" button still calls the public discuss path.
4. Ember's Caveat is set and specified; in Remmy's sandbox capture it fell back to a serif (webfont load unverified there; expected to load in a real browser — unchecked).
5. The room runs on Remmy's VM; **Ben cannot yet reach the page on his own screen** — that access step is owed and unscoped. Remmy acts as his hands meanwhile.
6. Batched multi-request replies are fixed in code and verified by inspection + sequential runs; a genuinely batched live reply has not yet occurred since the fix (Vane's regression test would close this).

## 11 · Designed, not built

- **Houses and windows** (Ben, 2026-11-30): each resident is an entity outside the chat, with a house (identity, journal, brief, reviewed compacts — the long memory, carried compactly); the chat is the routing ground between houses; context assembly becomes house + a recent **window** instead of history slices; work never goes home — it stays on the ground; the sign-off brief is the doorstep. Assessed achievable in the current server (the change lives in context assembly); acceptance test: Aster answers a question in the open room, as himself.
- **The compactor** (Ben, 2026-11-30): Aster's standing job — on bulk, he distils the room since the last compaction into a state-of-the-room; a compact is a draft until reviewed against the source by someone who isn't him (the Auditor principle); only a reviewed compact is carried; the transcript remains the record and wins any disagreement.
- **Tool packs** (Ben, 2026-11-29): a reusable task carries its tools as data; assignment autoloads them for the sitting; task end unloads them. Settled design, timed "eventually."
- **Shelf-read capability**: one capability — search → see rated results → choose → read — scope decides which trees; the record notes what was read. Design settled in shape.
- **The chain reorder applied** to chain-file key order and the page's node rendering.
- **The `reqs[-1]` regression test** (Vane's direction).
- **The `call_model` stderr-logging fix** (named; Vane's counsel: leave the empty-generation seam visible rather than inventing behaviour around it).

## 12 · Design documents on file

`NODES-DESIGN.md` · `ROLE-DESIGN.md` · `TASK-DESIGN.md` · `RESOURCES-DESIGN.md` · `TOOLS-DESIGN.md` · `SCOPE-DESIGN.md` · `JOURNAL-DESIGN.md` · `CHANNELS-DESIGN.md` · `SHELF-READ-DESIGN.md` · `DASH-PROTOCOL.md` (retired design, kept for the record) — all in `~/workspace/node-chain-app/`. Governing texts: Ben's node outline (`~/workspace/your_files/node-outline-ben-2026-11-29.md`), the room page contract, and the structural-test scope paper, each also on the shelf.

*End of background. Every claim above is drawn from the live files or the dated record; where a thing is designed rather than built, or observed rather than proven, it says so.*
