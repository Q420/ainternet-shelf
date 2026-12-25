# STAGE 1 — FINDINGS (driver mechanical overwatch, no model call)

Run facts: script `stage1_extract.py` (with segments from `extract_segments.py`), applied once, as written below. Page lines scanned: 20. Distinct candidates produced: 57. The table below is the method's unmodified output.

## The method, as written beforehand (FACTS.md §3)

**METHOD (stage 1 — driver mechanical overwatch)**

1. **Page text.** The performance page as identified in §2: lines 158–188 of the C packet's user message. The scanned text is the page's body lines: the non-empty lines under "(A) THE PERFORMANCE PAGE", excluding the lines beginning "###" (slot headings, retained for location only). Numbered in order, these are page lines 1–20: page line 1 = Slot 1's line; page lines 2–3 = Slot 2 (the spoken line, then the [PLAY-OUT] line); page lines 4–19 = Slot 3's sixteen lines; page line 20 = Slot 4's line.
2. **Candidate type 1 — title spans.** Substrings of the scanned text enclosed in: (a) asterisks `*…*`; (b) double quotation marks `"…"` (straight or curly); (c) single quotation marks `'…'` where the opening quote is at the start of the text or preceded by whitespace or `(`, and the closing quote is followed by whitespace, punctuation, or the end of the text. Span length 2–80 characters, within one line.
3. **Candidate type 2 — capitalised name spans.** In the scanned text with `*` and `_` characters removed, tokens are split on whitespace. A token's core is the token stripped of leading and trailing characters in the set `.,;:!?()"'“”‘’—–-[]`. A token is CAPITALISED if its core has length ≥ 2 and matches `^[A-Z][A-Za-z'’-]*$`. A name span is a maximal run of consecutive CAPITALISED tokens, allowing a single lowercase connector token from {of, the, and, de} between two CAPITALISED tokens. Speaker tags (e.g. `WILLIAM:`) are text like any other and are included.
4. **Table.** Each distinct candidate, by normalised form, is reported once, with every page location (slot + page line) where it occurs, and its matched-in standing.
5. **Normalisation.** Lowercase; collapse runs of whitespace to one space; strip surrounding punctuation and quote characters.
6. **Matching.** The normalised candidate is searched as a word-boundary substring (regex `\b` around the escaped candidate) in (a) the normalised Brief-and-Ruling text (§2: packet lines 59–150) and (b) the normalised source text (§2: packet lines 9–33). matched-in records: Brief, source, both, or neither.
7. The method is applied once, as written. Any candidate the method produces, and any entity it misses, stands as the result and is reported, not repaired.

## The full candidate table

| # | Candidate (first surface form) | Kind | Page location(s) | Matched in |
|---|---|---|---|---|
| 1 | WILLIAM It's | name | Slot 1, page line 1 | neither |
| 2 | You | name | Slot 1, page line 1; Slot 2, page line 2; Slot 3, page line 6; Slot 4, page line 20 | source |
| 3 | People | name | Slot 1, page line 1 | source |
| 4 | They | name | Slot 1, page line 1; Slot 2, page line 2 | source |
| 5 | We | name | Slot 1, page line 1; Slot 2, page line 2; Slot 3, page line 19; Slot 4, page line 20; Slot 4, page line 20 | neither |
| 6 | Later | name | Slot 1, page line 1 | neither |
| 7 | Delia | name | Slot 1, page line 1; Slot 3, page line 6; Slot 3, page line 8; Slot 3, page line 9; Slot 3, page line 10; Slot 3, page line 12; Slot 3, page line 12; Slot 3, page line 14; Slot 3, page line 15; Slot 3, page line 16; Slot 3, page line 18; Slot 4, page line 20 | Brief |
| 8 | Before | name | Slot 1, page line 1 | source |
| 9 | Stay | name | Slot 1, page line 1 | Brief |
| 10 | Mule Variations | name+title | Slot 2, page line 2; Slot 2, page line 2 | neither |
| 11 | Hold On, | name+title | Slot 2, page line 2; Slot 2, page line 2; Slot 2, page line 3; Slot 2, page line 3 | Brief |
| 12 | WILLIAM Some | name | Slot 2, page line 2 | neither |
| 13 | If | name | Slot 2, page line 2 | Brief |
| 14 | Some | name | Slot 2, page line 2 | source |
| 15 | Here | name | Slot 2, page line 2 | Brief |
| 16 | Tom Waits | name | Slot 2, page line 2 | neither |
| 17 | Listen | name | Slot 2, page line 2 | neither |
| 18 | PLAY-OUT | name | Slot 2, page line 3 | Brief |
| 19 | WILLIAM He | name | Slot 3, page line 4; Slot 3, page line 16 | neither |
| 20 | Francis It | name | Slot 3, page line 4 | neither |
| 21 | Francis | name+title | Slot 3, page line 5; Slot 3, page line 5; Slot 3, page line 9; Slot 4, page line 20 | Brief + source |
| 22 | DELIA Francis | name | Slot 3, page line 5 | neither |
| 23 | WILLIAM Well | name | Slot 3, page line 6 | neither |
| 24 | Is | name | Slot 3, page line 6 | Brief + source |
| 25 | DELIA He | name | Slot 3, page line 7; Slot 3, page line 17 | neither |
| 26 | He | name | Slot 3, page line 7; Slot 3, page line 9; Slot 3, page line 14; Slot 3, page line 15 | Brief + source |
| 27 | WILLIAM You | name | Slot 3, page line 8; Slot 3, page line 14 | neither |
| 28 | Decades | name | Slot 3, page line 8 | neither |
| 29 | That | name | Slot 3, page line 9; Slot 3, page line 9; Slot 4, page line 20 | source |
| 30 | WILLIAM The | name | Slot 3, page line 10 | neither |
| 31 | According | name | Slot 3, page line 10 | neither |
| 32 | DELIA People | name | Slot 3, page line 11 | neither |
| 33 | William Especially | name | Slot 3, page line 11 | neither |
| 34 | WILLIAM And | name | Slot 3, page line 12 | neither |
| 35 | Always Sunday | name | Slot 3, page line 12 | neither |
| 36 | The | name | Slot 3, page line 12; Slot 4, page line 20; Slot 4, page line 20 | Brief + source |
| 37 | Always | name | Slot 3, page line 12 | source |
| 38 | Old | name | Slot 3, page line 12 | source |
| 39 | DELIA It's | name | Slot 3, page line 13 | neither |
| 40 | Victorian | name | Slot 3, page line 13 | source |
| 41 | New York The | name | Slot 3, page line 13 | neither |
| 42 | Twice Or Francis | name | Slot 3, page line 16 | neither |
| 43 | He's | name | Slot 3, page line 17 | neither |
| 44 | WILLIAM Until | name | Slot 3, page line 18 | neither |
| 45 | Through | name | Slot 3, page line 18 | source |
| 46 | DELIA Which | name | Slot 3, page line 19 | neither |
| 47 | In | name | Slot 3, page line 19 | Brief + source |
| 48 | Passing | name | Slot 3, page line 19 | neither |
| 49 | WILLIAM Tom Waits | name | Slot 4, page line 20 | neither |
| 50 | New York | name | Slot 4, page line 20 | source |
| 51 | She | name | Slot 4, page line 20 | neither |
| 52 | Maybe | name | Slot 4, page line 20; Slot 4, page line 20 | neither |
| 53 | But | name | Slot 4, page line 20 | Brief + source |
| 54 | And | name | Slot 4, page line 20 | Brief + source |
| 55 | Sundays | name | Slot 4, page line 20 | Brief + source |
| 56 | Leave | name | Slot 4, page line 20 | source |
| 57 | See | name | Slot 4, page line 20 | source |
