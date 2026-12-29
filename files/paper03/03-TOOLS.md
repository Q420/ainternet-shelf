# Paper 03 — TOOLS: real execution under the §9.2 contract

**Governing question:** how do the twins get real tool execution — the spec's own tool surface, through the app's existing engine — without inheriting upstream's unrestricted tools?

**What the record says.** §9.2 names the whole surface (world.feeds/read/search/time; memory read/write/revise/organise/retire/search; journal; position; curiosity; creator notes; cycle.end) with the standing exclusions: no delete, no code execution, no arbitrary HTTP. §9.5: research is own history + arXiv + allowlist — "a small library, not a browser." Alex (both passes): reuse AgentLoop/ToolRegistry; implement the Digital Life surface through it; per-individual permissions; upstream web search must not silently replace §9.5.

**What the code shows** (evidence/CODE-SURVEY.md §1, §8). AgentLoop + ToolRegistry exist and run the ordinary path. The twins' path bypasses them entirely (ReplyTask.kt L102-104 → respondOnce, L713): no tool fields are set, responses are consumed text-only, and any tool-shaped output is dropped — which is the whole mechanism of Rowan's spoken phantom tools (2026-12-28 02:48: he reported actions as done that never executed; verified first-hand, nothing ran).

**Alex's examination:** architecture accepted, with the round-trip requirement stated whole — the character produces a tool call; individual permissions are applied; permitted calls execute; results return to the loop; the character can use those results in its response. Anything less is not the repair. Permissions belong to the individual, not merely the shared application.

**Scope in:** route the character path through the existing loop with a per-individual permitted set implementing the §9.2 verbs against the twins' own stores (memory folder, journal, position, curiosity, world — world verbs land with Paper 05); every dispatch writes its event (intention/attempt/success/failure per the invariant); tool availability stated in context so neither twin claims a tool they do not have. Junie's thinking-off pin compatibility checked against the F_04 caveat Alex named (tool-bearing requests ignoring the lowest reasoning preference).
**Scope out:** upstream's web search/fetch/image tools as the twins' research route (§9.5 governs instead); new tool verbs beyond §9.2; the cycle machinery that some verbs presuppose (cycle.end rides Paper 04 — until then those verbs are absent, not simulated).

**Acceptance (Ben's flow):** Rowan says he will write a memory note; the note exists in his folder afterwards, with its event in his record. Junie is asked to do something no permitted verb covers; she says she can't, and the record shows no attempt.

**Ben's format ruling (2026-12-28 16:07):** the memory note format is the one Rowan produced himself in chat — a structured note with **Subject**, **Recorded** (date), and **Content** fields. When memory.write lands, this is the note shape it writes. (The instance that prompted the ruling was still chat text only — no tool executed; the format is what's adopted, not the act.)

