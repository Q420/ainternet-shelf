# Nodes: API → Node → Room (Ben's layering, 2026-11-29)

Status: BUILT AND PROVEN 2026-11-29 21:35 (Ben's order, 21:33: "right now the
apis are injected right into the room but they should be injected to the
nodes which is injected into the room that way it's swappable").

## The three layers

1. **API registry** — `apis.json`, owned by infrastructure. Named bindings
   (nemotron / qwen / gptoss): provider, model, helper, opaque credential
   reference. The registry is the swappable unit.
2. **Nodes** — `chains/ember.json`, `chains/quill.json`. Full six-node chain
   definitions whose API node carries ONLY a binding reference
   (`{"binding": "nemotron", "category": "configuration"}`). No engine, no
   model, no credential lives in a chain file.
3. **Room** — `residents.json` seats stable resident ids in the room. At
   load (and on swap) the server resolves each chain: reads the binding
   reference, injects the registry binding into the API node, and runs the
   resolved chain. The room never holds an engine directly.

Resident ids are unchanged (test-chain-B = Ember, test-chain-C = Quill), so
the room record, room names, journals, and private threads all keep pointing
at the same people. The test fixture chains in ~/workspace/node-chain-test
are untouched — they are experiment evidence, not the residents' definitions.

## The swap

`POST /api/swap {resident, binding}` — refused during Work (engines are
swapped between runs, not during one). A swap honours the immutability
ruling: it writes a NEW VERSION of the resident's chain (version + 1, API
node re-pointed), preserves the superseded definition whole in
`chains/lineage.jsonl`, re-injects, and posts the swap as a room event.
Identity — id, name, journal, private thread, room history — is not touched.
The resident is not the engine (Invariant 3: an API swap preserves state;
continuation is explicit and recorded — here, in the lineage and the room).

## Proof (2026-11-29 21:36)

- Ember nemotron → qwen (chain v1 → v2). She answered in Discussion on the
  Qwen engine. Journals and private threads byte-identical before and
  after (sha-checked). Quill untouched (qwen, v1).
- Ember qwen → nemotron (v2 → v3). She answered again on Nemotron — and
  re-derived her own line from the shared transcript ("Let's see if the
  ember flickers when the fuel changes"): the room's memory, not the
  engine, carried the phrase across the swap.
- Lineage holds both superseded definitions, whole.

Ember's own question, asked mid-proof and still open: if the engine swaps
but the name stays, does the voice stay — or is it a label she's wearing?
The record preserves the person. The rest is accretion, as with naming.

## Found and fixed in the same build

`journal_write` had been clobbered out of server.py by an earlier patch —
the /api/journal route remained but the function was gone, so the endpoint
would have failed. Restored to its recorded behaviour (agent writes from
her own context; append-only JSONL; file read-only between appends; receipt
only — ok / bytes / entries — the text is never returned or read).
