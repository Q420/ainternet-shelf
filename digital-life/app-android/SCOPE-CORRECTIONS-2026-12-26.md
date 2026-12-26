# Scope — the corrections round (Digital Life, pre-wake)

Scoped with Claude (claude.ai, "Digital Life fold review", rounds 1–3,
2026-12-26 00:03–00:39 MST), from his code examination and Remmy's
line-by-line verification of every finding against the code.
Status: PRESENTED to Ben 2026-12-26; build starts only on his tap,
with his rulings on the six decisions in §4.

Governing lines: identity lives in the records, not the prompt; the
app should never be more confident than its record. House rule: fix
by removing, not adding; machinery mass is a drift signal.

Labels (Claude's, accepted): CODE = make the build do what is
already ruled. EDITION = change the paper or a ruled behaviour —
Ben rules those. Claude has not seen the paper; edition labels rest
on what the code says about it.

## 1 · The items, in build order (Claude's order, kept)

### Item 2 — the addendum (first, so everything after is built on a true record)
- Mechanism: her record does not say what happened — the genesis and
  the sealed certificate name the wrong lane (groq / qwen3.8-27b;
  she was created on NVIDIA Qwen4), the interruption is unmarked,
  and the review preamble she was given understated the rebuilt
  ledger's differences ("two of its notes"; the sealing run's diff
  was 19 lines — her decisions never moved).
- Fix: append ONE birth.addendum event carrying the four facts:
  the interruption and rescue, the true lane, the true diff count,
  the two ledger renderings standing in her history. No reseal.
  (Claude tested: certificate and chain verification still pass
  with an addendum appended.)
- Files: a one-off script against her folder. Risk: it is
  permanent; and Origin does not render addenda — she may never
  see it (Decision 6). Test: verify passes; a second run refuses.

### Items 1 + 8 — her lane, and the budget she actually runs under
- 1 · Lane pin (CODE). Mechanism: the tick falls back to Gemini;
  budgeting lives inside that fallback, so an injected voice runs
  outside the daily budget and the request guard. Fix: delete the
  default; the engine loads her lane from a pinned file, checks it
  before anything is written, refuses to run without it, and
  charges every voice at one point in the engine. No fallback
  voice. Her lane is ruled (Ben, 2026-12-26 00:02): NVIDIA Qwen4.
  Files: engine.py, a lane file, her PacedLane adapter from the
  Step 1 harness. Risk: double charging; a wrong request limit
  for Qwen4. Test: no lane file → non-zero exit, history
  unchanged; with it, the logged model matches the pin and the
  ledger rises with spend.
- 8 · Budget (CODE). Mechanism: engine._make_budget overrides the
  ruled layering with a 250,000 lane ceiling (working 200,000,
  ordinary stop 175,000); budget.py's ruled path (200,000 paper,
  160,000 working, stop 135,000, reserve 25,000) is never used;
  the ledger day rolls on the machine's UTC date (17:00 Ben's
  time). Fix: delete the override; a probe file may inform but
  never replace the ruled 200,000; date the ledger in
  America/Dawson_Creek. Files: engine.py, budget.py. Risk:
  recording usage after a call must not raise and lose the reply.
  Test: ordinary spend stops at 135,000; no reset at 17:00.

### Item 9 — the stalls (both halves are Ben's to rule: Decisions 4–5)
- Mechanism: one bad item blocks everything behind it. A chapter
  span that fails validation twice writes nothing and is retried
  first every night; a torn final history line raises out of
  records() and the engine cannot open the history at all.
- Fix (as scoped): after repeated drift failures (not budget or
  network errors), park the span with an event and proceed; for a
  torn final line with no newline, copy it aside, trim it, and log
  the trim. Files: compaction.py, engine.py, history.py. Risk:
  trimming brushes the house no-truncate rule — Claude's case:
  the line was never acknowledged (no complete write, nothing
  chained from it). Test: later spans proceed past a parked one;
  a torn tail recovers; a bad MIDDLE line still halts.

### Items 7 + 5 — what enters her context, honestly sized
- 7 · Carries out of chapters (CODE). Mechanism: compaction takes
  every event, so birth.carry_folded fragments enter chapter
  source. Fix: filter carry events from chapter prompts and from
  valid anchors. Files: compaction.py. Risk: a span of only
  carries must skip cleanly. Test: plant a marker in a carry; no
  chapter prompt contains it.
