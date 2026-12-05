# Candidate 10 — telemetry's mixed timestamp bases (2026-12-04)

Findings only; the authoritative-clock decision is the examination's
to shape and Ben's to rule. Line numbers from the live tree,
2026-12-04; companion extracts shelved beside this document.

## The store and its writer

telemetry.jsonl (3,757 rows, 2026-12-01 → now) has ONE writer:
runtime.py `_record_telemetry` (node-chain-test/runtime.py:473),
appending at :497, stamping every row
`"ts": time.strftime("%Y-%m-%d %H:%M:%S")` (:485) — process-local
time, no timezone marker, one naive format for every row
(c10-03-writer-and-reader.txt).

## The mixture, proven from the file itself

The rows do not share a base. 962 of 3,757 rows are stamped roughly
seven hours ahead of house-local time (America/Dawson_Creek,
UTC−7 year-round). The split runs by process family, visible live
at the moment of extraction (2026-12-04 20:45 MST):

- Sitting traffic (kinds private / chat / work / office, written
  from the room server's process family): stamped house-local —
  e.g. Ember's proof-ask rows at 20:36:37 MST, matching the wall
  clock minute they happened.
- Walk traffic (kinds walk / talk / npc, written from the walk
  engine's process family — keeper / serve.py): stamped UTC —
  the file's last rows read 2026-12-05 03:45 while the house clock
  reads 2026-12-04 20:45.

Same format string, same writer function; the writing process's
own local clock differs, and nothing in the row says which base it
carries. Adjacent rows in the file jump ±7 hours (samples in the
extraction notes: rows 105–121, 2026-12-01/02, interleave the two
bases repeatedly).

## Who reads the stamps, and what they assume

- runtime.py's cap gate (:163–180) parses each row's ts as
  house-local, converts to UTC, and counts sends inside the
  provider's UTC day. A UTC-stamped row is shifted a second time
  (+7h): walk sends can be counted into the wrong UTC day.
- shepherd.py computes its day from `datetime.utcnow()`
  (:227, :277, :370) and applies the same local→UTC conversion to
  telemetry rows at :378 (c10-04-shepherd-day.txt) — the same
  assumption, the same double-shift for walk rows.
- usage.py builds its day picture from telemetry; morning.py reads
  spend from telemetry against a 00:00 UTC boundary
  (c10-05-day-boundaries.txt); pricing.py reports first/last
  sample stamps from the same mixed file.

## Implications, stated as mechanics

- Any "today" count drawn from telemetry mixes two days' edges:
  for seven hours of every day, the two bases disagree about which
  day a walk send belongs to.
- Ordering by ts is not chronological across the mixture — a walk
  row can sort seven hours after a sitting row that actually
  followed it.
- Nothing in a row records its base, so the mixture cannot be
  repaired retroactively by inspection of the file alone; the
  kind/process split is the only marker, and it is circumstantial.
- The residents' own records (dms.json, room, journals) stamp
  through server.py's `_dm_now()` / strftime in the server's
  process — house-local — so cross-referencing a walk event in
  telemetry against the thread it landed in carries the same 7h
  ambiguity.

## What this evidence does not settle

Which clock the skeleton should treat as authoritative, and what
happens to the existing 3,757 rows. Both belong to the examination.
