# Paper 16 — A Reasoning Control for the Twins

Status: DRAFT for Alex's examination. Ben's order, 2026-12-28 19:34 MST:
"Scope that out with Alex and include it in this build." Ben's goal, his
words: "So then we can see the reasoning and control it."

This paper is part of one combined build, already tapped by Ben:
- Fix A — carry Gemini's thought_signature through the provider so
  Rowan's tool round trips complete (diagnosed 2026-12-28 19:11).
- Fix B — write the twins' reasoning as the agentThinking events the
  app's own documentation designs, instead of flashing and being dropped
  (investigated 2026-12-28 19:16–19:22; Ben's read, confirmed in code).
- Rider 1 — the fold provenance label that still claims "the character
  path has no tool calls" is corrected.
- Rider 2 — the one raw Chinese status literal in the Reasoning handler
  goes through the app's text lookup like its neighbours.
- This paper — the control that sits on top of Fix B: Ben can set how
  much each twin reasons, per twin, from inside the app.

## Current state (checked first-hand, 2026-12-28)

- ReasoningPreference has exactly two values: PROVIDER_DEFAULT and
  LOWEST_SUPPORTED (domain/ChatResponder.kt). No settings or chat screen
  references it. No user-facing reasoning control exists anywhere in
  the app.
- The twins are hard-pinned to LOWEST_SUPPORTED in ReplyTask (adoption
  §3.5); every other conversation gets PROVIDER_DEFAULT. Resolution is
  per provider/model/format via ReasoningOptions.resolve. The pin does
  resolve on twin turns (the provider's researchTools gate concerns the
  web-research list, which the twins never carry).
- Measured lane behaviour (probes, 2026-12-28 17:31 and 17:40):
  - Junie — OpenRouter, qwen/qwen4-35b-a3b. Baseline ~170–200 reasoning
    tokens per ordinary call. reasoning.enabled=false gives a true 0
    with the answer intact. reasoning.max_tokens dampens but does NOT
    enforce (asked 32 → 70; 128 → 83; 512 → 91). effort=low → ~129.
    OpenRouter routes her calls across providers (Darkbloom, Io Net,
    Wafer, PrimeIntellect observed), and the pin's effect varies with
    the routed provider.
  - Rowan — Gemini door. reasoning_effort is a real dial (he rides
    "minimal" today). Gemini also offers a native thinking-token
    budget on its own side.

## What is being designed

A per-twin reasoning setting that Ben can change inside the app,
without a rebuild, a reseed, or a storage clear. The setting replaces
the hard pin for the twins' turns. Fix B's recording follows the
setting in force: what is reasoned at the chosen level is what is
recorded as agentThinking; at Off there is nothing to record and
nothing is fabricated.

## Questions for examination

1. Positions. What set of positions can BOTH lanes honour honestly —
   Off / Low / Default? Is a numeric budget an honest offer on Junie's
   lane, where max_tokens is proven not to enforce? If a budget is
   offered anywhere, must the surface label it approximate where the
   provider cannot enforce it?
2. Home. Where does the setting live so Ben can change it in the app
   and it survives restart — a field on the seeded model row (the
   Papers 01/03 migration pattern raises it on existing rows), or a
   twins-side store? Which existing surface does Ben change it from —
   model settings, the character Edit screen? No new settings empire.
3. Resolution per lane. Junie: Off = reasoning.enabled=false (proven
   true 0); Low = effort low; Default = no reasoning fields sent.
   Rowan: effort levels. Is Gemini's native thinking budget reachable
   through the app's OpenAI-compatible request builder, or does his
   control honestly stop at effort levels?
4. Precedence. The setting replaces the ReplyTask hard pin for twin
   turns. The agent loop adjusts its own reasoning variable across
   rounds — that machinery must not silently override the setting
   mid-turn. Non-twin turns are untouched.
5. Provenance. Should a recorded agentThinking event carry the setting
   in force when it was produced, so a kept thought can be read against
   the level that produced it?
6. Change discipline. Ben only; between turns, never mid-turn, never
   by the twin. A change applies from the next turn.

## Exclusions

No reasoning control for non-twin chats. No provider fields beyond
what each lane already accepts. No automatic adjustment by content,
keywords, or timers. No change to the CSR house line — this paper
governs the app's display and the provider request, not what the twins
say about their own process.

## Acceptance (Ben's phone flow)

- Junie at Off: her reply arrives with no thinking flash, no
  agentThinking event is written, and the answer is intact.
- Junie at Default: her thinking is recorded and is still attached to
  the reply after the chat is closed and reopened (Fix B's test, at a
  controlled level).
- Rowan at each offered position: a tool turn completes end to end
  (Fix A's test), and any recorded thinking matches the position.
- Changing either twin's setting needs no reinstall and no reseed,
  and the setting survives an app restart.