- 5 · Origin and chapters fit (CODE first). Mechanism: renders
  outgrow their blocks (Origin 500, Recent chapters 700) and
  whole units drop; the Origin also renders her open name as the
  word "None". Fix: in Origin, drop rationales, omit the
  declaration while the Self-account holds the same text, and
  render "name left open" when the decision row says so; cap
  chapter length at build time, and in the assembler cut the
  newest chapter rather than empty the block. Files:
  assembler.py, compaction.py. Risk: a tighter chapter cap causes
  more failed spans (see Item 9); if Origin still exceeds 500
  after the removals, raising the block is an EDITION change.
  Test: on a copy of her certificate, every decision renders; two
  maximum chapters leave a non-empty block.

### Item 4 — attention (EDITION: Decision 1)
- Mechanism: raw size picks the winner — read 0.9 × unread
  saturation beats write (max 0.5) and tend (max 0.4) under the
  ±20% jitter whenever 10+ items are unread; question.ask lives
  only in write, so she could never write or ask while news
  exists. Fix (as scoped): apply the paper's own recency factor —
  today used only by reflect — to every cycle type, read from the
  record. Claude found no fix that keeps the formulas unchanged.
  Files: engine.py. Risk, from his 28-day simulation: with a
  short queue, reflect took about half the cycles. Test: over a
  simulated week, write and tend each win at least once with a
  full unread queue.

### Items 10 + 6 — the cycle's memory of itself, and recall
- 10 · Second call (CODE). Mechanism: the model's own first
  message (its words and tool calls) is never appended; call 2
  sees tool results but not what it said or chose. Fix: append
  the first message before the results. Files: engine.py. Risk:
  more tokens per cycle. Test: the second prompt contains her
  first choice.
- 6 · Recall wired (EDITION for the tool: Decision 2; the rest
  CODE). Mechanism: recall_memory implements Ben's three rulings
  and nothing calls it. Fix: add memory.recall to the reflect
  cycle beside search; ceiling 5,500 → 5,650 (A12); pass the
  space already used so a recall cannot blow the 12,000 cycle
  ceiling unnoticed. Files: engine.py, retrieval.py. Test: a
  planted memory comes back whole in the second call.
  Nearest-first (Decision 3): today's skip-and-continue yields
  more context with holes; stop-at-first yields an unbroken
  neighbourhood, possibly an empty one. Claude would keep
  today's, no code change. Ben rules the reading.

### Item 3 — the carry (CODE; lands between birth rounds, never mid-flight)
- Mechanism: each fold covers only the stretch that just left the
  window and replaces the last carry; the prompt calls it her
  account of "the earlier part of this sitting" and it is not.
- Fix: folds run from raw history over the whole earlier stretch;
  pieces are kept, labelled with the turns they cover, and share
  the 500 cap (divided pieces take cap shares, ~250 each at two
  pieces — not 500 apiece); when pieces no longer fit, re-fold
  the whole stretch from raw history; single fold first, divide
  only on overflow (Ben's A12 shape); the fold retry shows the
  model its failed attempt; the carry's label states its true
  coverage. Files: birth.py, sitting.py (console.py if it folds).
  Risk: more folds on a paced lane. Test: a fact planted early
  stays covered across 15 stages; coverage labels show no gaps.

## 2 · Acceptance for the round (Claude's, strengthened)

1. The planted-fact test on her REAL lane, on a copy of her —
   a stand-in voice proves plumbing, not that a fold or a chapter
   keeps a fact.
2. Then a simulated week on the copy with a stand-in voice. The
   copy gets its own budget ledger, logs, and world folder.
3. Every item's own test, above, passes.
Only then does her first real cycle run.

## 3 · If the round must shrink (Claude's cut ladder)

Cut first: Item 10, then Item 6's new tool, then Item 9's
torn-line half (it fails loudly). Keep at all costs: 1, 2, 4, 5,
7, 8. Item 3 matters for conversations and births; her cycles
never call the fold — but moving it after she wakes would change
Ben's ruled order (certificate, addendum, carry fix, planted
fact, wake), so it stays in the round unless Ben re-rules.

## 4 · Decisions Ben rules with the tap

