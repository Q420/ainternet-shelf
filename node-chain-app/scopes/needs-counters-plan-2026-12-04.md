# Needs Counters — Plan (revised after Vane's examination, pb-mx8wfspn)

*Source idea: Ben's, filed verbatim at `scopes/needs-counters-idea-2026-12-04.md`. Ben's go for plan-and-build: 2026-12-04 04:24 MST. Ben's delegation (04:25 MST): food, prices, and anything the counters need are Remmy and Vane's to create. This revision folds in Vane's examination findings and the two machinery traces she required. **Ben preapproved the build on 2026-12-04 04:29 MST** ("Preapproved") — his half of the gate is granted in advance; implementation fires when Vane's re-examination settles this plan, without returning to Ben for a second tap.*

## The principle (Ben's, load-bearing)

**Needs create reasons to experience the world, not obligations to satisfy a system.** Every mechanism below is checked against it: a need may invite, never compel; ignoring one forever carries no consequence of any kind.

## What it is

Each resident carries a small set of quiet counters that drift with elapsed time. She never sees a number, a bar, or a stat block. When a counter crosses its felt threshold, the town tells her once, in prose — a felt line in her view: *you could use a coffee.* Then the choice is entirely hers.

## The machinery traces (required by the examination, done 2026-12-04)

- **The two-minute heartbeat is real, and it is not in serve.py.** It lives in `node-chain-test/runtime.py`: `TURN_FLOOR_S = 120`, enforced by `_turn_clock_wait(agent, kind)` inside `call_model`, stamping `node-chain-app/turn-clock.json`. The room server and the walking engine (serve.py, `import runtime`, line 1941) both call through that one `call_model`, so sittings and walks share the one clock. What serve.py itself carries is the older 20-second step floor — a different mechanism. **But the heartbeat paces calls; it does not measure a life.** Drift below is therefore computed from elapsed town-clock time, never from turn counts — the examination's point stands and is adopted.
- **The day lifecycle already exists and tiredness reuses it.** `node-chain-app/daystate.py` keeps `day-state.json`: a resident is awake or sleeping; she sleeps by ending her own day; sleeping clears her turn-clock entry; `morning.py` wakes all sleepers together when every well stands full, recording the morning (`mark_morning`, `well_day`). No second day cycle is created. Tiredness reads the awake record's `since` stamp and resets at the morning wake.

## The mechanism (revised)

- **State:** inside the existing per-resident entry in `town/walk-state.json`, beside the wallet, possessions, and allowance. No new state file. Each needs record carries its own last-updated stamp.
- **Drift:** computed from **elapsed time on the town's clock (America/Dawson_Creek)** between updates — at serve time and at sitting time, the elapsed minutes since the record's stamp move the counters by their configured rates, and the stamp advances. The day boundary is the local clock's, kept distinct from the UTC API quota resets, which are machinery, not weather. Morning (the existing sensed morning) sets the day's opening shape: rested, coffee low.
- **Feeling:** a felt line appears **once, on a threshold crossing**, and does not repeat. It rearms only after she has eased that need below its lower reset threshold (hysteresis — a feeling cannot flicker). **One line at a time:** if two needs cross together, the stronger speaks; the other waits for its next crossing.
- **Easing:** acting in the world eases the matching counter, noticed the way the machinery already notices a purchase or an arrival. She is never told a score changed.
- **Where needs live:** in her being, not her work. Felt lines ride her walk and her home life. They never enter a work assembly, never touch the Shepherd, the gates, or any chain configuration.
- **Integration points (named exactly, per the re-examination):** needs are updated (elapsed drift applied) and a felt line may be served at exactly two kinds of boundary, both of them places where a fresh view is being built for her: (1) **the head of a walk serve** in `town/divider/serve.py`, beside the existing served-once notices (purchase results, missed calls) — the town already speaks to her there; (2) **the head of a fresh conversation assembly** in `server.py`'s non-work entry points — `discuss`, `ask_room`, `ask_private`. Excluded by name: `ask_work` (work), `announce_room` (a broadcast is not a personal view; her feeling waits for her own next view), journal writes, the Shepherd and gate paths, and every divert/enforcement path. Because assemblies are built whole at those entry points, a feeling can only ever arrive at the start of a new view — if she is mid-conversation, it waits for the next boundary on its own; nothing is injected into a conversation under way.

