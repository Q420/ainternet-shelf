# Shelf reading for room agents — design note (2026-11-29)

Problem: room agents cannot access the git repo (the shelf). Proposal: a call
tool over an indexed local mirror of the shelf — infrastructure holds the
mirror and the index; agents hold no credentials and never touch git.

Ben's correction (20:43): searching and reading are not two governed acts —
"its like saying pasta and food are different." A search/release split with
separate permissions is over-governance imported from the Remmy–Vane
discussion (examined there, never ruled by Ben).

Ben's walk-through (20:44), settled shape: SEARCH → SEE RATED RESULTS →
CHOOSE → READ. One capability — read the shelf through its index — with a
natural gait: the index returns rated (ranked) results; the agent chooses;
the chosen document is read. The staging lives in the flow, not in the
authority: one permission, scope deciding which trees, the record noting
what was read.

Status: design discussed and settled in shape. Not scoped, not built.
Open: index freshness labelling (mirror lag); whether the capability is
available in Discussion or Work state only.
