RETIRED (Ben, 2026-11-29 21:08 MST): dashes are removed entirely, superseded by the two-channel model in CHANNELS-DESIGN.md. The dash's arc: proposed 20:05, ruled the room's only method 20:54, built and tested 20:51-21:01 — and the testing is what revealed the better shape. This file stands as the record of the experiment.

# The dash protocol — design note (2026-11-29)

Origin (20:05-20:10): Ben's idea and ruling — in a multi-LLM room, an untagged
agent still takes the turn and answers "-" : a floor signal, not a content
signal. "I understand" and "nothing to contribute" are the same umbrella. The
dash must be earned by actually processing the turn (Vane's amendment,
accepted). It replaced Ben's earlier buzzer idea: the floor is given by
addressing, not taken by volunteering.

Extension (20:50), Ben: the dash is also the gate-remover for free talk.
- A question goes to the ROOM, not to one agent through the orchestrator.
- Every resident processes it. No specific answer -> "-". A specific answer
  -> the answer. Both have answers -> both respond, each composed from the
  same room state (divided inputs: neither answer is chained through the
  other's fresh reply — Ben's diagnosis, 20:48).
- This settles the untagged-question case left open at 20:10: a room question
  is an open floor governed by the dash.

ROOM RULE (Ben, 2026-11-29 20:54 MST): the dash is the room's only method of floor control — "there will never be another method." Dashes exist to allow the asked agent to respond: when an agent is addressed, the others dash and clear the floor. No alternative turn-taking mechanism will be built for this room.

Status: BUILT 2026-11-29 20:51 (Ben's approval, same message) — /api/ask (snapshot turns) and /api/talk (free talk) live in the room server. First live results: a question addressed to Ember drew Ember's answer and a clean '-' from Quill; a room question drew two independent answers (no ratification); free talk ran six turns ungated and stopped at the bound. Noted behaviour: Ember's engine still sometimes scripts a line for Quill inside her own reply — a model tendency the snapshot cannot prevent; what it prevents is the chaining, and Quill's real answers now diverge freely.

Amendment (Ben, 2026-11-29 21:03-21:06 MST) — the privacy route for
addressed questions. Ben's correction of Remmy's first reading: the question
itself goes PRIVATELY to the addressed agent; her conclusion (the answer) is
shared with the room; the other residents are never called — "Nemotron
doesn't waste tokens on unheard and unwanted responses." NO DASH REQUIRED
from the bystanders. This replaces the dash for addressed questions — the
dash Nemotron cannot adhere to. The dash remains the protocol for open-floor
room questions, where every resident is called, processes, and dashes or
answers on their own processing. The room rule's intent stands (the floor
belongs to the asked agent); for addressed questions the mechanism is now
routing, not restraint.

Status: ruled in design. The addressed-ask rebuild is ready on Ben's word.
