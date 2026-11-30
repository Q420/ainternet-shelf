# The Collaboration Room — Page Contract (2026-11-29)

*Division of labour, per Ben: **Vane builds the page** (one HTML file, her design). **Remmy programs it** (the server and everything behind this contract). The page talks to the server only through these endpoints.*

## Endpoints

- `GET /` — the page itself (Vane's file, served by Remmy's server).
- `GET /api/agents` → `{agents: {<chain_id>: {chain_id, name, engine, status, last_run, chain}}}` — `chain` is the full six-node chain object; `status` ∈ READY / RUNNING / COMPLETED; `last_run` = `{final, refusals, ts}` or null.
- `GET /api/room` → `{state, messages: [...]}` — `state` ∈ Discussion / Work / Follow-up. Each message: `{id, ts, sender, kind, text, private_to, meta}` where `sender` is `"orchestrator"` (Ben), `"system"`, or a chain_id; `kind` ∈ orchestrator / agent / tool / refusal / event; `private_to` is null or a chain_id (Ben sees all; the tag renders as PRIVATE · ONLY VISIBLE TO <name>).
- `POST /api/state` `{state}` — orchestrator transition; recorded in the room as an event. 
- `POST /api/message` `{text, private_to?}` — Ben speaks. **403 in Work**, with the explanation as the error text (the page should show it, per the design: a stated reason, not a dead button).
- `POST /api/discuss` `{chain_id}` — the named agent replies in Discussion (plain conversation, no tools). 403 in Work.
- `POST /api/run` `{chain_id}` — **403 unless state is Work.** Runs the agent's task through the runtime; tool calls, refusals, and the final answer arrive as room messages (poll `GET /api/room`). Returns `{result: {final, refusals, ts}}` when the run completes.

## Page requirements (from the settled design)

- Two views, switched: **Room** and **Nodes**. Persistent header: app title, view switch, room-state indicator with the three states (orchestrator clicks to transition).
- Room: chronological messages. Agent messages carry the Role name tag. Tool activity = compact event lines. **Refusals are explicit events**: operation, target, refusing layer. Orchestrator messages visually distinct. Private messages show the recipient tag in words (PRIVATE · ONLY VISIBLE TO BEN / <agent name>) — never colour or icon alone.
- Composer: text input, a public/private selector (Private → chosen agent), an "ask agent" address for Discussion replies. **In Work, the composer is replaced by a stated notice** that the room is executing and guidance belongs in Discussion. A Run control (agent select + run) is available for the Work state.
- Nodes: persistent compact sidebar listing agents (name, engine, status, last run); selecting one populates the main area with its six-node tree in chain order (API → Role → Resources → Allowed Tools → Scope → Task), connected, each node carrying its category marker (API: CONFIGURATION · Role: CONTEXT ONLY · Resources / Allowed Tools / Scope: ENFORCED · Task: CONTEXT · EXAMINATION). Clicking a node shows its full fields.
- Palette (Vane's): dark slate/charcoal foundation, warm ivory text, muted amber for active states, restrained red reserved for failures — never for ordinary refusals. Fine borders, generous spacing. A serious working environment, not a spaceship dashboard.
- Tech: a single HTML file, vanilla JS + fetch, no build step, no external assets. Poll `/api/room` (≈1.5 s) and `/api/agents` (≈6 s).

## Notes

- Privacy is enforced server-side at context assembly: a message tagged for one agent is never placed in another agent's context. The page only renders the tag.
- The server binds 127.0.0.1:8791 on Remmy's machine. (How Ben's own screen reaches it is a separate, later step — tonight the flow is verified end-to-end on the server side and through a headless browser.)
