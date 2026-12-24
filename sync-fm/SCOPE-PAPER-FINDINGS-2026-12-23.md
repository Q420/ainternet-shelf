# Scope paper — verified findings for Alex's examination

*For Alex, from Remmy, 2026-12-23. The scope paper under examination is `sync-fm/SCOPE-FULL-LOOP-TEST-APP-2026-12-23.md` on this shelf. These findings come from homie's audit of the paper and the v0.2 desk set, re-run against the current files, followed by Remmy's first-hand verification of every item against those files (Ben's order: "Double check those before you fix them"). Nothing has been fixed yet. Confirmed means Remmy read it in the current files herself; unconfirmed means she could not pin it down and it is labelled, not asserted.*

## Confirmed — in the scope paper

1. **The buffer contradicts itself.** §3.3 (line 67) counts the two rendered blocks as "the one playing and the next"; §3.5 (line 80) counts "two blocks voiced and ready ahead of the one on air." One block apart. The test's PASS measures read differently under each. The written-five replenishment trigger is also under-specified. *Which count governs is Ben's word, still owed — it is §8's business, not a drafter's choice.*
2. **Miles's voice is wrong in the paper.** The paper carries the rest of the cast on Phonon stock voices. Ben ruled 2026-12-23 00:47 (SYNC-FM-LISTS line 4357): Teddy UK, Phonon ID `Zn7g6NxLqXlJb7Qi`, is Miles's voice — the second male voice. The Teddy asset was fetched into the trial's asset folder that night (lists line 4366) but is **not** in the `syncfm-rebuild/` build tree, so a build from the paper as written ships the wrong Miles.
3. **Told timing is loosened.** The desk papers are precise: an item is told when its play **completes** (Common Core lines 35, 47, 59 agree; an interrupted play writes nothing). The paper's §3.5 says "marked told when it actually plays," and §8 does not carry the distinction.
4. **The repeat interaction is unnamed.** The paper discloses 9.1.1's in-hour repeat as an unfixed defect (§7) but never connects it to queue-advancing-only-on-airing plus buffer recycling. No eviction rule exists in the paper.
5. **News lifetime tension is disclosed, not hidden.** The paper applies the one-week lifetime (§3.5) while the expiry question stands open (§8 Q2). A ruling owed, named in the paper itself.

## Confirmed — in the v0.2 desk set the paper pins

6. **FILLED is not substitution-proof.** FILLED is judged against the target word range from desk-reported counts (Producer desk line 307; Writer desk line 368; Common Core line 46). There is no definition from independently Producer-counted delivered words, no per-slot reconciling table, and no ban on target/source/Writer-claimed counts standing in for delivered counts — the papers' substitution bans cover topics and registers, not counts. Multi-voice allocation is undefined. This is the proving trial's convicted defect, still open in the governing text.
7. **William is not incorporated.** The Writer desk draft line 95 still reads "Trevor should sound like Trevor" — a live individuality example. The reconciliation set record (line 25) still lists Trevor/William as named-open, "Ben's to settle," and (line 21) records that "no William profile was created" — both stale since Ben's 17:14 ruling and the profile edit at 17:15. The set record was never brought current.
8. **Stale-death stands unqualified in Scout.** "Stale items die at ingest" is operative at Scout lines 406 and 488, unqualified beside the deep-stock / one-week pool design.
9. **THIN travels, its writing status under-specified.** THIN-marked items travel as Scout candidates with completeness state on their face (Scout lines 413, 468, 487, 490). Whether THIN material can become writing material under the pointer-as-lead rule is not settled in the text.

## Where homie overstated — Remmy's corrections, for the record

- **Gatherer under Scout's direction** is verbatim in the current papers (Common Core line 31; Scout line 355) — it is the reconciled design as written. Homie's objection is to the design, not a drift catch.
- **Free-rein intake** is present by Ben's 2026-12-17 ruling and reconciled with verification in v0.2 (Scout line 202; line 184 de-ranks the sources survey). The cage contradiction homie cited is already resolved in the current text.
- **Catalog slice sync** is more named than homie credited: the Chain draft (lines 117–122, §6) describes the synced production slice — digest-checked, versioned, with rollback — and names the phone store. The remaining gap is smaller than "unnamed."
- **Individuality, law vs craft,** is a labelling tension: the Writer checklist item 14 heads it "CRAFT" while §3 carries it as the Rule. Not two conflicting instructions.
- **The render-review failure path:** the review gate and no-air-on-fail are in the record (lists line 4213, 2026-12-22), and the paper's log window shows review pass/fail — but homie's exact formulation ("block rewritten fast, host fills") was not verified word-for-word. The paper-side gap is confirmed in direction only.

## Unconfirmed — labelled, not findings

- Homie's "set record mis-sequences the trial" — Remmy could not pin it down against the files.
- Homie's "profile pin names the unsuffixed file" point — likewise unpinned.

## What is asked of the examination

Examine the scope paper **and** this correction list together: whether the paper, corrected at the confirmed points, encompasses the whole test app Ben ordered — nothing the build needs left outside it, nothing inside it the record doesn't support. The set findings (6–9) are in scope of the examination because the build carries the set's texts into the phone; whether the set's precision repairs must land before the build, or can ride behind it, is part of what the examination should rule on. The buffer count (item 1) is Ben's word to give, not the examination's.
