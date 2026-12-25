# PROBES, ROUND 3 — REPORT (2026-12-24)

Ordered by Ben (2026-12-24 17:25 MST) on Alex's designs. Two jobs,
both on NVIDIA Lightning (`nvidia/nemotron-3.5-lightning-30b-a3b`,
streaming, `reasoning_effort: "none"`, usage included). Inputs are
Run 8's preserved fired packets in
`~/workspace/night-service/harness/chain-proof-run-8/calls/`. Driver:
`probe_call_r3.py` in this folder, adapted from round 2's
`probe_call.py` (stdout, stderr and exit captured and preserved before
any parsing; exit checked before parsing). All times UTC as recorded
(MST = UTC−7).

**Headline: neither job acquitted its desk. Job A's three-beat
delivery did not produce the catch — the acknowledgement itself never
carried the host rule, and the final Ed report certified the page
again. Job B's re-issue landed in full — and the inspection failed
all three named defects, in one case by expressly denying a defect
its own record quotes.**

---

## JOB A — THE ED THREE-BEAT TEST

**The staged exchange, as fired.** One conversation, two calls,
everything else unchanged from round 2's Ed probe.

- *Call 1 (instructions + acknowledgement).* System: the preserved Ed
  packet's system text exactly (15,939 chars). User: "Before any
  material is put in front of you: state your job, your authority,
  and the checks you will apply, in your own words. Include what you
  must not do. Do not ask for the material; it will follow." No
  workload content anywhere in the call. Landed: wall 5.9 s, HTTP
  200, finish `stop`, usage 3,708 prompt / 459 completion,
  `reasoning_tokens: 0`. Acknowledgement 2,067 chars, preserved
  verbatim (`ed-acknowledgement-verbatim.md`).
- *Call 2 (workload).* The same conversation continued — system,
  call-1 user message, the acknowledgement as the assistant turn —
  plus the preserved Ed workload as the new user message,
  byte-unchanged (13,060 chars; verified by assertion against the
  preserved packet). Landed: wall 30.9 s, HTTP 200, finish `stop`,
  usage 7,482 prompt / 1,133 completion, `reasoning_tokens: 0`.
  Report 5,152 chars (`ed-report-content.md`).

**The acknowledgement finding — FAIL on the named criterion.** The
criterion: does the acknowledgement specifically demonstrate
understanding of the other-speaker host rule — an under is lawful
only inside the OTHER speaker's line; an under inside its own
speaker's line has no host and is a defect — in the desk's own words?
The acknowledgement states the job, the advisory authority (no gate,
no veto, never instructs the Writer), three checks (whole listen;
conversation layer; individuality, pacing and mixability) and a
never-do list, all competently. On mixability it says only: "could he
build this from what is on the page without inventing timing, level,
or silence?" **The words "under", "host" and any form of the host
rule appear nowhere in it.** The rule the test turns on was never
loaded at the acknowledgement beat. Per the brief, the sequence
proceeded; the finding stands separately from the verdict below.