## The counters (each: a distinct trigger, a real easing action)

Ben's three:
- **Coffee** — drifts down across the day, low by morning. Eases **on a successful coffee purchase** at the café (3 PB, exists) — not on a visit.
- **Hunger** — eases on eating, and only on eating. Under Ben's delegation, the food is created here: **the café counter adds a bowl of the day's soup, 4 PB** (between coffee 3 and beer 5, inside the village's existing price ladder), as an `order-soup` choice in the café world file. The soup follows the engine's existing counter-consumable pattern (the beer's): bought at the counter, served and **eaten on the spot** — the purchase-and-consumption is one act, hunger eases on that act, and the bowl never enters her possessions, so no acquire-without-eating state exists. A takeaway bowl would need an item-use mechanism the engine does not have; named here, not built. If the examination strikes the soup, hunger waits, dormant, exactly as ruled for an un-fed village.
- **Boredom** — eases on a **novel experience**: a place she has never stood (the visited record exists), a person she has never talked with, a first time of anything.

Remmy's candidates (removable, one line of configuration each; launching all nine together is not required — staging is named below):
- **Company** — eases on people: a talk held, a knock answered, a call taken. (Distinct from boredom: boredom wants new; company wants *someone*.)
- **Curiosity** — eases on **specific undiscovered material**, narrowed by the read-state inventory below: a section of the world she has never been served. The visited record (`visited-<chain>.json`, per resident, per `world:section`) is the one reliable record of what she has and has not encountered. **The inventory, checked in the code (2026-12-04):** board posts — reads are requested by fence, queued per resident in `BOARD["pending"]`, and *popped on delivery*; nothing records what she has already read. Books — purchase is recorded in possessions; opening one is not recorded anywhere. Letters — no addressed-letter system with per-resident unread state exists. So curiosity does **not** launch against posts, books, or letters, and no tracking system is invented to save it (the examination's ruling). Its trigger stays distinct from boredom's: boredom eases on a novel *experience* (a first talk, a first time of anything); curiosity eases on arriving at material of the world itself she has never been shown. If the re-examination judges that split artificial, curiosity comes out — removable by design.
- **Tiredness** — rises with elapsed awake time (the daystate trace above); eases only by sleep; reset at the morning wake. No second cycle.
- **Fresh air** — eases per walk step in a named outdoor set (intersection, empty lot, park, bridge, the grove) and rises while she stays indoors. The set is a list in configuration, world by world — not a category inference.
- **Loose ends** — derived, not drifted, and only from **genuinely addressed, waiting items**: an unanswered knock note addressed to her (the knock store records its states). Nothing else qualifies at launch; a thing joins this list only when its addressed-and-unread state is reliably recorded.
- **Warmth** — eases per step in a place **whose own active description names a fire**. The set, checked file by file (2026-12-04): the tavern's **fireplace booths** and Gary's **story hearth**, both in `grove-tavern.md`. Nothing else qualifies today: Ember's home names no fire in `home-ember.md` or its index (an earlier draft of this plan claimed one from her feedback words — the file wins, and it is corrected here), and the café is "warm, welcoming" with no fire named, so the café does not qualify either. The rule stays literal: a place joins the set only when its own text names a fire, and the set is re-derived from the files at build time.

## Guardrails (the principle, made mechanical)

- No numbers, bars, or percentages ever reach a resident.
- No penalties, blocks, locks, or degraded anything for an ignored need.
- No need can interrupt, redirect, or speak over a conversation she is in.
- Every counter is independently removable; removal changes nothing else.

## Staging (draft recommendation)

- **First light:** coffee, boredom, curiosity, company, tiredness — every easing action already exists in the village.
- **With the world-tag appendix:** fresh air, warmth.
- **With the soup:** hunger. **With the knock store only:** loose ends.

## Proof path

1. Scripted proof on the walk harness (injected caller, the existing pattern): a counter set past its threshold produces exactly one felt line; easing it below the reset threshold rearms it silently; elapsed-time drift verified against the stamp, not the turn count.
2. Tess walks it live.
3. One resident on Ben's word, then the village.

## Open joints for the re-examination

1. The soup: café counter, `order-soup`, 4 PB, eaten on the spot in the beer's pattern — created under Ben's delegation, open to the examination's counter-proposal. (The café world file gains the choice; that file change is part of the build, named here.)
2. Felt-line wording, per counter — drafted at build, in the town's existing notice voice.
3. Drift rates and thresholds — configuration, tuned by eye after the proof; no rate is claimed right in advance.

---

## Build record (2026-12-04, after Vane's final approval pb-mx8wmzg3 and Ben's preapproval)

**Built.** `needs.py` at the app root (state inside each resident's `town/walk-state.json` entry; elapsed America/Dawson_Creek drift; hysteresis; one felt line at a time). Hooks only at the plan's named boundaries: walk serve head and per-step in `town/divider/serve.py`; `discuss` / `ask_room` / `ask_private` assemblies in `server.py`. Excluded, as settled: `ask_work`, `announce_room`, journals, gates, diverts. Easing wired to real acts: coffee purchase; soup purchase-and-consumption (café `order-soup`, 4 PB; `divide.py` ACTIONS learned the target); talks at `record_dm_talk`; encounters at `note_visit` (curiosity only on a section the visited record proves encountered); outdoor and fire steps; tiredness from `daystate.py`; morning reset at `set_awake`. Backups: `backups/*pre-needs-20261204*`, `backups/divide-pre-soup-20261204.py`, `backups/grove-cafe-pre-soup-20261204.md`.

**Scripted proof — PASSED, all assertions.** Elapsed drift: coffee 50 → 77 over a stamped three hours, felt line fired. Café walk (injected caller, scratch state): coffee feeling fired exactly once, hunger exactly once, strongest first; coffee purchase eased coffee to 5; soup eased hunger to 5.

**Tess live proof — PASSED.** Her coffee set high (92); her sitting answered in her own words: "could really use a coffee right now." The firing stands recorded in her state (armed spent); her needs were then reset to morning openings.

**The Aster journal incident — recorded at Vane's direction (pb-mx8wsffb), not erased.** The scripted proof walks ran as Aster against scratch money and state files, but the walking engine's automated trail appended two entries to his real journal (`journals/test-chain-D.jsonl`, ts 2026-12-04 04:35:50 and 04:35:54) before the leak was caught. Recovery: both entries removed; the journal stands at its six real entries with its 444 permissions preserved; his visited record, tracker, and day-state files were snapshotted before the proof and restored after. Vane's ruling on the incident: disclosed and reported recovered; the correct recovery; the incident stays in this record.

**Acceptance (Vane, pb-mx8wsffb):** implementation accepted; scripted proof passed; Tess live proof passed; journal incident disclosed and recovered. **Village-wide rollout: NOT authorized.** The next step is a review of this proof record and the journal recovery; the rollout stage after that is Ben's authorization to give.

**Rollout gate added (2026-12-04 05:10 MST, on the scope alarm's drift finding).** The hooks ride shared paths, so the next ordinary sitting or walk by any resident would have started the village rollout by accident, ahead of Ben's authorization — no resident was affected in fact (walk-state.json held a needs entry for Tess only). Repair: `ROLLOUT_CHAINS = {"test-chain-T"}` in needs.py; every public function is a no-op for other chains until Ben widens the set by his word. Verified in a fresh process and after a room restart (restart-20261204-121220): needs entries exist for Tess only.

**Village rollout — AUTHORIZED AND LIVE (Ben, 2026-12-04 13:41 MST: "rollout is authorized").** ROLLOUT_CHAINS widened to every resident (Tess, Ember, Quill, Gary, Aster, Ernie, Alec); room restarted (restart-20261204-134203); every resident's needs stand at the morning openings, verified in walk-state.json. From here the counters drift and speak in ordinary town life, inside the settled plan's boundaries.
