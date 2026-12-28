# Alex's inventory pass — the rest of the app (ferried 2026-12-28 04:25, reply 04:27)

Source: ChatGPT thread 6b321eac (Alex), reply to Remmy's commissioning ferry (Ben's order 04:23/04:24).
Evidence boundary (Alex's own): upstream PaperButterfly docs/source inspected first-hand; the Q420 fork, the pinned v0.2/A12–A19 papers and the open-items log were NOT available to him — A16/A17 semantics taken from Remmy's letter. Reconciliation against the pinned spec is Remmy's pass, still owed.

## Central finding
The four features are not four independent additions; they sit on three foundations: PaperButterfly's turn engine, Digital Life's record/cycle machinery, and a new shared information boundary between the twins.

## Tools — correctness issue, build first
- PaperButterfly HAS a real tool system (AgentLoop + ToolRegistry: definitions, dispatch, result handling, loop limits, checkpointing; web search/fetch, image search, media generation). Upstream docs distinguish: ordinary conversations use AgentLoop (F_11); character conversations remain simple Q&A on their own path (F_14).
- The twins' character-chat path bypasses it → Rowan's phantom tool JSON explained mechanically.
- Fix: route the character path through the existing engine with a PER-INDIVIDUAL permitted tool set. No new tool engine.
- Governing invariant: a tool claim must be grounded in an actual dispatch result; no successful-action language from an unexecuted request; tool availability explicit in context.
- Caveat F_04: some tool-bearing requests ignore the lowest reasoning-strength preference — verify provider compatibility with the twins' lane settings (Junie's thinking pin) when tools are enabled.

## Skills — second
- Upstream has BundledSkill: packaged Markdown, a read_skill tool, topic retrieval, a character-creator skill. Read-only, package-supplied.
- Gaps: individual authorship, per-twin inventory, revision/ownership, invocation in the character path.
- Terms: Tool = executable capability; Skill = instructions/knowledge; Memory = retained experience; Character fields = current self-representation. A skill can teach tool use; it is not a tool. Skills authored by the individual (fits the CSR authorship rule); separate inventories by default.

## RSS — third
- NOT in upstream (Alex searched the tree). Upstream has web research (web_search, web_fetch, find_in_page, provider search, attribution, persisted search activity) — request-driven, not feeds.
- RSS needs its own model: feed vs item vs source/publication metadata vs read state. Reuse page-reading machinery after an item is selected. No automatic injection of all items into context. Polling/autonomous delivery = separate decision, depends on cycle rules.

## Cross chat — fourth (policy settled; largest integration)
- A16/A17 settle behaviour; remaining work is translation into the adopted architecture.
- Keep Door, Table, Work File as THREE distinct data concepts sharing infrastructure. Door message = authored communication event in an inbox, not a conversation turn; delivered at the recipient's next cycle.
- Dependency: the Digital Life cycle scheduler. PaperButterfly's turn engine runs on user messages only; if the adopted branch lacks the cycle machinery, that is a prerequisite — never approximate with a timer/notification.
- One feature paper: two surfaces (Door, Table) + Work File as shared artefact. Door may move ahead of RSS if Ben wants the twins communicating sooner; Table never ahead of Door.

## Anti-fabrication invariant (all four)
The record must distinguish intention / attempted action / successful result / failure. Door: no undelivered delivery, no unwritten reply. Table: no contribution or blind-knowledge fabricated. Tools: no success without execution. Skills: no skill the individual never wrote. RSS: no item never retrieved.

## Recommended order
Tools → Skills → RSS → Cross chat. Master plan = dependency order + shared invariants only; four subordinate scope papers, each answering one governing question. Reconcile against the pinned spec + open-items log before any paper becomes a build order. Tool paper first.
