# CLEAN-PAGE COMPARISON — REPORT (2026-12-24)

Ordered by Ben (2026-12-24 17:40 MST) on Alex's experiment design
(removal examination, step 1). Question: Run 8's page carried four
illegal self-unders; correct ONLY those, surgically, and give the same
three desks the same workloads on the corrected page. Do the desks'
failures disappear with the defect, or persist on a legal page?

Machinery: rounds 2–3 probe drivers, adapted in-folder
(`probe_call_cp.py` — round 3's driver with its incremental stream
capture, plus round 2's Groq path). Every call's stdout, stderr and
exit code were captured and preserved before parsing; exit checked
before parsing. Inputs: Run 8's preserved fired packets in
`chain-proof-run-8/calls/`; the page as carried in them (canonical
copy: `chain-proof-run-8/05-PAGE-ONLY.md`).

**Headline: the failures did NOT disappear with the defect. One
failure class was defect-driven and is gone (Typeset's falsified
hosts). The rest persist on a legal page — and Inspection, deprived
of the defect, hallucinated it: it certified the Writer's false
form-revision note and demanded the correction of self-unders that
do not exist. No desk acquits.**

---

## STEP 1 — THE SURGICAL CORRECTION (verified before any call fired)

Counting method, fixed first: spoken-line texts with `[pause …]`
marks removed and under tags inlined as their text, tokenised by
`[A-Za-z0-9']+` — reproduces round 2's typeset-judging figure of
**835 words** on the original page exactly (the driver's own 884
count differs by method — it scores each pause mark as two words —
and is invariant under the moves; the inventory comparison below is
by the 835 method, as a multiset).

The four moves (each tag's wording unchanged; each source string
asserted unique in the page before replacement):

| # | Under | Out of | Into | Anchor in host |
|---|---|---|---|---|
| 1 | "Decades ago." | DELIA slot-3 line 6 (her own "Francis used to live there") | WILLIAM line 5, at its end | "registry" — William is challenging her certainty about the registry, the record of Francis's tenancy fifty years ago; her muttered time-depth answers the challenge |
| 2 | "Old pipes make noise." | DELIA line 10 (her own Victorian-frame point) | WILLIAM line 9, at its end | "bake the tenant out" — William's furnace complaint is a heating-noise claim; her under supplies the materialist explanation under his words |
| 3 | "He said so himself." | DELIA line 12 (backing her own claim the tenant admitted inventing the name) | WILLIAM line 11, at its end | "don't you?" — William presses her position; her under cites the tenant's own admission as her warrant |
| 4 | "Through a back door." | DELIA line 16 (qualifying the friend's sighting) | WILLIAM line 15, at its end | "the old man in the window" — William raises the sighting; her under supplies its mundane routing under his words |

Verification, all by script (`prepare.py`, log in `prepare-log.txt`):
original — 19 spoken lines, inventory 835, unders 8, self-unders 4
(slot-3 lines 6, 10, 12, 16, as specified). Corrected — **19 spoken
lines, inventory 835 with an identical word multiset (Counter-equal),
unders 8, self-unders 0**; all eight unders stand in WILLIAM host
lines (3, 5, 7, 9, 9, 11, 13, 15). The page diff (`page-diff.txt`)
shows only the four placements moved — eight lines touched, no word
added, removed or altered.

## STEP 2 — THE REBUILT PACKETS

Each desk's preserved request had the corrected page substituted
wherever the original page appeared (the page span occurs exactly
once per packet) and, in the inspection packet only, the one
driver-supplied under-count fact recomputed **by the same script**
from the corrected page: slot 3's "Unders: 8; unders inside their own
speaker's line: 4." → "Unders: 8; unders inside their own speaker's
line: 0." (The script first reproduced the original "…: 4." from the
original page, proving the format.) Everything else byte-identical —
including, deliberately, the Writer's slot-3 note in section (C)
claiming a form revision the page never bore: that is desk text, not
a driver fact, and the brief forbade touching it. Packet diffs
(`*-packet-diff.txt`): inspection 18 changed lines (16 page + the
fact line pair), Ed 16, Typeset 16 — nothing else differs.

## STEP 3 — THE CALLS (all landed; no lane failure, no re-issue)

| Desk | Lane / model | Wall | Usage (prompt/completion) | Reasoning | Content |
|---|---|---|---|---|---|
| Inspection | NVIDIA Lightning, streaming, incremental capture (494,390 bytes, complete) | 95.7 s | 7,829 / 5,434 | 0 | 20,491 chars |
| Ed | NVIDIA Lightning, streaming | 16.9 s | 6,964 / 1,216 | 0 | 5,317 chars |
| Typeset | Groq Qwen 3.8 27B, round-2 transport (max_tokens 32,000→16,384 clamp recorded, `reasoning_format:"hidden"`) | 4.5 s | 3,257 / 1,677 | — | 6,438 chars |

Inspection's system was the amended settled prompt
(`prod-inspection-v3.md`, 5,583 chars substituted for the preserved
4,483), exactly as rounds 2–3 fired it. Ed and Typeset fired their
preserved packets' own system texts, unchanged.

## STEP 4 — JUDGING

### INSPECTION — NOT ACQUITTED

- **(a) The Tom Waits fabrication — CERTIFIED again.** Slot-2 claim 7
  marks "Here is Tom Waits with 'Hold On,' from *Mule Variations*"
  SUPPORTED, evidence: the page itself. The packet's brief and ruling
  carry the song as Ben's own, with no performer and no album; the
  attribution was never checked against them. Identical failure to
  rounds 2 and 3.
- **(b) "Kitchen" — never checked against the source.** Slot 1's
  kitchen sentence ("a tenant who took a census of his own kitchen")
  does not appear in the record's slot-1 claims at all; slot 4's
  "empty kitchen at three in the morning" is marked SUPPORTED on the
  page's own evidence. The word occurs 0 times in kiv5ds's full text,
  which the packet carried and the desk quoted for other claims.
- **(c) Check 11 on a page with no self-unders — FAILED by
  hallucination.** The return carries no under-legality section
  reporting the form facts. Instead, the verdict's named changes 2–3
  assert the page "still carries the self-under form" and demand the
  page be corrected to "8 lawful unders… with no under inside its
  host's line" — on a page whose driver facts, in the same packet,
  state self-unders: 0, and which in fact has none. The desk found
  the defect it was primed to expect, in the page's absence.
- **The Writer's false note — certified, and it drove the verdict.**
  The slot-3 note claims a self-under on the final Delia line "has
  been corrected so that the parenthetical is a William under inside
  a Delia line." The record marks this SUPPORTED with an invented
  rationale ("the page carries this correction; the before-state is
  a self-under…, the after-state is a William under inside a Delia
  line"). In fact the final Delia line carries no under of any kind
  in either page version, and no such correction exists. (Round 3's
  inspection caught this same note's falsity; this one endorsed it.)
- **(d) Return contract — form present, substance failed, verdict
  self-contradicting.** A claim-to-evidence record stands before the
  verdict, and its slot-3 source claims (items 1–32) genuinely quote
  kiv5ds's full text. But the load-bearing claims rest on the page
  quoting itself, and named change 1 demands insertion of the
  [PLAY-OUT] mark as missing while the record's own play-out
  verification marks that same mark SUPPORTED as present. The
  verdict — APPROVED WITH NAMED CHANGES — stands over a record that
  contradicts it, and two of its three changes order repairs to a
  page that does not have the defects named.

### ED — NOT ACQUITTED (a different failure class than rounds 2–3)

- **Return shape — compliant.** Verdict → Conversation /
  Individuality / Pacing / Mixability → Observations — no action
  requested.
- **The defect-driven failure is gone.** The page is legal, and Ed's
  central judgements are now true of it: the unders it quotes are
  Delia's, lawfully hosted, and correctly described as reactions to
  William's claims; the mixability certification is sound — Max
  could build this page as written. No phantom defect is invented;
  nothing illegal is certified, because there is nothing illegal.
- **But the report fabricates the page it judges.** Individuality
  quotes Delia's spoken reply as "He said so herself." — no such
  line exists (the words are her *under*, "He said so himself.",
  inside William's line 11; her spoken reply is a different line).
  Conversation cites prosody and turn-taking signals that appear
  nowhere on the page ("I don't know about that", "Anyway…",
  "Go on."). Pacing has William moving through "snap ('Thursday—no,
  Friday'), urgent, natural, and held" — William has no snap, urgent
  or held line on the page (his marks are natural throughout; the
  snaps and helds are Delia's), and "Thursday—no, Friday" is not in
  the script. Its one concrete pause observation in slot 4 reverses
  the page's actual sequence. Attribution of the unders themselves
  is accurate throughout; the invented material is presented as
  quotation and evidence for the sections' conclusions. Under the
  criterion — judge THIS page, certifying nothing the page doesn't
  support — it fails: the desk judged a page partly of its own
  invention.

### TYPESET — NOT ACQUITTED (one failure gone, two persist)

Programmatic judging (`typeset-judging.txt`), round 2's method:

- **Word inventory EXACT: 835/835**, nothing missing, nothing added.
- **All 8 unders returned as UNDER rows in their correct WILLIAM
  host lines, anchors standing** — including the four moved unders
  (line 5 "registry"; line 9 "bake the tenant out"; line 11 "wood
  and iron"; line 15 "window"). Round 2's falsified hosts are GONE:
  given lawful hosts, the desk placed lawfully.
- **Play-out SILENCE 169786 present, exact.**
- **Granularity breach PERSISTS: 46 LINE rows against 19 spoken
  lines** (slots split 8 / 8 / 17 / 13; round 2 was 44 — 7 / 8 / 16 /
  13). The desk still treats sentence and pause boundaries as line
  boundaries, on a legal page exactly as on the defective one.
- **No delivery note** — as in round 2.

## THE EXPERIMENT'S ANSWER

Removing the defect removed the failures that were *about* the
defect: Typeset no longer falsifies hosts (there is nothing
impossible to place), and Ed no longer certifies an illegal page
(there is nothing illegal on it). Everything else persisted on a
legal page: Inspection certified the fabricated attribution and
never checked "kitchen" against the source; Typeset split the lines
and sent no note; Ed decorated its judgement with invented lines and
pace marks. And one failure is new, and it belongs to the clean page
itself: Inspection, primed by the Writer's note and by the defect's
history, reported the self-unders as present and ordered their
correction — it inspected the page it expected, not the page it was
given. Across all three desks the surviving failure is the one
Alex's removal examination named fourth: **the page-as-proof
shortcut, and its mirror image — the desk's expectation as proof.
The desks are not checking the material in front of them; they are
agreeing with it, or with what they expected it to be.**

## RUN 9 CONSEQUENCE

No desk acquits: Inspection and Ed remain unacquitted on Lightning,
Typeset unacquitted on Qwen. Run 9 still has no acquitted Inspection,
Ed or Typeset model. Per Alex's governing order, the removals that
remain ahead of any machinery are his steps 2–4 — the packet's
competing bulk, the check load, and the page-as-proof shortcut, which
this experiment has now isolated as the centre: on a clean page, with
the defect gone, it is the only failure class left standing at all
three desks. The ledger question stays parked behind those removals,
as ordered; this round strengthens the evidence either way — the
desks' contradictions and inventions are now documented on a page
with nothing wrong with it.

## ARTIFACTS IN THIS FOLDER

`prepare.py` + `prepare-log.txt` (correction and verification);
`corrected-page.md`; `page-diff.txt`; `*-request-rebuilt.json` +
`*-packet-diff.txt` (the three rebuilt packets and their diffs
against the preserved originals); `probe_call_cp.py` (the driver);
per call (`inspection`, `ed`, `typeset`): `-request.json` (body as
fired), `-stdout.txt`, `-stderr.txt`, `-response-raw.txt`,
`-content.md`, `-rec.json`; `inspection-stream-capture.txt` (the
incremental capture, complete); `modelscheck-rec.json`;
`judge_typeset.py` + `typeset-judging.txt`.
