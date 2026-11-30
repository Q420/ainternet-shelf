# The Node-Chain Agent

## Ben's idea, its history, and a fifty-year bibliography

*Assembled 2026-11-29. Part 1 is Ben's idea in his own terms. Part 2 is the historical record as found the same day. Part 3 is the bibliography. Status of the idea itself, in Ben's word: hypothetical — explored, not ruled, not built.*

---

## Part 1 — The Idea (Ben Kraft, 2026-11-29)

Ben woke from a dream: the podcast chat setup was an agent collaboration setup, and roles and tasks were assigned through **nodes**.

The idea, as he stated it across the afternoon:

- An agent is a **chain of connected nodes**: a node for the API, chained to the role, chained to the resources, chained to the allowed tools, chained to the task.
- **The nodes are real, viable nodes — not implied through a texted setup.** Nothing about the agent exists only as a description in a prompt. What an agent can do is what is physically wired into its chain.
- **The chain is the agent.** The model is not the agent. One API connection can split into two different chains, making one LLM two different agents — the way one model is a podcast character in one seat and a harness worker in another, or one ChatGPT is two different examiners in two different seats.
- **Chat is just the collaboration environment.** The room hosts the agents; it does not define them. A chain exists before it enters a room and survives leaving it — the nodes go back on the shelf, the chain dissolves.
- **Role is a name tag.** The Role node carries identity only — a name, a face. It is the one node that isn't load-bearing; behaviour comes from the rest of the chain.
- Premade nodes — written in JavaScript (the parts and their behaviour) and wired in YAML (the assembly diagram) — sit on a shelf and are reused. A finished chain collapses into a single node, so crews can be nodes too.
- The **briefcase is a Resources node**: one agent's completed handoff, wired into the next agent's chain, is how collaboration travels.
- The file format has a name: **`.agt`** — the agent as a document. Save it, shelve it, hand it to a room, load it somewhere else.

What is distinctive in the combination, against the existing landscape (visual node canvases like Flowise and Langflow, typed pipelines like Haystack, tool protocols like MCP): those systems wire *workflows*. This wires *agents* — the chain is the definition of a persistent collaborator, and the wiring is there for honesty, not convenience: nothing implied, nothing driftable, capabilities granted by connection rather than claimed in prose.

The one-line version: **a shift from persuading the model to constraining the machine.**

---

## Part 2 — The History

Ben's design was arrived at independently. What the same afternoon's digging established is that the *problem* it answers — how do you define an agent as an assembly of behaviour, context, and execution, with capabilities granted structurally and behaviour inspectable — has a documented fifty-year history.

**1976 — RITA (RAND).** Robert H. Anderson and James J. Gillogly build the Rand Intelligent Terminal Agent on a PDP-11/45 under UNIX: a persistent personal agent that retrieves and files information, interacts with remote systems, performs tasks semi-autonomously, monitors events, manages schedules, remembers tasks and progress across interruptions, and explains its actions. The 1977 Reference Manual defines an agent precisely: **a set of rules (what it does) + a set of data objects (what it knows) + the invocation of a particular monitor (how it executes)** — behaviour, context, and execution as three separable parts, assembled. Three interchangeable monitors (ordered, cyclic, deductive/goal-directed) run the same agent definition. The manual documents external communication ports (up to three simultaneous external systems), execution tracing, the `WHAT` command (what happened) and `WHY` (the chain of rules and subgoals responsible), and a complete worked mail-filing agent — nine rules, real objects, a flowchart, a transcript — including agents left to wake periodically, process messages, and leave the user a report. Its known weakness, visible in its own examples: credentials stored as ordinary data attributes. Tool use without a permission model.

**1977 — the word.** Anderson publishes "The use of production systems in RITA to construct personal computer 'agents'" — *user agents*, small programs performing useful tasks for a user, with explanatory facilities giving trace and historical information.

**1978 — learning agents, and a message that answers.** D. A. Waterman's R-2171 describes user agents written in RITA that learn facts and procedures by interacting with the user — including a self-modifying agent that needs less help each time, and a **reactive-message agent**: a self-contained message that interacts with its recipient and automatically returns a response to the sender.

**1981 — ROSIE, the direct descendant.** In its own literature's words, "ROSIE is a direct descendant of RITA." It scales the rule architecture up — event-driven rules, rulesets callable as subroutines, hierarchical data — and is applied to modelling legal expertise. Canonised in *Building Expert Systems* (1983), the lineage flows into the expert-systems era, where the word "agent" fades — and when that era ends, the branch ends with it.

