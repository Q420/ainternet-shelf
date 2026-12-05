# Stage 6 — Extended Acceptance Run (2026-12-04, skeleton only)

Run against the skeleton tree alone (server on 8792). The live
town was watched, never touched. Results are recorded per item
as PASSED / FAILED / UNTESTED with the evidence named.

## Pre-flight findings (before the first send)

- **POOLS_FILE + the line-77 APP_DIR family (stage-3 miss,
  caught here):** the examination's repoint list named
  runtime.py:46–49, but the live runtime also defines
  POOLS_FILE (line 76, absolute live path) and rebinds APP_DIR
  absolutely at line 77, deriving PROFILES_FILE, ROOM_NAMES_FILE,
  APIS_FILE, and CHAINS_DIR from it. The skeleton runtime would
  have read the live pools, profiles, names, bindings, and
  chains. Both lines now resolve through the skeleton-relative
  APP_DIR; a scratch import verified all ten path constants land
  inside the skeleton tree, and a tree-wide grep for absolute
  live paths in code files (backups excluded) returns zero.
  The stage-3 record stands corrected by this entry: its
  repoint list was incomplete, and this run is what caught it.
- **assembly-log.jsonl carried live history** into the skeleton
  at stage 1 (its first line is a live test-chain-B entry). A
  log, not a store; noted, left in place, the run appends below
  it. (Stage 5's boot entry is in it too.)
- Live-tree watch (pre-flight md5): dms.json
  6b6accf1214620e6fb09bf14fcb59f95 · room-state.json
  8bbc700d356e25333880ce644c3e2f66 · board.json
  637d9586f3047fafa790f49864a4307e · api-usage.json
  956fec3c5b45af9ececcb760d8547bd3 · telemetry.jsonl
  f57b1392d45df993e7f08a983f6c151c (1,450,814 bytes).

## The day (in progress)

- **Lean wake — PASSED.** First room ask: assembly-log records
  test-chain-F / ask_room / variant "lean" / 11,286 chars
  (a full assembly in the live town runs ~31–35k).
- **Telemetry UTC contract — PASSED live.** Her rows stamp
  ISO-8601 Z (e.g. 2026-12-05T04:08:41Z), land in the
  skeleton's own telemetry.jsonl, gear shows the village-fast
  switch applied, reasoning_tokens 0.
- **Room conversation — PASSED, with a recorded wrinkle.** Her
  first two room answers came back empty: a capture run showed
  the model composing its whole reply inside a THOUGHT fence,
  which the pipeline files as a pass — the same first-ask
  pattern Ash and Vesper showed in the live town, handled by
  the machinery as designed. After the same plain nudge that
  worked live ("speak outside any fence"), she answered aloud
  in character as the lamplighter. The wrinkle is the model's,
  not the skeleton's; the pipeline's behaviour was correct in
  both cases.
- **Discuss (directed turn) — PASSED, with a form wart.** She
  replied in voice ("I'm Fable, the lamplighter... what's on
  your mind tonight?"). Her reply arrived wrapped in literal
  [POST]...[/POST] ASCII brackets, which the diverters do not
  treat as the ⟦POST⟧ fence — the words landed with the markers
  showing. Model form, not machinery: the path returned her
  reply correctly.
- **Announce — send PROVEN, reaction not landed.** The
  announcement was delivered and her send ran (telemetry), but
  her reaction came back empty — the thought-fence pattern
  again under the announcement framing. A retry with the form
  note carried in the announcement itself follows below.
- **Announce retry — PASSED.** With the form note carried in
  the announcement, she answered aloud: "The bridge lamps get
  new glass tonight. I'll watch for the glow."
- **Office ask — PASSED.** ask_work ran her office chain; her
  task note came back ("Lamps are off. Evening was quiet.
  First night settled."). Two acceptance attempts rode the
  office asks (below).
- **The standing thread — the run's longest lesson, PASSED at
  the end of it.** (1) Her first sitting: she spoke at length
  in the thread's assembly, but her acceptance was written
  "[DM-ACCEPT]" in ASCII brackets — no fence fired, and by
  design nothing was recorded (a proposed thread records
  nothing until acceptance runs). (2) A capture run then
  caught her emitting the PERFECT fence — ⟦DM-ACCEPT⟧,
  character-exact — from a sitting, and the 2026-12-04 20:37
  guard refused it exactly as ruled, queuing its notice
  verbatim in her notices: "thread changes don't happen by
  fence from a sitting anymore — they run from your office,
  when you're at work." The guard, the notice, and the
  queue's later delivery-and-clearing all verified live.
  (3) From her office her first fence carried a name and
  prose inside the brackets (⟦DM-ACCEPT: Remmy | …⟧), which
  the grammar (bare, or a thread number) does not take.
  (4) With the grammar spelled out, her next office reply
  carried the exact fence: thread 1 stands ACTIVE.
  (5) The following sitting recorded both sides (counts
  remmy 1 / test-chain-F 1, messages in order). Her reply
  there arrived wrapped whole in an ASCII "[DM-CLOSE: …]"
  narrative — recorded verbatim, executed nothing.
  Verdicts: the DM machinery — proposal, the sitting gate,
  the work-only lifecycle guard, the office path, activation,
  two-way recording — PASSED at every joint. The fixture
  model's fence dialect (ASCII brackets, decorated fences)
  is the one unreliable element, seen four times in four
  forms; the live town's residents, on stronger lanes, speak
  the grammar natively.
- **Journal — PASSED.** /api/journal wrote her first entry
  (533 bytes, chapter "personal", her own words — the hallway
  lamp, the bridge lamps' new glass, "that small, sure place
  I hold in the night"). Persistence proven at the restart.
- **Shepherd profile fixture defect (mine, caught by the
  run).** Stage 5 wrote Fable's profile at the top level of
  shepherd-profiles.json; the file nests profiles under
  "residents", so the Shepherd did not know her and every
  send before the fix ran at the bare 2,000 base budget,
  unvalidated. Moved under "residents"; advise/validate then
  answered for her (known, budget 10,000, gear fast). The
  day's conversation results stand (they never depended on
  the profile); budget enforcement is proven from the fix
  onward, below.
- **Shepherd parity + refusals — PASSED on all four paths.**
  With a recorded hard_ceiling of 5,000 against the computed
  10,000 budget: ask_private returned held_at_gate naming the
  refusal ("budget 10,000 exceeds fable's recorded hard
  ceiling of 5,000 — the request cannot fit her lane");
  discuss returned an empty reply with the record event
  "Fable couldn't answer · held at the gate: …"; ask_room
  and announce_room returned empty reply sets with the
  fault-isolation event "Fable couldn't answer ·
  RuntimeError: Shepherd refused…". The battery completed in
  ~0.3 s — no model call was made on any path. One preserved
  production behaviour the battery exposed: on ask_private,
  the sender's words are recorded in the thread BEFORE the
  settings check runs (the earlier gate_refusal is the layer
  that records nothing), so her thread holds the test
  question unanswered — production's own semantics, cloned
  faithfully, named here rather than silently kept.
  Ceiling removed; sends executed again immediately
  (telemetry ok, no refusals). Her spoken recovery reply
  arrived as a room post in the record ("The lamps are lit,
  steady and warm…") rather than in the ask's reply field —
  the model's post habit, seen at discuss too.
- **Timeout behaviour (900 s) — UNTESTED as a live event.**
  The four paths pass timeout=900 and the four provider
  timeout env values at 900 (stage 4, code-verified). No send
  on the fixture lane ran long enough to exercise a timeout;
  no refusal or hang occurred to observe. Stated plainly
  rather than inferred.
- **DM single-ownership handoff — PASSED end-to-end.** The
  skeleton's serve.py record_dm_talk POSTed a two-message
  talk (Fable ↔ "Pell", at the Bridge) to the skeleton
  server's /api/dm-talk; thread 2 stands in the skeleton's
  dms.json, ACTIVE, reason "Met in the town -- talked at The
  Bridge", both messages present — written by the server,
  the store's sole owner. An in-walk resident-to-resident
  talk remains UNTESTED: the fixture town has one resident,
  and the engine only records talks with a resident peer.
- **Town walk — PASSED, after two fixture corrections.** The
  first attempt stopped on the walkers map (serve.py builds
  its people from every walker's core; the skeleton holds
  one core) — WALKERS trimmed to the fixture resident, in the
  original entry shape, with the reason on the block. (The
  trim's first edit broke the dict and was repaired in the
  same sitting; the file compiles and the live tree was
  never involved.) The second attempt walked ten steps and
  stopped at the end for a missing town/walks directory —
  created, with town/walk-logs. The third completed: ten
  steps in the Grove Tavern, transcript saved
  (town/walks/2026-12-04-2143-test-chain-F-grove-tavern-
  walk.md), Fable narrating in voice throughout. NPC talk
  did not arise in ten tavern steps; walk-time talk is
  covered by the handoff proof above, not by this walk.
- **Distillery — EXECUTED CLEAN; an increment UNTESTED.**
  The pass ran against the skeleton's own stores and
  reported "nothing pending (watermark 0, record at 18)" —
  coherent: nothing has yet fallen out of the room's
  last-30 viewer. A draft-compare-append increment needs a
  longer record and a drafter chain the fixture does not
  seat.
- **Restart / recovery — PASSED.** The skeleton server was
  stopped (verified PID and cwd) and rebooted: the room
  record restored whole (19 messages, the reboot's restore
  event appended), thread 1 ACTIVE with its 3 messages,
  thread 2 ACTIVE with its 2, the guard notice consumed
  (delivered and cleared, as designed), her journal intact
  at 533 bytes. The live server answered on 8791
  throughout, untouched.
- **Isolation — PASSED, stated precisely.** Live room-state
  and board hashes are byte-identical to pre-flight. Live
  dms.json, api-usage.json, and telemetry.jsonl changed
  during the run — with the live town's OWN traffic (its
  keeper walks its residents every few minutes; telemetry
  grew ~157 KB in the window), not the skeleton's: the live
  dms holds zero Fable content, and the live telemetry's
  "test-chain-F" rows are dated 2026-12-01/02 — chain letter
  F had a previous, retired occupant (a Cloudflare Gemma
  seat) in the live town's own history. The channels by
  which a skeleton write could have crossed were closed and
  verified: zero absolute live paths in skeleton code, every
  runtime path constant import-verified inside the skeleton
  tree, the skeleton's own stores carrying the run's writes
  (54 telemetry rows), port 8792 only.

## Stage 6 verdict

The skeleton held a fresh resident's full day: lean wake,
room, discuss, announce, office, an activated standing
thread with two-way record, a journal in her own hand, a
town walk, and a restart — with the Shepherd enforcing on
every path and both stage-3 contracts (UTC telemetry,
single-owner dms.json) proven live. Untested, honestly:
the 900 s timeout as an event, an in-walk resident talk,
and a distillery increment — each for a stated fixture
reason, none for a machinery failure. The run's defects
were fixture defects (a misplaced profile, a fourteen-name
walkers map, two missing store directories, the runtime
path family the examination's list had missed) — every one
caught by running the thing, which is what an acceptance
run is for. The fixture model's fence dialect is the only
soft spot, and it is the model's, not the skeleton's.