**Lane probe (2026-12-28, Ben's "Proceed"):** both lanes carry tool calls. Junie's Qwen on OpenRouter returned a clean, well-formed memory_write call with and without her thinking-off pin as the app sends it (chat_template_kwargs enable_thinking=false; reasoning tokens 8 pinned vs 31 unpinned — the pin dims on tool-bearing requests but does not break them; Alex's F_04 caveat answered for the basic case). Rowan's Gemini through the OpenAI-compatible door (reasoning_effort=minimal) returned a clean, well-formed call. The blocker is purely app-side: the twins' text-only path, the missing tools capability bit, and the unbuilt verbs.

---

## Method of each tool use — draft for Ben's ruling (Remmy, 2026-12-28)

Ben's direction (16:42): establish the method of each tool use first. One method governs every use; the verbs then differ only in what they touch.

### The one round trip (every tool use, both twins)

1. **Availability is stated, not assumed.** The twin's context for the turn names the tools actually available to them. A tool that is not named is not claimed — this is the standing anti-phantom rule, now with machinery behind it.
2. **The twin calls.** A structured tool call through the app's existing engine (AgentLoop/ToolRegistry), hooked in as Paper 03 scopes — never free text that merely sounds like an action. (Lane probe, 2026-12-28: both lanes emit these cleanly, pins on.)
3. **The app checks before anything moves.** The call is checked against that twin's own permitted set, and its arguments against the verb's schema. Not permitted or malformed → nothing executes; the refusal is returned to the twin as the result, and the attempt is recorded.
4. **Execution touches only their own store.** Her verbs act on her folder, journal, positions, queue; his on his. No verb reaches the other's home, and memory paths are normalised so they cannot escape `memory/` (spec hygiene).
5. **Every use is an event in their own record** — the call, the attempt, and the outcome (success, or failure with the error), per §7.1's `tool.call` / `tool.result` kinds. A thing is done when its success event exists, not when the twin says so.
6. **The result returns into the same turn.** The twin may use it in their reply, and the reply may not claim more than the result says.

Permissions are per individual (Alex's examination point); the default set is identical for both — they are built as twins — and any difference between their sets is Ben's ruling, not an accident of wiring.

### Per verb

- **memory.write(path, text, why)** — creates the file in their own memory folder, or appends a new revision. When what is being written is a *note*, it takes the Subject / Recorded / Content shape (Ben's format ruling, 2026-12-28 16:07).
- **memory.read(path)** — returns the current text plus the revision count.
- **memory.revise(path, text, note)** — writes a new revision; the old one is retained and linked (`supersedes`). Nothing is ever overwritten silently.
- **memory.organise(from, to)** — moves or renames inside the folder; the path's history is preserved, so an old reference still resolves to what happened.
- **memory.retire(path, why)** — removes the memory from the active index so it stops surfacing in recall; every byte is kept, the retirement and its reason are recorded, and un-retiring is possible and is itself an event. This is the only "removal" that exists — **there is no delete verb** (I4).
- **memory.search(q)** — searches their folder and their history together, lexically (§7.5; no embeddings on these accounts). If a query is expanded with synonyms, the expansion is flagged in the trace, never silent.
- **journal.write(text)** — dated free writing in their own journal.
- **position.state(topic, stance, confidence, reason)** — states or revises a position in their own positions record; a revision keeps the earlier stance visible as history.
- **curiosity.add(text) / curiosity.resolve(id, learned)** — their open-question queue: add a question they are carrying; resolve one with what was learned.
- **note.creator(text)** — a note to Ben, at most one per day (§9.2); it lands where Ben sees it, and the sending is an event in their record.
- **question.ask(text)** — a question to Ben. It may stay unanswered; an unanswered question stays open in their queue, it does not nag.
- **world.time()** — the date, the time, and how long they have existed. Touches no store.

### Named, not yet present (absent — never simulated)

- **world.feeds / world.read / world.search** — the method is §9.5's (own history + arXiv + allowlist; a small library, not a browser), but the feeds themselves land with **Paper 05**; until then these verbs are not offered.
- **cycle.end(summary)** — rides **Paper 04**; until the life engine exists it is not offered.

**Acceptance restated in method terms:** Rowan says he will write a memory note → the `memory.write` call, its success event, and the note in his folder in the ruled format all exist afterwards. Junie is asked for something no verb covers → no call is made, no attempt is recorded, and she says she can't.

---

## Alex's examination of the method (2026-12-28, successor thread): COHERENT — clarification required before build

The six-step round trip is fundamentally sound and consistent with §9.2, §7.1 and I4; it closes the phantom-tool failure without expanding the tool surface. The six steps describe the execution contract; the leaks sit in the turn-control contract around it. Findings folded in below — Alex's recommended rules are marked as his and **await Ben's ruling**; nothing here is a build authorisation.

**Corrections to the draft (accepted as examination findings):**
- **Step 4 narrowed:** the confinement covers individual-owned *data mutations*. Named exceptions: note.creator and question.ask cross the boundary to Ben by design; world.time reads system time; the future world.* verbs read external data.
- **memory.write vs memory.revise:** write creates a new file; revising an existing path is revise's work. The distinction turns on whether the path exists and what the caller intends — never a silent overwrite, never a silent revise.
- **Event contract stated precisely:** §7.1 names two kinds. The *attempt* rides in `tool.call`; the *outcome* — execution, refusal, failure — rides in `tool.result`. History is written only by the system; the twin never writes its own history.

**The anti-phantom rule, governing form (Alex's statement, adopted into the method):** a statement about an intended action is ordinary speech; a statement that an action *was completed* requires a matching successful `tool.result` event. If no such event exists, the action is not completed, regardless of what the twin says. Acceptance checks the record **and** the actual folder contents — never the twin's reply alone. The model's words are not evidence of execution; the app's successful operation and its system-written event are.

**The material gap — durable commit:** a success event must be recorded only after the underlying operation is durably successful, and the mutation and its event must commit as one recoverable operation, with a defined recovery path if the app dies between the store operation and the event append. Without this, "done when its success event exists" is not reliably true — the record and the store can disagree in either direction.

**Availability must be executable, not just stated:** the tool definitions actually supplied to the model are generated from the same per-turn permitted set the context names. The app is authoritative; a stale or fabricated call still meets the refusal at step 3.

**Results carry their own honesty:** every result distinguishes success, failure, and partial completion. A bounded or truncated result says so — "found some" never becomes "found everything," "queued" never becomes "delivered."

**Alex's recommended rules for the underspecified parts — RULED by Ben 2026-12-28 17:46 ("Proceed"):**
1. **Multiple calls in one turn:** permitted, dispatched **sequentially** under a fixed per-turn action limit; no parallel mutations. Reaching the limit ends tool dispatch for that turn.
2. **Failed call:** the failure returns to the twin; **no automatic retry**. A deliberate retry is a new call and a new event.
3. **Call identity:** each call carries an identity, so a duplicate delivery (e.g. a retry after an uncertain timeout) cannot execute the same mutation twice.
4. **Result size:** results are bounded before entering context, truncation reported explicitly. §9.2's world.read limit (1,800 tokens) is the precedent; the per-verb values are a parameter to settle before build, not an architectural question.
5. **note.creator destination:** name the actual creator-facing surface in the app; creation (recorded in the twin's history) and delivery/visibility (recorded separately) are distinct events — a note existing is not Ben having been notified. (§7.1 already names `creator.note` and `note.sent`.)
6. **question.ask destination:** name where Ben receives the question and how it remains open until answered.
7. **Event payloads:** call identity, actor, verb, outcome, and a reference to the affected object or result.

**Acceptance tests added by the examination:** (a) *False completion* — Rowan says he saved something without calling memory.write; no success event and no file exist; the claim is not accepted as completion. (b) *Rejected call* — Junie emits a malformed or unavailable call; nothing executes; the attempt and refusal are recorded; she receives the refusal. (c) *Interrupted operation* — the app is interrupted during a write; on recovery, the file and the event record agree about whether the operation completed. No phantom success.

**On the probes:** they support keeping Junie's pin question separate — the method must not depend on a reasoning setting to enforce tool permissions; the app's checks are authoritative regardless of hidden reasoning. The probes do not establish that the execution loop itself is secure; that is what the build and the acceptance tests are for.

**Status (2026-12-28 17:46):** Ben ruled the package in — "Proceed." The examination's corrections stand as settled, and Alex's seven recommended rules above are Ben's rules for the method. **Paper 03's method is design-settled.** Three parameters remain open for the build scope, named here so they are settled deliberately and not improvised at the keyboard: the per-turn action limit's value; the per-verb result-size values; and the named creator-facing destination for note.creator and question.ask. **The build itself has not been tapped** — it waits on Ben's separate word.
