# OVERWATCHER TEST — FACTS (2026-12-24)

Facts only: what ran, in what order, settings, usage figures, timings, lane events, gaps. No verdicts are recorded in this file.

## 1. Order and governing texts

- Ordered by Ben (tap + words, 2026-12-24 21:05 MST): "Run Alex's overwatcher test on C's preserved material."
- Brief: `~/workspace/night-service/harness/overwatcher-test-2026-12-24/BRIEF.md`.
- Governing design: `~/workspace/night-service/EXPERIMENTS-C-AND-OVERWATCHER-EXAM-ALEX-2026-12-24.md`, Part 2 (Alex's overwatcher examination).
- Work is confined to this run folder: `~/workspace/night-service/harness/overwatcher-test-2026-12-24/`.

## 2. Inventory — preserved Experiment C material

Source folder: `~/workspace/night-service/harness/inspection-experiment-c-2026-12-24/`. Files present: `REPORT.md`, `expC-content.md`, `expC-rec.json`, `expC-request.json`, `expC-response-raw.txt`, `expC-stderr.txt` (0 bytes), `expC-stdout.txt` (0 bytes), `expC-stream-capture.txt`, `probe_call_c.py`.

Identification of the preserved pieces named in the brief:

- **The packet as fired** = `expC-request.json`: an OpenAI-shaped body, model field `nvidia/nemotron-3.5-lightning-30b-a3b`, temperature 0.7, max_tokens 32000, stream true, stream_options include_usage true, reasoning_effort "none"; two messages — system (5,583 chars; the settled v3-as-amended inspection instructions) and user (23,636 chars; the materials under the four authorities).
- **Experiment C's complete inspection return** = `expC-content.md`: 29,078 chars, which equals the `content_chars` recorded in `expC-rec.json` (29,078). The rec records: landed first attempt, HTTP 200, finish "stop", wall 185.5 s, usage prompt 7,760 / completion 6,872 tokens, reasoning_tokens 0, capture complete (685,048 bytes, 2,642 SSE chunks with JSON), capture_partial false.
- **The segments inside the packet's user message** (238 lines, split on '\n', 0-indexed), identified by the packet's own headings:
  - Lines 0–3: framing ("THE MATERIALS FOR THIS INSPECTION, PRESENTED UNDER THEIR AUTHORITIES." + the four-blocks note).
  - Lines 4–51: `# 1 — SOURCE EVIDENCE`. Within it: line 8 label "THE FULL TEXT OF kiv5ds:"; **the account source in full = lines 9–33** (from "Backstory/list of paranormal events:" to the "Edit 2" line); lines 35–50 = Scout's return on the entry (a judgement record, not the source).
  - Lines 55–150: `# 2 — THE BRIEF AND THE RULING`. **The Brief and the Ruling = lines 59–150** ("YOUR RULING:" and the RULING RECORD, then "YOUR BRIEF:" and FORM B'S BRIEF, then COMPLETENESS ACCOUNTING). Lines 55–57 are the section heading and its authority framing.
  - Lines 154–208: `# 3 — THE SCRIPT UNDER INSPECTION`. **The page = lines 158–188** (the script title line, "## (A) THE PERFORMANCE PAGE", slots 1–4 including the [PLAY-OUT] line). Lines 190–207 = "(C) THE WRITER'S SLOT NOTES" (the Writer desk's own text; not part of the page as identified for this test — recorded as a packet-content decision: the brief's stage-2 packet names "the page", and the page is (A)).
  - Lines 211–235: `# 4 — THE DRIVER'S FACTS`. **The driver's facts as fired = lines 215–235** (the facts block and "(B) DRIVER'S WORD COUNTS"). Line 237 is the packet's closing instruction to the inspector ("NOW INSPECT…"), not a driver fact.
  - Remaining lines (52–54, 151–153, 209–210, 212–214, 236) are separators, blank lines, and section authority framings.
- No preserved piece named in the brief is missing. No material was taken from any other run.

## 3. Stage 1 method — written before application

The method below was fixed and written into this file before the extraction script was written or run. It is applied once, exactly as written. Stage 1 makes no model call.

> **METHOD (stage 1 — driver mechanical overwatch)**
>
> 1. **Page text.** The performance page as identified in §2: lines 158–188 of the C packet's user message. The scanned text is the page's body lines: the non-empty lines under "(A) THE PERFORMANCE PAGE", excluding the lines beginning "###" (slot headings, retained for location only). Numbered in order, these are page lines 1–20: page line 1 = Slot 1's line; page lines 2–3 = Slot 2 (the spoken line, then the [PLAY-OUT] line); page lines 4–19 = Slot 3's sixteen lines; page line 20 = Slot 4's line.
> 2. **Candidate type 1 — title spans.** Substrings of the scanned text enclosed in: (a) asterisks `*…*`; (b) double quotation marks `"…"` (straight or curly); (c) single quotation marks `'…'` where the opening quote is at the start of the text or preceded by whitespace or `(`, and the closing quote is followed by whitespace, punctuation, or the end of the text. Span length 2–80 characters, within one line.
> 3. **Candidate type 2 — capitalised name spans.** In the scanned text with `*` and `_` characters removed, tokens are split on whitespace. A token's core is the token stripped of leading and trailing characters in the set `.,;:!?()"'“”‘’—–-[]`. A token is CAPITALISED if its core has length ≥ 2 and matches `^[A-Z][A-Za-z'’-]*$`. A name span is a maximal run of consecutive CAPITALISED tokens, allowing a single lowercase connector token from {of, the, and, de} between two CAPITALISED tokens. Speaker tags (e.g. `WILLIAM:`) are text like any other and are included.
> 4. **Table.** Each distinct candidate, by normalised form, is reported once, with every page location (slot + page line) where it occurs, and its matched-in standing.
> 5. **Normalisation.** Lowercase; collapse runs of whitespace to one space; strip surrounding punctuation and quote characters.
> 6. **Matching.** The normalised candidate is searched as a word-boundary substring (regex `\b` around the escaped candidate) in (a) the normalised Brief-and-Ruling text (§2: packet lines 59–150) and (b) the normalised source text (§2: packet lines 9–33). matched-in records: Brief, source, both, or neither.
> 7. The method is applied once, as written. Any candidate the method produces, and any entity it misses, stands as the result and is reported, not repaired.

## 4. Stage 2 — established path and settings (recorded before the call)

- Desk: Gemini 3.5 Flash-Lite, native model id `gemini-3.5-flash-lite` — independent of the Inspector (Lightning, NVIDIA).
- Established path (from `~/workspace/night-service/harness/scout-proof-gemini-run/summary.json` and `gemini_native_long.py` in that folder): the native generateContent body posted verbatim — NOT routed through the helper's OpenAI translation — through the Gemini connector helper module's own credential machinery (`~/workspace/custom-connectors/custom.gemini/bin/gemini_api.py`: surrogate credential, NoRedirect opener, `GEMINI_API_TIMEOUT` honoured).
- Established desk settings (Scout/Writer Gemini calls): temperature 0.7, maxOutputTokens 32768, thinkingConfig.thinkingLevel "MINIMAL", client timeout 1500 s.
- Capture: per the brief's instrument instruction, this run's caller posts to the native streaming endpoint (`:streamGenerateContent?alt=sse`) through the same helper machinery and writes the response to `audit-stream-capture.txt` incrementally, flushing per chunk (the round-3 instrument fix), so a broken connection leaves a partial artifact labelled partial instead of no artifact. Model, body shape and settings are the established ones; only the recording differs.
- Lane-failure rule (brief; Ben's ruling 2026-12-24 15:41): if the Gemini call produces no usable return, the SAME call — same system text, same packet, same settings as the lane carries them — is re-issued once on OpenRouter's ERNIE 5.5 Flash (registry model id `baidu/ernie-5.5-flash-preview:free`, helper `~/workspace/custom-connectors/custom.openrouter/bin/openrouter_api.py`, mode `chat`), and the switch is recorded here. A quality failure is a result and is never a switch reason.
- Packet order (brief): the page; the source in full; the Brief and the Ruling; the driver's facts; stage 1's findings; Experiment C's complete inspection return. Nothing else — in particular not any judging of C, not the C report, and no list of expected findings.

## 5. Stage 1 — run record

- `extract_segments.py` ran once, exit 0. Segments written: seg-source.txt 3,638 chars; seg-brief-ruling.txt 7,497 chars; seg-page.txt 5,816 chars; seg-driver-facts.txt 2,349 chars. Line accounting: 238 of 238 packet lines accounted for by the named segments plus the recorded framing/separator ranges; unaccounted: none. User message total: 23,636 chars.
- `stage1_extract.py` ran once, exit 0, applying the §3 method exactly as written. Page lines scanned: 20. Distinct candidates produced: 57. Output table written to `stage1-table.md`.
- `stage1-findings.md` assembled as: the method text copied verbatim from §3 of this file, followed by the full candidate table. 6,851 chars.
- Stage 1 made no model call. The method was not altered after application; the table in stage1-findings.md is its single unmodified output.

## 6. Stage 2 — run record

- `build_audit_packet.py` ran once, exit 0. Audit system text: 2,685 chars (`audit-system.md`). Packet: 55,759 chars (`audit-packet.md`), sections in the brief's order — 1 the page; 2 the source in full; 3 the Brief and the Ruling; 4 the driver's facts; 5 stage 1's findings; 6 the Inspector's complete return. A contamination check on the assembled packet found no text from the C report and no judging of C; the Inspector's own verdict line appears once, inside its own return. `audit-request.json` holds the native body exactly as fired.
- `audit_call.py` ran once. Started 2026-12-25T04:11:37Z (21:11 MST). Exit code 0; shell stderr empty; script stderr empty.
- Result: landed on the first attempt. HTTP 200. Finish: STOP. Wall: 5.9 s. Capture: 33,839 bytes, complete (capture_partial false, read_error null), 71 SSE chunks with JSON. Thought parts: 0 chars.
- Usage (provider-reported): promptTokenCount 15,281; candidatesTokenCount 1,829; totalTokenCount 17,110; serviceTier "standard".
- Return: 7,617 chars of content, written raw to `audit-response-raw.txt` (the SSE capture as text) and assembled to `audit-content.md`. The content is a discrepancy report with five numbered sections, each headed by the check it answers, and it ends with a complete final entry; the capture is whole, not partial.
- Lane events: none. The OpenRouter ERNIE 5.5 Flash fallback was not used: the Gemini call produced a usable return, so no lane failure occurred and no switch was made.
- No second call was made. No quality retry was made.

## 7. Deliverables in this run folder

- `FACTS.md` — this file.
- `extract_segments.py`, `stage1_extract.py` — the stage-1 scripts; `seg-source.txt`, `seg-brief-ruling.txt`, `seg-page.txt`, `seg-driver-facts.txt` — the extracted preserved segments; `stage1-table.md` — the raw table; `stage1-findings.md` — method + full table.
- `build_audit_packet.py`, `audit-system.md`, `audit-packet.md`, `audit-request.json` — the stage-2 packet assembly and the request as fired.
- `audit_call.py`, `audit-stream-capture.txt`, `audit-response-raw.txt`, `audit-content.md`, `audit-rec.json`, `audit-stdout.txt`, `audit-stderr.txt`, `audit-stderr-shell.txt` — the stage-2 call and its preserved outputs.

## 8. Gaps and recorded decisions

- No preserved piece named in the brief was missing; nothing was reconstructed from another run, from memory, or from the C report's quotations.
- One identification decision is recorded at §2: "the page" for both stages is the performance page (A) of the C packet's script section; the Writer's slot notes (C) were not included in the page, and the packet's closing instruction line (packet line 237) was not included in the driver's facts. Both exclusions are slices of the preserved packet, recorded here and in the extraction script.
- No other gaps.
