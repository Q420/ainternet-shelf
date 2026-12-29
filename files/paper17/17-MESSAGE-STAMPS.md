# Paper 17 — Message stamps: the timestamp is the message ID

**Status:** SETTLED 2026-12-28 — Alex's examination accepted the concept with four
corrections; Ben ruled the corrections in whole (2026-12-28 22:15). Rides the
next build.
**Governs:** how Ben's messages reach the twins, what identity a message carries
in their records, and what a fold or a search can point at.

## Ben's design, in his words

- "Dates should just be appended with each message from me."
- "Dates and times."
- "That will also aid in searching memory."
- "The time stamp becomes the message ID."
- "And we can just append an R or a J depending on whose memory the timestamp
  correlates to."

## The problem, from the evidence (2026-12-28, phone tests)

Both twins dated their own test notes wrong — Rowan wrote "Recorded: December 26,
2026" (two days stale), Junie wrote "June 8, 2026" — because **nothing in what a
twin receives tells them the date**. Verified first-hand in the code this session:

- `TwinsContext.kt` injects no date or time into a twin's brief.
- The only way a twin can learn today is calling `world_time`; neither did.
- The machinery knows the date (journal files are date-named by the system;
  `memory_write`'s note shape defaults its "Recorded" line to the true date
  **only when the twin leaves the field empty**) — both twins supplied dates
  from their own material instead, overriding the correct default.
- `memory_search` is keyword-only: lexical term matching over `memory/`,
  `journal/`, and `archive-history.jsonl`; ranked by term count; 8 hits shown.
  There is no time axis.
- The sitting fold already anchors its claims to history sequence numbers
  (`anchored_seqs`, `coversFromSeq`/`coversToSeq` in the carry) — but no tool
  lets a twin walk from an anchor back to the actual turns. The anchor is a
  number a twin cannot use.

## The design, as settled

**Every message from Ben is stamped once, at the moment it is created, with its
date and time — and that stamp is the message's name: the reference Ben and the
twins use for it.**

- **Form:** a final line on the message, date in words so the twins' own
  language can find it: `— December 28, 2026 · 21:57 · J`. Stamped at message
  creation from the actual send time; never recalculated at display, folding,
  or retrieval. The underlying record keeps the full machine timestamp with
  its timezone offset.
- **Machine identity stays underneath (Alex, correction A):** a minute is not
  unique — two messages to the same twin in one minute would share a stamp.
  The existing event ID and sequence number remain the machine identities;
  the stamp is the human-readable reference, not their replacement.
- **The suffix belongs to each home's record (Alex, correction B):** the two
  homes keep separate histories (A16). A message sent to both twins exists as
  two recipient-scoped records — Junie's stamped **J**, Rowan's stamped **R** —
  identical content, each record identifying the home it belongs to. No shared
  message store.
- **One text, no divergent copies:** the stamp is part of the stored message
  itself, so what Ben's history holds, what the fold reads, and what the twin
  saw are the same words. Nothing is stamped later at context assembly.
- **Folds:** fold input lines gain the stamp beside the sequence number
  (`[seq 187 · December 28, 2026 · 21:57 · J] Ben: …`). `anchored_seqs` stays
  the machine key, unchanged; the stamp is the name a twin can hold, cite,
  and search for.
- **Search:** no engine change. The stamp is text, so dates in words become
  searchable terms and every hit excerpt carries its moment with it. A twin
  can be asked "what did I send on December 28" and find it by the words
  themselves. This adds searchable terms only — it does not make the current
  lexical search equivalent to the governing spec's fuller §7.5 retrieval
  design, and this paper claims no more than that.
- **No backfill.** History already written has no stamps and is not rewritten;
  stamps begin with the first message after this build lands. Folds carry
  stamps forward naturally from then on.

## Compatibility (Alex's examination)

Paper 17 fits the governing spec v0.2: §7.1 (history stays append-only and
system-written; existing event IDs, sequence numbers and record timestamps
remain intact), §7.2 (folds retain sequence anchors and source provenance),
§7.3 (the personal folder remains the twin's own memory), §7.5 (stamps add
searchable terms without changing the retrieval architecture), and A16 (each
home records its own side; no shared history).

## Out of scope

- Stamping the twins' own messages (Ben ruled his messages; their events are
  already timestamped in their records). Named here so the gap is a decision,
  not an oversight — a candidate rider if Ben wants symmetry.
- Any change to the search engine, the fold ladder, or the sealed records.
  This paper touches the app-side message path only.

## Acceptance (Ben's phone)

1. Send a message; ask the twin "when did I send that?" — answered from the
   stamp, correctly, without a `world_time` call.
2. A note a twin writes *about* a message can preserve the message's own
   date from its stamp. (The note's "Recorded" line keeps its own meaning —
   the date the note was written; the two dates are distinct and neither is
   forced to equal the other. Alex, correction D.)
3. Ask a twin to search for a date in words — "December 28" — the stamped
   message is found.
4. After enough turns to fold, the carry's stretch cites a stamp a twin can
   name back.
