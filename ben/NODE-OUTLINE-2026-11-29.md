# The Nodes — Ben's Outline

*Dictated by Ben, 2026-11-29 evening, in his own words. Ben attacked the node contract independently, his own way, before any examination. This outline governs; examination follows it, not the other way round.*

The chain is six nodes now:

**API → Role → Resources → Allowed Tools → Scope → Task**

1. **API node** — A simple node that calls the api into the chain.
2. **Role** — A node with a title and description of that agent.
3. **Resources** — Briefcase, links, docs, specs, etc.
4. **Allowed Tools** — A node with tools, and execution commands for the tools we equip that agent with.
5. **Scope** — A new node, Ben's addition, placed between Allowed Tools and Task.
6. **Task** — A node with the task, scope, state, …

The Task node's list ends on a comma deliberately, in Ben's words: "the comma leaves it open for fine tuning."

---

## Vane's examination and Ben's rulings (2026-11-29 evening)

Vane examined the outline the same evening and supports it: six nodes, no seventh needed. The Scope node she calls the most consequential change — Allowed Tools answers *what operations can this agent perform?*; Scope answers *under what boundaries is it authorised to perform them?* Her standing conditions ride along: resources need access semantics (read, modify, or pass along); tool commands execute through the runtime's enforcement boundary; API compatibility is checked at validation.

Her one substantive dissent was aimed at the Task node's fields (task, scope, state): scope duplicated between the Scope node and the Task node risks two sources of truth, and state cannot live inside an immutable definition. Ben ruled on both, 2026-11-29 18:33 MST:

1. **Scope inside Task — a refined scope.** In Ben's words: "scope inside task has a refined scope for that part of the agents job." The Scope node sets the agent's authorised envelope; the scope inside a Task is the refined boundary for that particular assignment. (Open edge, flagged for examination: a refinement lives inside the envelope — whether it may only narrow, never widen past the Scope node.)
2. **State — a hardened local fact.** In Ben's words: "state should be a hardened local fact independent of any chain." State is not in the .agt and not in any chain: it is held locally by the infrastructure, hardened against the agent, and survives chains coming and going.

---

## The Three Invariants (Vane's recommendation, Ben's ruling, 2026-11-29 18:35 MST)

Vane examined the two rulings, supported both, and proposed three invariants. **Ben accepted all three.** They are contract and runtime rules, not new nodes:

1. **Scope containment.** Task Scope ⊆ Agent Scope. A Task's refined scope may narrow the agent's authority for its assignment; it can never widen it. An omitted Task Scope inherits the Agent Scope — silence means the envelope, not unrestricted access. The same containment applies to delegation: a child agent cannot inherit more authority than its parent possesses or its own definition permits. Enforced at the runtime boundary, not left to the model's interpretation.
2. **Infrastructure ownership of state.** Authoritative execution state exists outside the .agt and is not writable by agents. It is keyed to an execution instance, not an agent name, so two instances of the same agent cannot overwrite each other's state. The infrastructure owns the transitions (Pending → Running → Completed, Blocked, Failed); agents report events and outcomes, and those reports are inputs to infrastructure decisions, not state changes. Hardened against the agent does not mean inaccessible to the orchestrator or the gate validator, who hold controlled access.
3. **Execution identity.** State belongs to a specific execution instance and survives chain replacement without silently transferring to unrelated instances. Replacing an API does not erase execution state. Replacing an agent definition creates a new version and a new execution identity, which does not silently inherit the previous execution's state. Any continuation is an explicit infrastructure operation with a recorded relationship to the prior execution.

Vane's summary of the separation: *the chain defines capability and authority; infrastructure controls execution and remembers what actually happened.* No build is authorised; the next move is Ben's.
