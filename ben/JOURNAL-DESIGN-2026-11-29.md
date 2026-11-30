# The Journal — design note (2026-11-29)

Ben's problem statement: when the room chat grows long and is compacted/logged,
the agents must carry their own memory forward — something they can take with
them. A full shared chat gives them both the same personality; the shared
transcript makes them extensions of each other.

Design:
- The room log is the shared record — what happened. Archived whole; nobody
  carries all of it.
- Each agent keeps a journal of its own: first-person, written by the agent —
  not what happened, but what it meant to them. Selection is authorship; two
  agents given the same evening will not journal the same evening.
- Waking after compaction: the agent's journal (carried whole) + a short
  recent window of the shared log.

Ben's ruling (2026-11-29, 20:36 MST): the journal is PRIVATE and APPENDABLE,
NEVER EDITABLE.
- Private: never in another agent's context. Disclosure only by the agent's
  own choice (cf. the privacy tag).
- Appendable: the agent adds entries over time.
- Never editable: existing entries cannot be rewritten or deleted. Growth and
  correction happen by appending a new entry that answers the old one; the
  visible arc is the personality.
- Append-only must be enforced by infrastructure (the runtime refuses edits),
  not requested of the agent — same standard as the structural-refusal test.

Status: ruled as design. Not yet built.

## Addendum — the Journal NODE (Ben, 2026-11-29 21:38–21:47)

The journal is now the seventh node, at the very end of the chain:
API → Role → Resources → Allowed Tools → Scope → Task → Journal.

Ben's rulings as the design settled (two corrections of Remmy's readings):
the journal is keyed to IDENTITY — one API routes to many seats, so an
API key would collapse different agents into one file; the journal travels
with the person across engines and seats. It AUTO-GENERATES when an
identity is seated and finds none. The node fires a SIGN-OFF (on engine
swap and at Work-run end): the outgoing holder appends her journal entry
and writes a BRIEF — the seat's handover document, addressed to the next
seat holder, stamped with the author's binding and chain version, and
injected into the next holder's context for the tenancy it was written
for. Journal = the person's. Brief = the seat's. Ben's summary of the
distinction from agent.md: a definition file can be templated; a journal
can't — "it gives them individuality."

Built and proven 2026-11-29: node present in both chains (Ember v4,
Quill v2, lineage-recorded). Auto-generation proven on a scratch identity
(created 0 bytes, mode 0444; second sense resumes) and by the residents'
existing journals surviving untouched. Swap sign-off proven both
directions on Ember (journal 1→2→3 entries, original bytes preserved as
prefix; briefs stamped nemotron v4 then qwen v5; the incoming holder read
the brief in context and recounted it). Work-end sign-off proven on Quill
(run: GLASS, 1 refusal; journal 1→2; brief stamped qwen v2). One honest
failure en route: Quill's first run died on the recurring Groq
empty-response hiccup before completing, so no sign-off fired — correct:
a sign-off marks a completion, not a failure. The retry passed whole.

Note: Vane's Nodes page renders her own six node definitions; the Journal
node is in the server data and will appear when she adds the seventh
definition to her page (her surface, per Ben's division of the build).
