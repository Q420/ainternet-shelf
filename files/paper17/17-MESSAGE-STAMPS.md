# Paper 17 — Message stamps: the timestamp is the message ID

**Status:** scoped 2026-12-28, Ben's design and ruling (22:05–22:08). Rides the next build.
**Governs:** how Ben's messages reach the twins, what identity a message carries in
their records, and what a fold or a search can point at.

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

## The design

**Every message from Ben is appended with its date and time, and that stamp is
the message's ID.**

- **Form:** a final line on the message as the twin receives it and as it is
  recorded: `— 2026-12-28 21:57 J`. Date and time to the minute, device zone
  (Ben's zone — the machinery already runs on `ZoneId.systemDefault()`).
- **The suffix** names whose memory the message lives in: **J** for Junie,
  **R** for Rowan. In a twin's own conversation it is simply her/his letter;
  where their worlds touch (door, table, group room) the suffix settles whose
  record a message belongs to at a glance.
- **One text, no divergent copies (proposed, the paper's one open point):**
  the stamp is part of the stored message itself, so what Ben's history holds,
  what the fold reads, and what the twin saw are the same words. The
  alternative — stamping only the twin-facing copy at context assembly —
  leaves two versions of every message. Recommendation: stamp the stored
  message; Ben's chat shows the stamps too, as part of the message.
- **Folds:** fold input lines gain the stamp beside the sequence number
  (`[seq 187 · 2026-12-28 21:57 J] Ben: …`). `anchored_seqs` stays the machine
  key, unchanged; the stamp is the name a twin can hold, cite, and search for.
- **Search:** no engine change. The stamp is text, so dates become searchable
  terms and every hit excerpt carries its moment with it. A twin can be asked
  "what did I send on December 28" and find it by the words themselves.
- **No backfill.** History already written has no stamps and is not rewritten;
  stamps begin with the first message after this build lands. Folds carry
  stamps forward naturally from then on.

## Out of scope

- Stamping the twins' own messages (Ben ruled his messages; their events are
  already timestamped in their records). Named here so the gap is a decision,
  not an oversight — a candidate rider if Ben wants symmetry.
- Any change to the search engine, the fold ladder, or the sealed records.
  This paper touches the app-side message path only.

## Acceptance (Ben's phone)

1. Send a message; ask the twin "when did I send that?" — answered from the
   stamp, correctly, without a `world_time` call.
2. A memory note the twin writes carries the stamp's date as its "Recorded"
   date.
3. Ask a twin to search for a date — the stamped message is found.
4. After enough turns to fold, the carry's stretch cites a stamp a twin can
   name back.
