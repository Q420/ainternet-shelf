# Needs Counters — Plan (draft for Vane's examination)

*Source idea: Ben's, filed verbatim at `scopes/needs-counters-idea-2026-12-04.md` (his three counters plus Remmy's six candidates, added at his invitation). Ben's go for plan-and-build: 2026-12-04 04:24 MST — "Alright, you and Vane, get to it." This plan is the draft; the build waits on Vane's examination and Ben's go on the settled plan.*

## The principle (Ben's, load-bearing)

**Needs create reasons to experience the world, not obligations to satisfy a system.** Every mechanism below is checked against it: a need may invite, never compel; ignoring one forever carries no consequence of any kind.

## What it is

Each resident carries a small set of quiet counters that drift as her day passes. She never sees a number, a bar, or a stat block. When a counter crosses a felt threshold, the town tells her in prose, the way it already tells her about a missed call or her wallet — a felt line in her view: *you could use a coffee.* Then the choice is entirely hers.

## The counters

Ben's three:
- **Coffee** — low by morning (his example: she wakes, notices, decides). Eased at the café counter (coffee, 3 PB, already exists).
- **Hunger** — eased by eating. The village has no food yet — the café sells coffee and books, the tavern sells beer. **Food, its home, and its prices are Remmy and Vane's to create** (Ben's delegation, 2026-12-04 04:25 MST: "You guys can create all the food and prices and anything that you need to go with the counters.") — to be settled inside this plan's examination, in keeping with the village's existing prices (coffee 3 PB, beer 5 PB, books 6/8/10 PB).
- **Boredom** — eased by anything new: a place she hasn't stood, a person she hasn't talked to, a post she hasn't read.

Remmy's candidates (Ben: "we can always take them away" — the engine is built counter-agnostic, so removing one is deleting its line, not surgery):
- **Company** — eased by people specifically: a talk, an answered knock, a call.
- **Curiosity** — eased by the unread and unseen: her own bookshelf, unread board posts, an unvisited place (the visited record already exists).
- **Tiredness** — rises across the day, eased only by sleep. The felt side of the existing day cycle (sleep by her own word; sensed morning).
- **Fresh air** — eased by steps outdoors: the park, the bridge, the long way home.
- **Loose ends** — *derived, not drifted:* computed from what actually waits for her (a knock note unanswered, a letter unread). No deadline, no weight beyond a gentle pull.
- **Warmth** — eased at the village's fires: the tavern hearth, the café, home.

## The mechanism (draft, for examination)

- **State:** one needs record per resident, beside the wallet in the town state (exact home — own file vs. inside `walk-state.json` — is a build joint to settle against the code).
- **Drift:** needs move on the town's own clock — per turn taken (the two-minute heartbeat already paces every resident turn) and across the day boundary. Morning sets the day's opening shape: rested, coffee low. Rates are configuration, tuned by eye after the proof, not derived from anything.
- **Feeling:** at serve time, only the strongest one or two needs surface, as one prose line in her view — never a list, never repeated every step. A need she has just eased goes quiet.
- **Easing:** acting in the world eases the matching counter (buying coffee, eating, talking, arriving somewhere new, reading, sleeping, standing at a fire). The machinery notices what she did the way it already notices a purchase; she is never told a score changed.
- **Where needs live:** in her being, not her work. Felt lines ride the walk and her home life. They never enter a work assembly, never touch the Shepherd, the gates, the wallet's allowance, or any chain configuration.

## Guardrails (the principle, made mechanical)

- No numbers, bars, or percentages ever reach a resident.
- No penalties, blocks, locks, or degraded anything for an ignored need.
- No need can interrupt, redirect, or speak over a conversation she is in.
- Every counter is independently removable; removal changes nothing else.

## Proof path

1. Scripted proof on the walk harness (injected caller, the existing proof pattern): set a counter low, walk, the felt line appears; act on it, the line goes quiet.
2. Tess walks it live.
3. One resident on Ben's word, then the village.

## Open joints for examination

1. Food: its home and its prices — delegated to Remmy and Vane by Ben (above); settle it in the examination.
2. State home and drift tick: exact placement against `serve.py` and the day machinery.
3. Felt-line wording and cadence: how often a feeling may be mentioned before it becomes nagging — nagging would break the principle.
4. Loose ends: which waiting things count (knock notes? letters? unread posts?) — the lightest set that is true.