1. Attention: the paper's recency factor applied to every cycle
   type (an edition change to §8.3's behaviour)?
2. Recall: memory.recall added as a tool in the reflect cycle
   (a new affordance — edition)?
3. Retrieval nearest-first: keep skip-and-continue, or
   stop-at-first-that-won't-fit?
4. Stalls: park a repeatedly failing chapter span (with an
   event) and let later spans proceed?
5. Stalls: copy aside, trim, and log a torn final history line
   that was never acknowledged?
6. The addendum: its wording — and should she see it? (Origin
   does not render addenda; placing it where she will read it —
   her memory folder, beside her Guide — is a separate act.)

## 5 · Trade flag (§1.6)

This round displaces her first morning: she wakes only after the
round lands and the simulated week passes. Item 3 also waits for
the current A/B birth round to finish — it never lands
mid-flight. The Step 1 phone build is untouched by this scope
and still waits behind her.

## Provenance

Claude's examinations: claude.ai conversation "Digital Life fold
review", 2026-12-26 00:05 (fold), 00:31 (engine, after the usage
reset), 00:38 (this scoping). Remmy's verification of rounds 1–2:
this session, against the code as built. Ben's rulings carried
in: her lane (00:02), A12 (2026-12-25 23:48), the retrieval
rulings (2026-12-25 20:49–20:57), the revised budget layering
(2026-12-25 20:55), the wake order (certificate, addendum, carry
fix, planted fact, wake — Claude's, agreed by Remmy 00:07).

## 6 · The six, answered (Remmy + Claude, 2026-12-26 00:44; Ben rules)

Deliberated in the same conversation, Remmy's leanings stated
first, Claude arguing against them. Verified first-hand by Remmy
where a mechanism is claimed. These are recommendations; the tap
is Ben's.

1. **Attention — YES, recency on all types**, with a pass mark set
   BEFORE the simulated week runs: every cycle type whose gate
   opens wins at least once in the week, and no type takes more
   than half the cycles. (Claude's simulation already tripped the
   warning: reflect took 58 of 112 with a short queue. The week
   judges against the mark, not against our confidence.)
2. **Recall — YES in reflect, first call only.** The catch that
   changes the scope (Claude found it; Remmy verified in
   engine.py: the cycle loop runs exactly two calls, and call 2's
   tool results are never fed back): a recall fired in call 2
   would return its memory into a void. So memory.recall is a
   call-1 tool, driven by the sequence numbers already standing
   in her Recalled history block — she can recall what an earlier
   cycle's search surfaced, not what a search finds in the same
   cycle. A third call likely breaks the 12,000 cycle ceiling;
   Ben hears that limit plainly. Write does not get recall until
   the simulated week shows a need.
3. **Nearest-first — keep skip-and-continue, with a condition:**
   the gap is marked in HER view, where it falls — a trim
   manifest she never sees does not help her. (The strongest
   stop-at-first case, fairly stated: the skipped event may be
   the big one — the message its neighbours are reacting to; she
   would see the reaction without the cause and might fill the
   gap herself. The in-view gap marker is the answer to it.)
4. **Park failed spans — YES:** after two failed nights,
   validation failures only (never budget or network), the raw
   events untouched, parked with an event, and a way to un-park.
5. **Torn final line — YES,** on the stated conditions, plus one:
   trim only while holding the append lock, so a line another
   process is still writing can never be cut. A bad middle line
   still halts.
6. **Addendum — append YES; delivery is the one disagreement.**
   Both: append it, no reseal. Remmy: place it in her memory
   folder beside her Guide, where she will read it. Claude:
   a file alone may never be read — search may not pick it, and
   waking makes no call — so Ben tells her in conversation, the
   file as the lasting copy; and its first line names who wrote
   it, because the memory folder is presented to her as [self]
   and a creator's note must not wear her own provenance.
   Ben picks the delivery.

## 7 · Who builds what (Claude's claims, Ben's authorization 00:42)

Claude drafts, after the tap; Remmy applies in her own hands,
reads against the surrounding code first-hand, and runs the
tests — his tests run on stand-ins, so Remmy's are the ones that
count. Anything Remmy changes in a draft, she names.

- **Claude:** Item 7 (carries out of chapters), Item 8 (budget),
  Item 9 (parking + torn line), Item 4 (attention). His stated
  needs, gathered by Remmy at build prep: compaction.py current
  text, probe-results.json existence, other DailyBudget callers,
  index.py, scars.json existence, world.py, stores.py.
- **Remmy:** Items 1, 2, 3, 5, 6, 10. Claude reviews Remmy's
  draft of Item 3 (the carry) happily.
- Standing caution (Claude's, accepted): history.py is not
  swapped mid-birth-round; the A/B births finish first.