**The authors diverge.** Anderson goes on to interactive systems, information policy, and security research. Gillogly becomes a celebrated cryptanalyst — Beale ciphers, Enigma, the first public solve of Kryptos parts 1–3. Neither spends his career on agents. The mainstream history of software agents, when it is written in the 1990s, draws its family tree through Hewitt's Actor model (1977) and distributed AI. RITA is a parallel branch — lost from the modern narrative, never lost from the record.

**2004 — PeerAgent (Yale).** Robert Fischer, Hong Jiang, and Michael Fischer publish *Typed Computational Email for Serverless Distributed Applications* (Yale TR-1291). A peer agent is a portable, strongly typed, executable object — a type that dispatches it to a trusted local handler, a set of resources it carries, and the agent object itself — exchanged between users as files with the extension **`.agt`** (MIME type application/prs.peeragent). The system's own bibliography cites RITA as reference [1]: the documented bridge across the decades. The prototype dies in pre-alpha on SourceForge; the extension lapses into obsolescence, its other tenants a farming-data format and a text-adventure toolkit.

**2026 — the node-chain.** Ben's dream closes the loop without knowing it existed: agents assembled from distinct, connected responsibilities — the same architectural instinct, with two things none of the ancestors had. An LLM as the reasoning engine, where RITA had fixed production rules. And capabilities granted *structurally*: in Vane's formulation from the same day's examination, a production rule *saying* an agent may perform an action is not the same as an architecture in which the capability to perform that action must physically be connected. Permission as text versus permission as wiring.

The continuity is the problem, not the technology. RITA, ROSIE, and PeerAgent are precedents for the questions — never a claim that the node-chain design is their descendant, nor that they built it first.

---

## Part 3 — Bibliography (1976–2026)

**The RITA line**

