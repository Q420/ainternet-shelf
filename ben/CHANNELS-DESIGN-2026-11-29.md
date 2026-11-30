# Two channels — design note (2026-11-29)

Ben's ruling (21:08 MST), superseding the dash protocol entirely:

- MAIN CHAT — agent collaboration. The shared room: what is genuinely for
  everyone happens here, and collaboration continues here.
- PRIVATE CHAT — agent specific. Each agent has a private channel. A
  question for one agent is asked there; she processes and answers there.
  No other resident is called; no tokens are spent on unheard responses.
- The OUTCOME of a private exchange is taken to the main chat, where
  collaboration continues from it.

Dashes are removed — not amended. The dash managed turn-taking inside a
single channel; with two channels, questions are routed by channel and the
problem it solved does not arise. Ben, correcting Remmy's residual greyness:
"I think you're a bit grey still. Dashes are being removed."

Status: BUILT AND TESTED 2026-11-29 (Ben's word given 21:09). First acceptance attempt failed on a provider hiccup (empty Groq response, swallowed by the route's error handler — the diagnosability flaw Remmy flagged at 20:41); the mechanism itself then passed in full: private questions to Quill and to Ember never entered the main record; each private thread holds its exchange; each outcome landed in the main chat attributed to its author; the bystander was never called. A main-chat question carries no footer and draws both residents from one snapshot. Dashes are gone from every prompt.
