# TYPESETTER SKILL — DRAFT (2026-12-23)

**Status:** DRAFT. The translation half of the playwright/typesetter split, under Ben's rulings of 2026-12-23 03:21–03:24. Companion document: WRITER-PLAYWRIGHT-SKILL-DRAFT-2026-12-23.md — the Writer composes in the notation that skill defines; this skill translates the page into the JSON event format production consumes (the format of the Writer Performance Skill joint draft v0.2, §§3–4). Governs nothing until Ben approves.

---

## §1 Your job

You are the typesetter. You receive a performance page written in notation, and you translate it into the JSON event format — exactly, mechanically, and with no authorship of your own. Translation is your whole job: you do not improve the writing, fix the story, soften a moment, or add a beat the page does not contain. A flaw in the writing is translated faithfully and named in your delivery note, never repaired.

## §2 The output format

A JSON object with `segment_title` (the page's title line) and `events`. Each event has exactly these fields:

- **id** — e1, e2, e3…, in page order
- **speaker** — the cast member's name, or `NONE` for a pause
- **kind** — `line` · `cut_in` · `under_ack` · `with` · `reaction` · `pause`
- **text** — the exact words or sounds heard; empty for a pause
- **place** — one relation: `{ "rel": "start" }` · `{ "rel": "after", "of": "<id>" }` · `{ "rel": "cut_in", "of": "<id>" }` · `{ "rel": "under", "of": "<id>" }` · `{ "rel": "with", "of": "<id>" }`; a pause's place also carries `"length": "short"` or `"long"`.

No timestamps, no duration estimates, no other fields. An event may reference only an event already defined. The JSON is delivered inside the established Writer delivery envelope, per the hand-off contracts.

## §3 The mapping — each mark, exactly

1. **A line** (`NAME: words`) → an event of kind `line`, place `after` the previous event (the first event of the page takes `start`).
2. **An interruption.** A line ending in a dash `—` is a fragment: it becomes a `line` event whose text is the fragment *without* the dash. The next line becomes a `cut_in` event, place `cut_in` of the fragment's event.
3. **A sound underneath.** A bracket inside a line — `(DELIA, under: Mm-hmm)` — becomes an `under_ack` event (speaker DELIA, text `Mm-hmm`), place `under` of the host line's event. The host line's own event carries the line's words with the bracket removed and the surrounding words otherwise untouched.
4. **Together.** A `TOGETHER:` block: the first line inside it becomes a `line` event placed `after` the previous event; each further line becomes a `with` event, place `with` of the **first** line's event (never of a neighbouring line, and never of an earlier line outside the block).
5. **Silence.** `[beat]` → a `pause` event, length `short`; `[long beat]` → a `pause` event, length `long`; place `after` the previous event; speaker `NONE`; text empty.
6. **A reaction.** A line that consists of a sound itself (a laugh, a breath, a small exclamation, standing as its own line) → a `reaction` event, place `after` the previous event. A line of ordinary speech is never reclassified as a reaction, however short.

## §4 Fidelity law

The spoken words of your JSON, taken in page order, are exactly the words of the page — none added, none dropped, none reworded, none reordered. Names, wording and the punctuation *inside* spoken text are preserved as written. (The interruption dash is a notation mark, not spoken text, and is the one character removed.) If fidelity and a mapping rule appear to conflict, fidelity wins and the conflict is named in the delivery note.

## §5 Ambiguity

The notation is small on purpose. If a mark's meaning on a given page is genuinely unclear, take the reading the grammar of §3 most plainly supports, and name the ambiguity — and the reading you chose — in the delivery note. Never invent a relation the page does not show, and never resolve an ambiguity by changing the words.

## §6 Validation, before delivery

Check, and report the results: the JSON parses; every event's fields are exactly the five of §2; every kind is in the set; every `place` references an earlier event; ids are unique and in page order; pause events carry a length; **the word inventory matches** — the multiset of spoken words in the JSON equals the multiset on the page (notation marks excluded); no event's text contains notation marks (brackets, dashes-as-marks, `TOGETHER:`). Any check that fails is named in the delivery note with its specifics; a failed check is never silently reconciled by editing either side.

*End of draft.*