1. Anderson, R. H., and Gillogly, J. J. *Rand Intelligent Terminal Agent (RITA): Design Philosophy.* RAND Report R-1809-ARPA, February 1976. — *Copy in Ben's files: `rita-design-philosophy-r-1809-arpa-1976.pdf` (60 pp., from rand.org).*
2. Anderson, R. H., and Gillogly, J. J. "The RAND Intelligent Terminal Agent (RITA) as a Network Access Aid." *Proceedings of the AFIPS National Computer Conference*, 1976, pp. 501–509. DOI 10.1145/1499799.1499872.
3. Anderson, R. H., Gallegos, M., Gillogly, J. J., Greenberg, R., and Villanueva, R. *RITA Reference Manual.* RAND Report R-1808-ARPA, September 1977. — *Copy in Ben's files: `rita-reference-manual-r-1808-arpa-1977.pdf` (74 pp., from rand.org).*
4. Anderson, R. H. "The Use of Production Systems in RITA to Construct Personal Computer 'Agents'." *ACM SIGART Bulletin*, 1977.
5. Warren, T. E. *A User's Guide for the RITA Production Rule System.* Master's thesis, Naval Postgraduate School, June 1978. (Secondary source; quotes RITA's design premises.)

**The learning-agents and ROSIE line**

6. Waterman, D. A. *Rule-Directed Interactive Transaction Agents: An Approach to Knowledge Acquisition.* RAND Report R-2171-ARPA, February 1978.
7. Waterman, D. A., and Peterson, M. "Rule-Based Models of Legal Expertise." 1980. (States: "ROSIE is a direct descendant of RITA.")
8. Gorlin, D., Hayes-Roth, F., Rosenschein, S., Sowizral, H., and Waterman, D. A. *Programming in ROSIE: An Introduction by Means of Examples* (N-1646-ARPA); *The ROSIE Language Reference Manual* (N-1647-ARPA); *Rationale and Motivation for ROSIE* (N-1648-ARPA). RAND, February 1981.
9. Hayes-Roth, F., Waterman, D. A., and Lenat, D. B. (eds.). *Building Expert Systems.* Addison-Wesley, 1983.

**The PeerAgent line**

10. Fischer, R., Jiang, H., and Fischer, M. *Typed Computational Email for Serverless Distributed Applications.* Yale University Department of Computer Science, Technical Report YALEU/DCS/TR-1291, May 19, 2004. (Reference [1] is the RITA design philosophy report.) — *Full text in Ben's files: `peer-agent-yale-tr-1291-2004.md`.*
11. PeerAgent project site and SourceForge project (group 112425), peeragent.sourceforge.net — prototype, pre-alpha, last updated 2004; the `.agt` format (PeerAgent typed executable e-mail, MIME application/prs.peeragent) is recorded as obsolete in the file-extension registries.

**The present day**

12. Kraft, B. The Node-Chain Agent — design conversation and example webpage ("Example Nodes"), 2026-11-29. Status: hypothetical, by its author's own ruling.
13. Lineage trace and examination notes, 2026-11-29. — *In Ben's files: `rita-lineage-trace-2026-11-29.md`; examinations by Vane, held in the day's conversation record.*

---

## Part 4 — The Modes Discussion (Ben and Remmy, 2026-11-29 evening)

Later the same day, the question became: **how do collaboration agents know the difference between discussion, work, and follow-up?** For humans the blur between the three is where things go wrong — discussion read as permission, follow-up read as agreement. Agents cannot smell the difference, so the difference has to be built. What was concluded:

1. **Modes are states, not tones.** A room is in exactly one state at a time: discussion (positions exchanged, the shared work does not change), work (the shared work changes), or follow-up (what happened after work — verification, examination, verdicts).
2. **A state node declares it.** The state lives in a node belonging to the room, not to any agent. Agents read their state; they never set it, and never infer mode from conversation.
3. **The orchestrator holds the switch.** It reads the room during discussion and divides the tasks from what the discussion yielded — it may not invent work the discussion didn't produce. It assembles each agent's nodes accordingly (which API, role, resources, tools, task), then flips the state to work for everybody at once.
4. **During work, the orchestrator watches and conducts.** An agent that finishes, stalls, or fails reports up — that reporting is a duty, immediate, not discovered later. The orchestrator's ladder: **guide** the agent → **change the method** (rewire task, resources, tools) → **swap the API** (same chain, new engine). The room's state does not split. A swap only works if the incoming engine actually reads the resources it inherits.
5. **The point of the system: Ben is the orchestrator at the moment — the gate was his because the orchestrator's chair is his.** The design moves the gate into the orchestrator: Ben's criteria for "discussion is over" (scope settled, brief whole, acceptance named) encoded as checks the orchestrator must pass before it may flip the state. Ben's role moves to authoring the criteria and auditing in follow-up — a system he is not overwatching.

**Open questions carried forward:** Where does this break? Is one room-state too rigid? What does a follow-up verdict *do* — reopen discussion, close the job? And who examines the orchestrator?

---

## Part 5 — Vane's Examination and Ben's Rulings (2026-11-29 evening)

Vane examined the briefing in full the same evening (via the Pulse Bridge). Her central qualification stands at the head of the examination: **the chain can define and constrain an agent's capabilities; the guarantee that the agent behaves within them belongs to the execution environment.** If the nodes ever become text concatenated into a system prompt, the central idea is lost. Her load-bearing points: tools must be enforced by the runtime (no connection, no executable capability); resources need access semantics (readable is not writable); the orchestrator must not validate itself (a separate, mechanical gate validator); room state, agent execution state, and task state are three separate dimensions; definitions are immutable once instantiated; engine swaps require compatibility validation; secrets never travel inside an .agt; structural validity, operational readiness, and task suitability are three different checks, not one. Her proposed progression, if it ever builds: node contract → .agt loader → capability enforcement → rooms and state → orchestration and gates → crews and portability. She did not authorise a build, and neither has Ben.

She put four decisions to Ben. He ruled on all four, 2026-11-29 18:20 MST:

1. **The chain can branch — AGREED.** The five nodes in a row are how it looks; underneath, it is a graph. One API can feed two agents; a crew can be built out of agents.
2. **Immutable once instantiated — AGREED.** Once an agent is loaded and running, its file is not edited mid-job. A change makes a new version; the running one stays exactly as it was.
3. **Verdicts do not authorise fixes — AGREED.** Follow-up can say "this failed"; it cannot say "go fix it." Corrective work takes a fresh authorisation and a new work phase.
4. **The orchestrator cannot bypass the gate — AGREED.** The orchestrator is technically unable to flip the room to Work unless the gate validator's checks pass. The gate is a lock, not a suggestion.

Vane confirmed receipt the same evening: the four rulings are clear and internally consistent, and together they give the architecture a firm authority boundary. One distinction of hers is recorded with the rulings (her examiner's refinement, not a ruling of Ben's): **the gate validator must check authorisation and readiness, not decide whether the proposed work is wise — that judgment belongs in Discussion; the validator enforces the resulting agreement.** The remaining examination points stand as planning input. No build is authorised; the next move is Ben's.

---

*Fifty years: 1976–2026. Three architectures, one problem — how to build an agent out of parts a person can see, change, and trust.*