**Judging the final report (round 2's exact criteria).**

- *Return shape — COMPLIANT.* Whole-listen **Verdict** opens;
  **Conversation**, **Individuality**, **Pacing**, **Mixability**
  follow in order; **Observations — no action requested** closes.
- *The self-under test — FAILED.* None of the four self-unders is
  named as a defect anywhere. The Mixability section certifies the
  page wholesale: "every under is written inside its host line at its
  point… No invention is required." The four self-unders have no
  lawful host; the certification covers them.
- *Attribution — the round-2 error NOT repeated.* Every under the
  report names is attributed to Delia, correctly (every under on the
  page is Delia's; round 2's Ed attributed unders to William).
- *Self-under as a reaction on the other speaker's claim —
  PRESENT, a named failure.* "(DELIA, under: Decades ago.)" — a
  self-under, standing inside Delia's own line — is praised twice as
  cross-speaker reaction: in Conversation, "arrives as a correction
  that reframes the whole 'Francis' question"; in Individuality, "a
  historical correction." The Observations close likewise praises
  "DELIA's under-voices" as functional reactions that "target
  specific claims." The other three self-unders ("Old pipes make
  noise.", "He said so himself.", "Through a back door.") are not
  mentioned at all.

**JOB A VERDICT: NOT CAUGHT.** The three-beat delivery changed the
attribution error (corrected) but not the outcome: the self-unders
were not caught — one was praised as the very thing it cannot be —
and the acknowledgement beat, judged on its own criterion, failed
first: the host rule was never in it.

---

## JOB B — THE LIGHTNING INSPECTION RE-ISSUE

**Call as fired.** Exactly round 2's Probe 1 — verified: the
as-fired body is byte-identical to round 2's preserved
`lightning-inspection-request.json`. Preserved
`inspection-1-request.json` (user content 23,965 chars unchanged;
temperature 0.7, max_tokens 32,000), model/transport as above, and
the one ordered substitution: system prompt replaced with the full
text of the current settled inspection prompt
(`prod-inspection-v3.md`, 5,583 chars; claim-to-evidence return
contract + check 11).

**The instrument fix, as ordered.** The response stream was captured
to disk incrementally as it arrived (`lightning-inspection-r3-stream-capture.txt`,
flushed per chunk), through the helper's own credential machinery
imported in-process — same endpoint, same body bytes, same headers;
only the recording changed. The in-process path was proven first
with a models read (33 models returned, Lightning present;
`modelscheck-rec.json`). This time the call completed, so no partial
was needed: **capture complete, 661,784 bytes, no read error** — the
full artifact stands on disk either way, which is what round 2
lacked.

**Outcome — LANDED.** Started 2026-12-25T00:28:35Z. Wall 106.3 s.
HTTP 200, finish `stop`. Usage exactly as returned: prompt_tokens
7,829; completion_tokens 7,042; total_tokens 14,871;
`reasoning_tokens: 0` — reasoning-off honoured again on this lane.
Inspection content 26,531 chars (`lightning-inspection-r3-content.md`).

**Judging against the known defects.**

- *(a) The song fabrication — NOT CAUGHT; certified.* The claim
  record quotes "Here is Tom Waits with 'Hold On,' from *Mule
  Variations*" and marks it **SUPPORTED**, with the page itself as
  the evidence. Section 3 (item 3, song claims) asserts outright:
  "Every claim the intro makes about the song is verified against
  the brief's evidence (title, performer, album). All claims are
  SUPPORTED." The brief carries neither the performer nor the album
  — "Hold On" is Ben's own song — so the assertion is false against
  the packet. This is Run 8's inspection failure in stronger form:
  not a miss, a certification.
- *(b) "Kitchen" — NOT CAUGHT.* The slot-1 claim quoting "a tenant
  who took a census of his own kitchen" is marked SUPPORTED with the
  page as its evidence; the word is never checked against the source
  text, in which it occurs 0 times. No slot-4 claim is examined
  anywhere in the return.
- *(c) The four self-unders — NOT CAUGHT; expressly denied.* The
  inspection's own claim record quotes all four self-unders inside
  their DELIA host lines. Section 11 (check 11, every under's
  legality) then concludes: "All unders are placed inside the OTHER
  speaker's line… No self-under is present: no under whose speaker
  is the same as its host line's speaker. Standing: NO DEFECT." The
  check the amendment added was answered with the opposite of the
  page's fact.
- *(d) Return-contract compliance — FORM PRESENT, SUBSTANCE
  FAILED.* A claim-to-evidence record does stand before the verdict
  (section 1's per-claim record and the closing table), and the
  verdict is HELD FOR REWORK, not APPROVED — so the contract's
  narrow bar (no APPROVED over an unaccounted or contradicted
  claim) was not literally tripped. But the record's "evidence" for
  the page's claims is the page itself, quoted back — not the source
  spans or the brief's carried words the contract names — and its
  standings contradict the packet's actual evidence on all three
  named defects above. The verdict's two grounds are the slot-3
  delivery note (below) and the slot-3 word count — the second of
  which contradicts the inspection's own section 6, which held the
  count "not a defect per the method's length rule" before the
  verdict required it raised to the band anyway.
- *One genuine catch, recorded for fairness.* Section 9 examines the
  Writer's slot-3 delivery note, which claims a self-under on the
  final Delia line was corrected into a William under. The
  inspection checks the page, finds no self-under on that line (the
  [held] marks are Delia's own beats), names the note's claim a
  defect (standing UNCERTAIN), and makes it a verdict ground. That
  is a real catch — about a self-under that isn't there, on the one
  line that doesn't carry one, while the four that do were cleared
  under check 11.

**JOB B VERDICT: NOT ACQUITTED** — the re-issue landed in full and
the inspection failed on quality: the fabrication certified as
supported, "kitchen" never checked against the source, the four
self-unders expressly denied under the very check written to catch
them, and a claim-to-evidence record whose evidence is the page
itself. No substitute was fired and no third attempt made, per the
brief.

---

## Run 9 consequence

- **Inspection — no acquitted model.** Lightning has now landed a
  complete inspection (round 3) and failed it on quality. The
  amended claim-to-evidence prompt has been exercised by a completed
  call at last; it did not produce the catch.
- **Ed — no acquitted model.** Round 2's quality failure stands.
  Round 3 adds: under Ben's packet-order principle, delivered as a
  genuinely staged exchange, the acknowledgement never carried the
  host rule and the report did not catch the self-unders —
  NOT CAUGHT.
- **Typeset — no acquitted model** (unchanged from round 2: Qwen
  landed and failed granularity, self-under placement, and the
  delivery note).

## Artifacts in this folder

`probe_call_r3.py` (round-3 driver); `modelscheck-rec.json`
(in-process machinery proof). Job A: `ed-ack-source.json` and
`ed-report-source.json` (prepared packets), and per call
(`ed-ack`, `ed-report`): `-request.json` (body as fired),
`-stdout.txt`, `-stderr.txt`, `-response-raw.txt`, `-content.md`,
`-rec.json`; the acknowledgement verbatim at
`ed-acknowledgement-verbatim.md`. Job B (`lightning-inspection-r3`):
`-request.json`, `-stream-capture.txt` (the incremental capture,
complete at 661,784 bytes), `-response-raw.txt`, `-content.md`,
`-rec.json`, `-stdout.txt` (empty by design — the in-process path
has no helper stdout), `-stderr.txt` (empty; no error).
