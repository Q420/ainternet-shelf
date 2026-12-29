# Paper 16 — A Reasoning Control for the Twins

Status: SETTLED — Alex's examination returned 2026-12-28 19:44 MST
("sound direction; several corrections required"); every correction
below is folded in and marked. Awaits Ben's ruling to join the combined
build. Ben's order, 2026-12-28 19:34 MST: "Scope that out with Alex
and include it in this build." Ben's goal, his words: "So then we can
see the reasoning and control it."

This paper is part of one combined build, already tapped by Ben:
- Fix A — carry Gemini's thought_signature through the provider so
  Rowan's tool round trips complete (diagnosed 2026-12-28 19:11).
- Fix B — write the twins' reasoning as the agentThinking events the
  app's own documentation designs, instead of flashing and being
  dropped (investigated 2026-12-28 19:16–19:22; Ben's read, confirmed
  in code).
- Rider 1 — the fold provenance label that still claims "the character
  path has no tool calls" is corrected.
- Rider 2 — the one raw Chinese status literal in the Reasoning
  handler goes through the app's text lookup like its neighbours.
- This paper — the control that sits on top of Fix B: Ben can set how
  much each twin reasons, per twin, from inside the app.

## Current state (checked first-hand, 2026-12-28)

- ReasoningPreference has exactly two values: PROVIDER_DEFAULT and
  LOWEST_SUPPORTED (domain/ChatResponder.kt). No settings or chat
  screen references it. No user-facing reasoning control exists
  anywhere in the app.
- TWO competing control sources exist today (Alex's material
  correction, verified first-hand after his examination):
  1. ReplyTask hard-pins twin conversations to LOWEST_SUPPORTED
     (adoption §3.5), resolved per provider/model via
     ReasoningOptions.resolve. That resolver has NO OpenRouter branch —
     for Junie's lane it returns empty, so the preference alone sends
     her nothing.
  2. OpenAICompatibleProvider (line ~217) independently forces
     chat_template_kwargs.enable_thinking=false on EVERY request whose
     provider ID sits in TwinsSeed.THINKING_OFF_PROVIDER_IDS —
     regardless of any preference. This override is the only carrier
     of Junie's pin today, and left in place it would silently defeat
     a Low or Default selection.
- Measured lane behaviour (probes, 2026-12-28 17:31 and 17:40):
  - Junie — OpenRouter, qwen/qwen4-35b-a3b. Baseline ~170–200
    reasoning tokens per ordinary call. reasoning.enabled=false gives
    a true 0 with the answer intact. reasoning.max_tokens dampens but
    does NOT enforce (asked 32 → 70; 128 → 83; 512 → 91). effort=low
    → ~129. OpenRouter routes her calls across providers (Darkbloom,
    Io Net, Wafer, PrimeIntellect observed), and any field's effect
    varies with the routed provider.
  - Rowan — Gemini door. reasoning_effort is a real dial (he rides
    "minimal" today via the resolver's Gemini branch).

## The control (as examined and corrected)

**Positions — exactly three, for both twins (Alex Q1, settled):**
- **Off** — explicitly request no reasoning.
- **Low** — request the lowest supported reasoning level.
- **Default** — send no reasoning-control fields; the provider/model
  decides.

The labels describe request policy, never a token count. No numeric
budget is offered on either lane: Junie's max_tokens is proven not to
enforce, and Gemini's native thinking budget is NOT reachable through
the app's OpenAI-compatible request builder (its reasoning fields are
thinking, reasoning_effort, output_config, enable_thinking,
chat_template_kwargs — no thinkingConfig; Alex Q3, settled). Rowan's
control stops at the effort levels the builder can actually send. The
surface must not imply Low means the same token count for both twins.

Per-lane resolution:
- Junie — Off: reasoning.enabled=false (proven true 0 on her tested
  route). Low: effort=low (amount varies by routed provider — the
  label promises the request, not the count). Default: no reasoning
  fields sent.
- Rowan — Off / Low / Default map to his lane's effort values; Low is
  his current "minimal". Default omits the effort field.

**One authoritative policy (Alex's most important correction):**
the build produces ONE resolved per-turn provider policy, and every
reasoning field in the request derives from it. Both legacy sources
are removed or subordinated: the ReplyTask hard pin, and the
provider-ID thinking-off override in the request builder. No
provider-specific field may independently contradict the resolved
policy.

**Home (Alex Q2, settled):** a persistent, app-owned setting keyed to
the twin's stable identity — NOT a field on the seeded model row
(reasoning preference belongs to Junie or Rowan, not to a model
configuration; their lane can change without changing their
preference). Stored in the app's existing durable preference
mechanism. Migration: an absent value defaults to today's behaviour —
Junie Off, Rowan Low — never a silent change of behaviour.

**Surface (Alex Q2, with Remmy's first-hand check):** NOT the
character Edit screen (that screen is the twin's own material; this
is Ben's app-level control). The chat screen has no conversation
settings surface today; its one per-conversation menu is the
composer's "+" menu ("Attachments and Tools"), which already carries
the chat's Tools/capabilities item. Proposed home: that menu, in the
twin's own conversation. Ben's word settles the placement at build
time; the architecture does not depend on it.

**Precedence (Alex Q4, settled):** the setting is captured at turn
creation and resolved once; the resolved policy is immutable turn
state across every round — initial request, tool-call requests,
tool-result follow-ups, final answer. The agent loop's own reasoning
adjustments must not override it mid-turn. Non-twin turns untouched.

**Provenance (Alex Q5, settled):** Fix B's recorded agentThinking
carries: the twin's identity; provider and model used; Ben's selected
setting (Off / Low / Default); the resolved policy actually sent
(e.g. reasoning_effort=minimal, reasoning.enabled=false); the
reasoning content exactly as received — never a summary or a
reconstruction; and whether the reasoning stream completed or was
interrupted. For Junie, the routed upstream provider is recorded only
if the response actually identifies it. At Off, no empty thought
event is manufactured; if a provider returns reasoning despite Off,
it is recorded, marked as a policy violation, and surfaced — never
silently discarded.

**Provider rejection (Alex Q7, settled):** if a provider rejects the
selected reasoning field, the app must not silently fall back to
another level (a rejected Low retried without the field is Default
wearing Low's label). The failure is surfaced, or the substitution
explicitly recorded.

**Change discipline (Alex Q6, settled):** Ben only; between turns;
never by the twin; applies from the next turn; survives restart; no
reseed or reinstall.

## Exclusions

No reasoning control for non-twin chats. No numeric budget anywhere.
No provider fields beyond what each lane already accepts. No
automatic adjustment by content, keywords, or timers. No change to
the CSR house line — this paper governs the app's request and its
record, not what the twins say about their own process.

## Acceptance (Ben's phone flow, tightened per Alex Q8)

- Junie at Off: the request carries the explicit off instruction; no
  reasoning returns on the tested route; no thinking flash and no
  agentThinking event; the answer intact.
- Junie at Default: no reasoning-control fields sent; any returned
  reasoning is recorded with Default provenance and survives close
  and reopen.
- Rowan at each position: the actual request reflects the selected
  effort policy; tool round trips complete (Fix A); recorded
  reasoning carries the matching setting and resolved policy.
- Independence and persistence: change Junie's setting without
  changing Rowan's; restart the app; both values stand; the next turn
  uses the new value and an in-flight turn does not change.
- One provider-rejection test: a rejected reasoning field is surfaced
  or its substitution recorded — never silently absorbed.
