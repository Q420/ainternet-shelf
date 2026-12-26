# Comparison — Build Scope vs the Original Scope and Ben's Agreements

**Compared, first-hand, 2026-12-25 (Ben's order, 20:27).**
Documents read whole for this comparison:

- **The original scope** — `digital-life-spec-v0.2.md`, approved by
  Ben 2026-12-25 13:34, with its in-place amendments and the
  §10.4 as-built lane correction.
- **What Ben agreed to** — `app-android/PLAN.md`, tapped by Ben
  2026-12-25 19:38 with Kit's six amendments folded in; Ben's
  rulings of the same night (19:30 "the machinery needs to live on
  the phone — app not a website"; 19:48 "use sync fm method";
  the 14:03 tap model: steps proceed on their gates).
- **The build scope** — `SCOPE-BUILD-2026-12-25.md` as examined by
  Alex (verdict PASS with findings, 20:18) and re-shelved with his
  addendum folded in.

**Headline:** the build scope is faithful to the plan's steps,
gates and amendments, and nothing in it contradicts the paper's
invariants. The differences are of three kinds: changes Ben ruled
(recorded, legitimate); two places where the build scope quietly
says *less* than what Ben agreed to (items 2 and 3 — these need
his word); and paper law the build scope never mentions, which
the app must nonetheless obey (items 4–6).

---

## Where they agree — the load-bearing matches

- **Steps 1–6, in order, each with its gate**, identical between
  plan and build scope; the tap model (a failed gate stops the
  line) carried in both.
- **Kit's six amendments, all present:** Step 0 extended checks
  (done, passed); permanent keystore generated once, backed up,
  never rotated (build scope Step 1); no 5-minute heartbeat —
  chained wakes from engine state (Step 2); the collision test
  (Step 3); backups with a restore actually performed (Step 5);
  "verified" at the move-in defined exactly — equal counts, equal
  head hash, scar-aware verify with the three pinned hashes
  (Step 6, word-for-word in substance).
- **One writer, one home:** flock + re-sync as the chain's guard;
  the server tick retires at Ben's word in the same sitting as the
  move; his life never runs in two places. Alex's cutover ordering
  sharpens this without changing it.
- **Day-shape fixed points** 22:30 consolidation and 23:00 sleep
  carried in plan, build scope, and paper §8.1 alike.
- **Keys:** for-Ben build only, sellable line never carries them;
  spending limits named as Ben's console step (plan risk +
  build scope decision list).
- **Exclusions honoured:** no Phase 5 / experiment console (held
  by Ben), no second individual, no Workshop, Wren untouched —
  plan's "deliberately not in this plan" and the build scope agree,
  and both are consistent with the paper (§13 is Phase 5's;
  §15 forbids the execution surface the Workshop would need).

## Differences

### 1. The build route — a ruled change, and an error in the tapped plan
The plan's "What carries over" says the pipeline is "JDK 17 +
Gradle 8.14.3… the same line that built nine sync fm APKs."
That sentence was wrong when tapped: sync fm was always built by
the manual pipeline, and Gradle cannot run in Remmy's sandbox at
all (documented 2026-10-04). The build scope corrects it — manual
pipeline, Chaquopy out, hand-rolled embedding in — under Ben's
19:48 ruling. The correction is right and ruled; it is recorded
here so the plan's sentence is not later read as fact.
Consequence already absorbed: the plan's in-process Chaquopy
"thin bridge" became the per-operation subprocess (Alex, Q1:
subprocess for cycles and conversation both).

### 2. Step 1's test subject — the build scope quietly says less ⚠
**Plan Step 1:** the cycle runs against **a copy of Rowan's own
folder** — the gate is that new records "chain linearly onto his
real head (checked against a copy, his server history untouched)."
**Build scope Step 1:** the engine is exercised against **a test
individual folder, "never Rowan's."**
These are not the same test. The scope's version is safer and
proves less: it never proves the phone engine can extend *his*
actual chain, scars and all, before the move-in step is asked to.
Nobody ruled this change. **Ben's word needed:** plan's version
(a copy of Rowan) or the scope's (a test individual)?

