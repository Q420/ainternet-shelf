# Candidate 9 — dms.json: the two-writer evidence (2026-12-04)

Findings only. No fix is proposed in this document; that is Vane's
examination to shape and Ben's to rule. All line numbers are from the
live tree on 2026-12-04, extracted into the companion files shelved
beside this one.

## Who touches dms.json

Writers (live code, backups excluded — full grep in
c9-04-all-dms-json-touchers.txt):

1. **server.py** — the room server. Owns the store in memory:
   `DMS = _dm_load()` runs once at module boot (server.py 2402;
   bodies in c9-01-server-load-persist.txt). `_dm_persist()` (2405)
   writes the ENTIRE in-memory dict back:
   `DM_FILE.write_text(json.dumps(DMS))`. Seventeen persist call
   sites (c9-02-persist-callsites.txt) — every DM mutation, notice,
   and ticker event persists the whole file from memory.
2. **serve.py `record_dm_talk`** (town/divider/serve.py, block in
   c9-03-servepy-dms-block.txt) — the walk engine. An independent
   read-modify-write: reads dms.json fresh from disk, finds the
   pair's thread (or creates one in server.py's factory shape),
   extends its messages and counts, writes the whole file back.
   This is how town talk — in person, knock, phone — lands in
   threads (Ben's ruling, 2026-12-03).

Readers, not writers: wake_summary.py:87 (loads the file for the
wake's direct-thread source) and reset-room.py:87–88 (copies the
file into a reset snapshot; never writes the live file).

## Ownership boundary

There isn't one. Both writers treat the whole file as theirs. No
lock file exists for dms.json (walk-state.json has one; dms.json
does not), no writer re-reads before persisting, and neither merges:
server.py persists its in-memory copy, serve.py persists its
freshly-read copy. **Whichever writes last wins the whole file.**

## Concurrency implications (stated as mechanics)

- server.py's in-memory copy is loaded at boot and never refreshed.
  Any talk serve.py lands after boot is invisible to server.py —
  and is erased from the file the next time server.py persists
  anything (a notice queued by a divert is enough).
- Symmetrically, any server.py mutation between serve.py's read
  and its write is erased by serve.py's write.
- The overlap is routine, not exotic: the keeper relaunches walks
  every ~180 s, talks land in threads from those walks, and
  sittings in the same span queue notices that persist.
- The standing reconciliation is the restart: restart-room.py
  restarts the server, which reloads DMS from disk — picking up
  serve.py's writes and dropping nothing it wrote itself only
  because it wrote them to disk as it went. Between restarts, the
  two copies diverge silently; nothing logs the divergence.

## Persistence implications

- Single JSON file, 210,608 bytes at 2026-12-04 20:36 MST; every
  write is a whole-file replacement (no journal, no append, no
  per-thread files).
- `_dm_load` fails soft to an EMPTY store on a parse error
  (`{"threads": [], "ticker": []}`) — a truncated write read at
  boot would present as a town with no threads at all. Recovery
  copies exist: restart/reset snapshots (reset-room.py copies
  dms.json into its snapshot) and dms.json.bak-20261202-0343.
- serve.py's own guards are real: a frozen thread is never touched
  by town talk (the talk stands in the walk transcript alone), a
  closed thread is never written, and an unparseable file makes
  record_dm_talk return silently — the talk is lost to the thread
  record without a trace in either store.

## What this evidence does not settle

How often a talk has actually been lost this way (no divergence
logging exists to count from), and what the skeleton should do
about it. Both belong to the examination, not to this document.
