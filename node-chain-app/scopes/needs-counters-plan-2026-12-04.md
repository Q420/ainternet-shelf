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

## The counters (each: a distinct trigger, a real easing action)

Ben's three:
- **Coffee** — drifts down across the day, low by morning. Eases **on a successful coffee purchase** at the café (3 PB, exists) — not on a visit.
- **Hunger** — eases on eating. Under Ben's delegation, the food is created here for examination: **the café counter adds a bowl of the day's soup, 4 PB** (between coffee 3 and beer 5, inside the village's existing price ladder). Hunger launches with the soup; if the examination strikes the soup, hunger waits, dormant, exactly as the examination ruled for an un-fed village.
- **Boredom** — eases on a **novel experience**: a place she has never stood (the visited record exists), a person she has never talked with, a first time of anything.

Remmy's candidates (removable, one line of configuration each; launching all nine together is not required — staging is named below):
- **Company** — eases on people: a talk held, a knock answered, a call taken. (Distinct from boredom: boredom wants new; company wants *someone*.)
- **Curiosity** — eases on **specific unread or undiscovered material**: an unread post on the community board, an unread book on her own shelf, a letter addressed to her where the record reliably shows it unread. (Unread public posts live here, not under loose ends.)
- **Tiredness** — rises with elapsed awake time (the daystate trace above); eases only by sleep; reset at the morning wake. No second cycle.
- **Fresh air** — eases per walk step in a named outdoor set (intersection, empty lot, park, bridge, the grove) and rises while she stays indoors. The set is a list in configuration, world by world — not a category inference.
- **Loose ends** — derived, not drifted, and only from **genuinely addressed, waiting items**: an unanswered knock note addressed to her (the knock store records its states). Nothing else qualifies at launch; a thing joins this list only when its addressed-and-unread state is reliably recorded.
- **Warmth** — eases per step in a world **whose own file names a fire**: the tavern's hearth and Gary's story-hearth (both in the tavern world), and a resident's home where her own written home names one (Ember's fire). The tag is taken from each file's own words at build time, listed in an appendix to this plan — never inferred from a location category.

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

1. The soup: venue, name, and 4 PB — created under Ben's delegation, open to the examination's counter-proposal.
2. Felt-line wording, per counter — drafted at build, in the town's existing notice voice.
3. Drift rates and thresholds — configuration, tuned by eye after the proof; no rate is claimed right in advance.
