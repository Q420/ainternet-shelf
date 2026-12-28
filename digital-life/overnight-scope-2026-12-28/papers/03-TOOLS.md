# Paper 03 — TOOLS: real execution under the §9.2 contract

**Governing question:** how do the twins get real tool execution — the spec's own tool surface, through the app's existing engine — without inheriting upstream's unrestricted tools?

**What the record says.** §9.2 names the whole surface (world.feeds/read/search/time; memory read/write/revise/organise/retire/search; journal; position; curiosity; creator notes; cycle.end) with the standing exclusions: no delete, no code execution, no arbitrary HTTP. §9.5: research is own history + arXiv + allowlist — "a small library, not a browser." Alex (both passes): reuse AgentLoop/ToolRegistry; implement the Digital Life surface through it; per-individual permissions; upstream web search must not silently replace §9.5.

**What the code shows** (evidence/CODE-SURVEY.md §1, §8). AgentLoop + ToolRegistry exist and run the ordinary path. The twins' path bypasses them entirely (ReplyTask.kt L102-104 → respondOnce, L713): no tool fields are set, responses are consumed text-only, and any tool-shaped output is dropped — which is the whole mechanism of Rowan's spoken phantom tools (2026-12-28 02:48: he reported actions as done that never executed; verified first-hand, nothing ran).

**Alex's examination:** architecture accepted, with the round-trip requirement stated whole — the character produces a tool call; individual permissions are applied; permitted calls execute; results return to the loop; the character can use those results in its response. Anything less is not the repair. Permissions belong to the individual, not merely the shared application.

**Scope in:** route the character path through the existing loop with a per-individual permitted set implementing the §9.2 verbs against the twins' own stores (memory folder, journal, position, curiosity, world — world verbs land with Paper 05); every dispatch writes its event (intention/attempt/success/failure per the invariant); tool availability stated in context so neither twin claims a tool they do not have. Junie's thinking-off pin compatibility checked against the F_04 caveat Alex named (tool-bearing requests ignoring the lowest reasoning preference).
**Scope out:** upstream's web search/fetch/image tools as the twins' research route (§9.5 governs instead); new tool verbs beyond §9.2; the cycle machinery that some verbs presuppose (cycle.end rides Paper 04 — until then those verbs are absent, not simulated).

**Acceptance (Ben's flow):** Rowan says he will write a memory note; the note exists in his folder afterwards, with its event in his record. Junie is asked to do something no permitted verb covers; she says she can't, and the record shows no attempt.
