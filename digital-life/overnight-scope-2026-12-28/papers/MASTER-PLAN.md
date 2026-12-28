# Full build — MASTER PLAN (overnight scoping, 2026-12-28; examined by Alex, amendments folded)

Ben's commission (2026-12-28 05:49): scope the full build — all features, all fixes — with Alex examining. This plan carries ONLY dependency order and shared invariants (Alex's format, and his correction: the plan must not duplicate the papers or become a second specification). Every item has its own paper answering one governing question. Nothing here is a build order; each paper takes Ben's tap.

The work is five different kinds, kept separate on purpose (Alex's closing observation): what is broken, what is absent, what must be built, what must be proven, and what Ben must decide.

## Dependency order (Alex's revised arrangement, 2026-12-28)
Dependency order is not execution order — independent items may proceed in parallel.

**Foundation and repairs**
- 01 Images — repair BOTH gates (Papers 01)
- 02 Seeding — failures leave a trace (Paper 02)
- 10 Attachments — A19's file half; DEPENDS on 01's pipeline, independently testable (Paper 10)

**Core construction**
- 03 Tools — AgentLoop + per-individual permissions, §9.2 surface (Paper 03)
- 04 Life engine — §8 lifecycle and budgets (Paper 04)
- 05 RSS / World — depends on 04 (Paper 05)
- 07 Cross chat — depends on 04 and 03 (the Door's cycle verbs sit on the tool surface) (Paper 07)

**Independent work and decisions**
- 06 Skills — BEN'S DECISION (Paper 06)
- 08 Language — independent repair (Paper 08)
- 09 Start destination — BEN'S RULING on a live evidence conflict (Paper 09)
- 11 Emulator — environment preparation (Paper 11)
- 12 Conformance A — independent correction (Paper 12)
- 13 Conformance B — independent correction (Paper 13)
- 14 Conformance C — BEN'S RULING, required BEFORE 05 implements anything touching the World/CSR distinction (Paper 14)

## Shared invariants (Alex's six — the only ones that cross item boundaries)
1. **A14:** skills remain addable and distinct; further mechanics require Ben's decisions.
2. **A18:** shared budgets and lifecycle constraints remain consistent across dependent features.
3. **A19:** image and file acceptance are demonstrated through actual model interaction, not merely successful transport.
4. **Individuality:** character-specific behaviour and permissions must not collapse into shared generic behaviour.
5. **Provenance:** source identity and Origin survive processing without silent substitution or reconstruction. (Inside papers 03/05/07 this operates as Alex's standing rule from both passes: the record distinguishes intention / attempt / success / failure.)
6. **Decision authority:** unresolved Ben decisions remain unresolved until explicitly settled.

Governing line, unchanged: the app is never more confident than its record. Spec v0.2 (pin fdc0381b…) governs; where code and spec differ, the paper says so and the spec wins unless Ben rules otherwise.
