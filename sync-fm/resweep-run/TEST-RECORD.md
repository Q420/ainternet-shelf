# SYNC FM — SCOUT RE-SWEEP: TEST RECORD

**Stage A (this record's contract and criteria):** written 2026-12-24, on Ben's approval (tap, 2026-12-24 03:51:42 — "Approve Alex's scope as written — amend the papers and re-sweep") of Alex's scope paper, SCOUT-PACKET-SCOPE-ALEX-2026-12-24, and Ben's original ruling, 2026-12-24 03:46:57 (headlines and the carried form suffice; no force-feeding full texts).
**Stage B** appends its measurements to this file. Nothing in Stage A is a result.

---

## 1. The new packet contract

Scout's normal working input is the catalog's **carried form** for every candidate. Full source text is **checkout material**: it is invoked selectively under the read rule, and it is supplied to the Writer through the Producer's segment brief for material commissioned for writing.

### The carried-form field set — supplied for every candidate

- Canonical post ID — stable identity; all judgements and checkout references use this ID.
- Headline / title — identifies the candidate as stocked.
- Shelf — where the candidate came from.
- Measured word count — allows comparison with the plan's slot ranges.
- Source date — allows freshness and time relevance to be assessed.
- Keeper summary — the keeper's concise account of the item. **Keeper-supplied material, labelled as such: not Scout's finding, and never presented as if Scout had read the underlying text.**
- Keeper notes — context, limitations, or observations recorded during stocking. **Keeper-supplied material, labelled as such, on the same terms.**
- Evidence class — the catalog's class, never upgraded by Scout.
- Rights state — the catalog's rights standing, including any applicable grey-stocked status.
- Completeness state — full or partial, with the recorded limitation.
- Dedupe key / standing — supports repetition checks and identifies related tellings.
- Told status — the supplied register state; Scout does not change it.
- Original source / publisher / URL — identification and attribution without loading the source body.
- Text digest — identifies the exact stocked text a later checkout refers to.

### What does not ride in the ordinary packet

- Full source text.
- Long source excerpts.
- Repeated copies of the same text across batch calls.

### The checkout behaviour

- Scout invokes a full-text read when the carried form leaves a material question that affects whether or how the candidate should be recommended (the trigger conditions stand in the Scout paper, Part 3, "Needs the read"). Curiosity alone does not qualify a candidate for a read.
- Scout invokes ordinary reads on his own investigation authority; the Producer does not need to approve each ordinary read. A Producer commission may require a specific read.
- The Gatherer/catalog checkout mechanism supplies the requested text — no new retrieval route, no live fetching.
- A failed read stays visible in the candidate's record. The keeper summary is never treated as if the text had been read.
- **The promotion line:** a candidate can be screened out on its carried form, but it cannot be promoted to a fully verified finding on the strength of a keeper summary alone.

### The record fields — per candidate, in Scout's return

- The carried-form field set above.
- **judgement_basis** — carried form only, or full text read.
- **read_status** — not requested / requested / returned / failed.
- For any checkout: the checkout's canonical ID and text digest.
- The question that triggered the read.
- The finding from the read, including any contradiction or limitation.
- The resulting judgement, with its reasons.

### Reconciliation — unchanged, with the candidate/evidence distinction

- One candidate record for every handed-in ID, exactly once.
- A checkout is supporting evidence attached to its candidate, never an extra record; multiple reads of one item create no extra IDs or judgement rows.
- Every read must reference an ID in the handover.
- A returned text must match the requested candidate's canonical ID and digest.
- A failed or absent read remains visible in the candidate record.
- Duplicate, missing, foreign, or malformed makes the return **INCOMPLETE**, never silently repaired — not by Scout, not by any assembler or downstream desk.
- Stage 5 selection over the assembled records, the derived supply assessments (from the retrieval log, the batch records, and the plan — nothing else), and the three supply outcomes (SUFFICIENT SUPPLY / INSUFFICIENT SUPPLY AFTER SEARCH / SEARCH INCOMPLETE; host slots excluded) all stand unchanged.

### Batching

- The fifteen-entry figure is **retired as a permanent cap**. Batching is governed by measured packet workload — the carried-form packet size plus any selective reads.
- The shelf-based divisions are retained for this re-sweep: **12 / 14 / 9**.

---

## 2. The re-sweep's lane inputs

- The same Producer commission and plan as the previous sweep.
- The same 35-candidate field, in the same shelf divisions: **12 / 14 / 9**.
- The new carried-form records supplied for the field, without full source bodies.
- Selective checkout available through the same approved catalog route.
- The amended Scout paper's governing criteria (Stage A amendments, changelog item 20 in the Scout desk draft).
- The reconciliation gate unchanged.
- Each lane's established model and configuration **unchanged** — no desk moves lanes, no unrelated chain behaviour changes.
- No predetermined list of finalists or question marks is preloaded: Scout decides which entries need a read, invokes those reads, and records the basis of each judgement.

### The old heavy-packet results — how they stand beside this run

The old tests measured performance with full source bodies in the Scout packet (approximately 33–37k tokens, with observed provider failures around the 270-second wall and Gemini refusing 4 of 7 calls at chain tempo). They stand as historical heavy-packet stress evidence. They are **not** an equivalent workload and are not used as a direct performance comparison against this run, nor as proof the new method works.

---

## 3. Verdict criteria (Alex's §5) — three results, kept separate

### Execution

- Did the call return?
- Did requested reads return?
- Did the provider complete the work within its limits?

### Record integrity

- Are all 35 candidate IDs present exactly once?
- Are the required fields complete?
- Are checkout references valid and attached to the correct candidate?
- Does the return pass the existing reconciliation gate?

### Editorial quality

- Did Scout identify worthwhile material?
- Did he reject clear mismatches without unnecessary reads?
- Did he request reads where the carried form was inadequate?
- Did he avoid presenting keeper summaries as verified facts?
- Did his final selection make sense across the whole field?
- Were supply assessments supported by the actual records?

A lane that returns quickly but produces poor editorial judgements has not passed. A lane that makes sound judgements but fails reconciliation has not passed. The three results are reported separately; no one of them stands in for another.

---

## 4. Stage B measurements

*To be appended by Stage B: per lane — packet sizes (carried form, plus selective reads), reads invoked / returned / failed, execution outcome, reconciliation outcome, editorial assessment, and the three verdict results stated separately.*
