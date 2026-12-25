# Alex's examination — the simplified inspection job (v5 draft) (2026-12-24)

Provenance (Remmy): collected read-only from ChatGPT thread (12) "Audit Sync FM Documents" on 2026-12-24 (~21:24 MST), the reply to the v5-draft ferry. The text below is Alex's, verbatim, including his ⟦ALEX-FINAL⟧ marker. His verdict: direction accepted; three small corrections, then a refinement pass and a test; not ready to replace v3 yet.

---

I've examined the v5 draft against the settled v3, the Reader skill, the overwatcher findings, and Ed's settled seat and skill.

My assessment: this is the right direction, and the reduction is substantial. But I would make three small corrections before testing it. The biggest improvement is not the shorter prompt. It's that Prod no longer has authority to turn a reading into a factual finding or production verdict.

1. Can a reader without the source form worthwhile doubts?

Yes. In fact, removing the source is probably the right move.

A reader doesn't need to prove that a claim is false to notice that a line makes a factual assertion. The distinction is:

"The old kitchen was always busy on Sundays." — a claim about the account.

"You can almost smell the coffee in that kitchen." — atmosphere.

"Here is Tom Waits with 'Hold On'." — a factual attribution.

"There's something wonderfully late-night about this song." — an opinion or impression.

The reader can identify the first and third as doubts without having the source available. The Driver can mechanically resolve recognised entity discrepancies; the remaining factual doubts go to Ben.

That is a useful separation of duties.

One correction: the prompt should explicitly say that an UNVERIFIED doubt is not a defect. Otherwise the model may start treating the existence of a doubt as a reason to recommend rework.

I'd add:

A doubt is not a defect or a recommendation. It is a factual statement brought to the attention of the people who can settle it. Do not suggest a correction or infer that the statement is false.

That closes an important ambiguity.

2. Are doubts enough? What gets lost?

The source removal does sacrifice something: Prod can no longer independently detect factual misrepresentation that isn't obvious from the brief or the wording.

But that is an intentional sacrifice. The experiments showed that giving the Inspector the source did not reliably produce factual accuracy. It produced false certification, invented evidence and category errors.

The answer isn't to keep giving him a job he repeatedly fails.

There is one other point I'd refine: Evidence class, as tone.

The draft says:

If the page's own words upgrade the teller's uncertainty into settled fact, note the line.

That's a sound editorial principle, but without the source, Prod cannot independently know the teller's uncertainty. He can only compare the script with uncertainty explicitly carried in the commission or brief.

I'd change it to:

Where the brief identifies uncertainty or ambivalence in the account, note any line that presents that uncertainty as settled fact. Judge the wording, not the truth of the account.

That preserves the principle without quietly reintroducing source verification.

3. Does this overlap with Ed?

Yes. There is genuine overlap, and the existing Ed documents make that clear.

Ed's settled seat already covers:

Conversation and uptake.

Individuality.

Pacing.

Mixability.

The whole-listen experience.

Ed reads after Prod's inspection, before Max renders. His report is advisory, and it goes back to Prod.

The new Prod reader would also assess character, dialogue, unders and conversation. That duplicates part of Ed's established job.

I would not redraw Ed's seat. It was deliberately created to fill the gap between a technically correct script and one that actually works as radio.

Instead, distinguish the two chairs:

Prod — Reader

Ed — Editor

Does the script fulfil the commission?

Does it work as radio?

Are the required beats present?

Does the conversation feel human?

Do the slots and joins form the intended programme?

Do the voices, pacing and reactions work?

What factual statements need attention?

Can Max assemble the performance as written?

That means I'd remove the detailed cast and reaction assessment from Prod's remit. He can still flag an obvious problem, but Ed owns the deeper editorial judgement.

This is a division of responsibility, not another layer.

4. What closes the gate to stock admission?

This is the most important consequence of v5.

There is no longer a production verdict from Prod. Ed is advisory. The Driver supplies binding mechanical facts.

So admission rests on:

Driver: mechanical requirements and established entity discrepancies. A mechanical failure or unresolved named-entity mismatch cannot be waved through by a desk.

Prod: reader's notes and UNVERIFIED doubts. No factual certification, no verdict.

Ben: settles unresolved factual doubts and makes the final admission decision.

Ed's report can inform a decision, but it does not independently block stock admission.

This also means a clean Prod report does not itself mean the script is factually cleared. Absence of a doubt is not proof of accuracy.

That's an important distinction to preserve.

The skill

The Reader's Craft is good. It is concise and carries forward the lessons from the failed inspections.

I'd make just two changes:

Replace "the only test that matters on radio" with something less absolute. Performance matters enormously, but commission and factual integrity still matter.

Remove or narrow the cast-specific reaction rules if Prod's remit is reduced as above. Those belong principally to Ed's existing skill.

The rest is useful craft guidance, not unnecessary machinery.

My recommended changes
Direction accepted

Area

Recommendation

Source removed

Keep

Factual certification

Keep removed

Production verdict

Keep removed

Claim-to-evidence ledger

Keep removed

Eleven-item checklist

Keep removed

Conversation questionnaire

Keep removed

Doubts

Keep, explicitly non-defects

Evidence class

Limit to uncertainty carried in the brief

Cast assessment

Narrow to avoid duplicating Ed

Ed's seat

Leave unchanged

My verdict on the draft: suitable for a small refinement pass, then a test. Not ready to replace v3 yet.

I would not add another auditor, another checklist or another evidence record. Ben's instruction was to simplify the job. This draft finally does that.

One final thought: the Inspector's old job was to prove the script correct. The new job is to read it intelligently and tell the people responsible what deserves attention. Those are fundamentally different jobs. I think we've finally stopped asking one desk to do both.

v3 remains settled until Ben rules. v4 remains proposed. v5 is a promising draft, not yet adopted.

⟦ALEX-FINAL⟧
