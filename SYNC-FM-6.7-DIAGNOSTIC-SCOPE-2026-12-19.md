# sync fm 6.7 — Diagnostic Scope (paper only; nothing builds without Ben's tap)

**Authority:** Alex's recommendation, carried by Ben and accepted by Remmy, 2026-12-19; Ben's tap at 20:53 MST authorised this paper. **The build itself waits for Ben's second tap.**
**Alex's spec, his words:** "The next investigation should capture the actual production path, particularly the Writer's provider responses and the point where the generated text either reaches or fails to reach the block." / "No redesign. No extra machinery. Just enough instrumentation to establish where the signal disappears." / "No new architecture. No speculative fixes."

## 1 · The question

6.6 in the WasmDroid room: play pressed once, WRITER WAITING for twelve minutes, no story, no audio — a reproducible failure. The pill cannot say which stage starved. **This diagnostic exists to answer one question: where does the signal disappear — Scout, Producer, the Writer lanes, or the block's door?**

Alex's three findings (told-register accumulation; repeated gathering; markTold committed before block insertion) stand **open** and are **not** addressed by this build. They are plausible mechanisms, not documented causes — his words, and this paper keeps them that way.

## 2 · What the build is

The 6.6 tree, plus instrumentation at five seams, plus one readout. **Nothing else changes** — same order, same thresholds, same decisions, same machinery. If a line of production logic would change, it is out of this scope by definition.

The seams and the evidence each one preserves (Alex's list, from his first letter):

1. **Scout.gather** — per gather: feeds answered, candidates returned.
2. **The told filter** — candidates rejected as already told, per cycle.
3. **Writer.callLanes** — per lane attempted: lane name, HTTP status (status and error class only — never a response body, never a key), and whether the failure was silence, refusal, or a short answer.
4. **produceOne's exit** — generated word count, or the null reason the cycle ended with.
5. **Blocks.offer** — insertion succeeded, or failed and why (block full / topic gone). This seam also watches Alex's finding 3 without fixing it: a markTold with no matching successful offer is counted, by name, as a lost story.

## 3 · The readout

The evidence is useless if the room can't read it. The WasmDroid crew could not open the drawer, and HISTORY went unread — so the readout lives **on the face**, under the pill: one small line, updated every production cycle, carrying the last cycle's stage counts and the last lane result, plus a running told count. Screenshots read it; no drawer, no tapping. *(Placement is Remmy's proposal, made because the room reads screenshots — the face is Ben's design, and he can move the line at tap time.)*

## 4 · Acceptance

- **Behaviour identical:** the full 6.6 bench suite (669) passes **unchanged** against the diagnostic tree. Any bench that needs editing to pass means production logic moved, and the build has broken its own scope.
- **The room run:** WasmDroid, the same node-one protocol as 6.6 — one install, one session, play once. The face line is photographed every minute. The deliverable is the **stage table**: per cycle, gathered / rejected-as-told / lane attempted + status / words / inserted-or-lost. The run succeeds if the evidence names the failing stage — or shows every stage healthy, which moves the hunt to the speech side with proof instead of a guess.
- **Identity:** package `ca.mrnight.syncfm40`, versionCode 33, versionName 6.7.0, drawer tag "SF 6.7 · DIAGNOSTIC", APK `sync-fm-6.7.apk`. Keys aboard as standing (presence/size only). The diagnostic never goes to Ben's phone unless he calls for it — its stage is the room.

## 5 · What this is not

Not a fix. Not the template rebuild — that stays parked behind this evidence, deliberately: rebuilding blind would carry the same blind spot into the new app and call it clean. When the stage table lands, the fix — whichever stage it convicts — is a separate scope, in Ben's words, on Ben's tap.

**Trade flag (§1.6):** this displaces nothing scheduled. It delays the template rebuild by one diagnostic run, on Alex's advice and Ben's tap, because the rebuild's first design question — what actually starves her — is the question this run answers.

---

## Amendment — Alex's implementation cautions (2026-12-19, his review of this paper; paper accepted as written)

1. **Instrumentation must not alter timing or control flow materially** — especially around asynchronous provider calls.
2. **Provider diagnostics remain metadata-only** — no response bodies, no credentials, no accidental prompt leakage.
3. **The lost-story counter observes, never intervenes** — do not change when markTold happens or when blocks are offered.

And the stage table must distinguish six outcomes, not five: nothing gathered · everything rejected as already told · nothing returned by the Writer lanes · Writer produced text but produceOne discarded it · text produced but block insertion failed · **everything succeeded but speech never started.** Alex's closing line governs the run: "We don't need another clever explanation for WRITER WAITING. We need the first actual record of what happened between pressing Play and the empty room."

**Build authorised:** Ben, 2026-12-19 20:58 MST — "Hilarious proceed." (the second tap).

---

*End of paper. The governing texts are Alex's letters of 2026-12-19 and Ben's final scope for 6.6, both on the shelf. Anything in the build that cannot be traced to §2 of this paper does not belong in it.*