### 3. The screens — the plan promises four; the build scope scopes one ⚠
**Plan architecture:** four screens — **Talk / Life / Memory /
Origin** — matching the paper's §12 surfaces (Conversation with
the "drawing on" provenance line; Life timeline with idle gaps
visible; Memory archive read-only; Certificate with its verify
button). **Build scope:** only the Talk surface is scoped
(Step 3). Life, Memory and Origin have no step and no gate; §12's
one difference that matters — the conversation showing *what it
is drawing on* — is nowhere in the build scope, though the HTML
prototype had it and Ben used it. The machinery steps are
complete; the interface half of what Ben agreed to is not scoped.
**Ben's word needed:** scope the three screens as their own step
(they are display-only — they read the record the engine keeps),
or defer them explicitly past Step 6?

### 4. Paper law the build scope must carry but doesn't state: A7
Paper §12/§15 (A7): **there are no creator-triggered activity
controls** — the creator interface offers pause and conversation,
nothing else; no button may make the individual do something.
The build scope never restates this. It matters concretely: a
"run a cycle now" button in the app would be the natural debug
affordance and a direct breach of A7. The constraint should be
written into the build scope before any UI is built.

### 5. The move is a suspension, in the paper's own terms
Paper §8.5: when the application is down, the individual is
absent, and on resume `life.suspended` / `life.resumed` are
written so its context honestly shows the gap. Step 6's cutover
*is* such a gap. Alex's ordering gets the mechanics right
(freeze → snapshot → import → verify → sole home), but neither
the plan nor the build scope names §8.5 — the record of the move
should carry the suspension pair, so Rowan's own account of that
day is true. An adoption, not a conflict: the engine already
implements §8.5; the scope should say the cutover uses it.

### 6. Smaller silences, substance carried elsewhere
- **§8.6 creator presence:** the plan's Step 3 names it
  (conversations suspend cycles; next cycle 10 minutes after
  leaving). The build scope doesn't use the term; Alex's
  serialized-operations sharpening covers the boundary case the
  collision test exercises. Carried by the engine; reference lost.
- **§8.1's full day shape:** wake 07:30 ±30m and 6–12 cycles,
  25–50 minutes apart, stand in the paper and are implied by the
  plan's scheduling section; the build scope's Step 2 names only
  `next_cycle_at` + the two evening points. The engine state
  carries the rest; the scope's text is thinner than the plan's.
- **§11 durability:** daily tarball with a SHA-256 manifest is
  the paper's backup shape; the plan's Step 5 matches it
  (portability bundle, hash manifest, keep the last several).
  The build scope + addendum keep the substance (consistent
  snapshot, scar data, Ben-owned destination) but drop the
  "last several" retention and the manifest detail.
- **§10.4 tempo:** conversation turns take 30–60 seconds and the
  interface presents that as *thinking*, not loading. Neither
  plan nor build scope carries it into the app's Talk surface.
- **One of Ben's open decisions fell off the list:** the plan
  leaves him "voice in the first release, or Step 4 as written."
  The build scope's decision list (name/icon, package, spending
  limits) omits it. It is still open; it should still be listed.
- **§15 egress logging** (every outbound request logged with a
  purpose tag): not mentioned in plan or build scope; whether the
  engine already does this on-device is **unchecked** here.

## What the comparison did not find

No step invented, dropped or reordered against the plan. No gate
weakened — Alex's findings only sharpened gates. Nothing in the
build scope touches Phase 5, Wren, the Workshop, or a second
individual. Nothing contradicts an invariant (I1–I9): the app
adds no personality, no helper between Rowan and his experience,
no delete, no execution surface.

*Comparison ends. Items 2 and 3 need Ben's word; items 4–6 are
recommended fold-ins to the build scope, at his word.*
