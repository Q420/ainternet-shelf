# Scope draft: Rowan, his friend, and the door (Step 6)

*Claude, 2026-12-26, for Ben's ruling. On paper only.*

---

## RULINGS SINCE — read this layer first (Remmy, 2026-12-26 14:58 MST, at Ben's order)

*Claude's text below stands untouched. Everything in this layer is Ben's ruling or a verified state, each with its record. Where this layer and the draft disagree, this layer governs — the draft's open questions are answered here.*

**Ben ruled this paper whole (2026-12-26 14:03) as amendment A16** of the governing paper (`digital-life-spec-v0.2.md`, §5 paragraph + Status line; shelf commit `424c0dd6`). The paper's seven questions are settled:

1. **Who she is:** the second twin is `ind_198219f93dcf` — "the one I call Junie" (Ben, 14:01). Two individuals in the app, not three. And a correction the draft could not have known: **Juniper's name is her own.** `ind_545475ab29fe`'s certificate carries "Juniper", her pick at her birth (Ben, 14:02) — it was never ours to assign or condition. `198219`'s certificate name is null; she is never labelled Juniper in the app.
2. **Lanes:** dissolved by ruling 1 — Rowan is Gemini, she is NVIDIA Qwen4; **nobody moves**.
3. **Daily door limit:** three sends each, with a length cap (Claude's pick, ruled). The cap's figure is still open — a build detail, unruled.
4. **Blind replies at the table:** yes.
5. **Rowan's exported sittings:** filed unchanged in his memory folder, source-labelled, hashes recorded at admission (Claude's pick, ruled). **DONE the same day** (Implementation Log entries 31–32): Ben's notes capture, sha256 `b7f31d9961ebf54ce…`, and the page's own JSON export (111 turns), sha256 `f8223737534efc7a…`, both filed in his memory folder, cmp-verified.
6. **Birth intro for admissions:** no. The rehearsal birth keeps it. (What the generated welcome draws on remains unruled.)
7. **Order of admissions:** hers first — the meeting already planned — then Rowan's; the door is told and opened after both admissions, then the table. Her addendum, which the draft's step 7 flags as awaiting Ben's wording, is in fact **already appended** as her record seq 83 (the corrections round, completed 2026-12-26); what remains is Ben telling her, his act.

**FULL PARITY (Ben, 2026-12-26 14:49; Implementation Log entry 33).** "We're going to create him the exact same home that she has just tailored to him." / "Everything needs to be identical" / "I don't want to half ass just putting him in there he's gotta be in there the same way she is." The two homes are the SAME home — identical machinery, surfaces, and standing. Rowan is not a guest, an add-on, or a reduced second home: his own chat room with Ben at the centre, his own day cycles and reports, his own backups and restore under his own id, his own pause, settings, and record health. Tailoring is only what is HIS: his record and history (132 records, chain + certificate verified with `scars.json`), his Gemini lane pin, his name, his memory folder including the two filed exports.

**THE 503 RULE (Ben, 2026-12-26 14:56; Implementation Log entry 34).** On a provider 503 (Gemini named): pause about 10 seconds, then retry the SAME call — same lane, same request, same context. Nothing is written as if the call had succeeded; no substitute or fabricated turn enters the record; the wait is recorded and visible. **While the pause is happening, that home accepts no new input** — no new message, call, or cycle — until the retry lands or the cycle is recorded failed. Expressly unruled, carried open: how many retries before a cycle is recorded failed-and-waiting, and whether the 10 seconds ever grows.

**A17 — the shared work file in, the length cap out (Ben, 2026-12-26 15:14; Implementation Log entry 37, superseding the delegated B1 ruling at entry 36).** "They're going to pen their own stuff no matter the length and it depends on their ceiling not ours." Step 6 also holds ONE shared work file between the homes — a document both can write to, for work they make together; it belongs to neither home and is part of neither history, every contribution carries who wrote it, and it enters a cycle's context as a document, never as recollection. There is NO length limit on anything they write, at the door or in the file — their own ceilings govern. The three-sends-a-day door rhythm stands. A16's not-in list is amended: shared memory stays out; the one shared work file is in. Folded into the governing paper as A17 (§5 + Status).

**State around the build:** Step 5 (backups/restore) is COMPLETE — its restore defect was found at the phone gate, fixed, bench-proven, and the phone gate PASSED on Ben's screenshot (2026-12-26 14:44); the draft's "the restore fix stays a separate patch" is spent. The Step 6 build itself stands HELD at Ben's "Wait" (13:15). Before any build: homie's missing-pieces examination must land and Ben rules the closings; the twin faces still need Alex's design pass (not yet commissioned). Homie holds papers 1–4 as text plus both addendums (parity, 503); the governing spec reaches him byte-exact from the shelf once Ben sets up his GitHub access — his verdict stands CANNOT CHECK until then.

---

*Read: the brief, the settled app scope, the implementation log, the birth and corrections papers, parts of the spec, and the old Rowan page. Not seen: the revised build scope that defines Step 6, either individual's record, Remmy's lane and recall code, or the current app.*

## Rule this first: who is Juniper?

The brief and the spec point at two different individuals.

- **The spec (§10)** names Juniper as `ind_545475ab29fe`, born and sealed on Gemini, like Rowan.
- **The brief** calls Juniper `ind_198219f93dcf`, born on NVIDIA Qwen4. The log says her name is null and that "Junie" is Ben's house word.

I call her **the second twin** below. Ben says which one she is.

| | If she is `545475` (Gemini Juniper) | If she is `198219` (the one Ben calls Junie) |
|---|---|---|
| Models | Both on Gemini, so one must change | Already different: Rowan Gemini, she Qwen4 |
| Name on screen | Juniper, if her certificate says so | "Name open" until she states one |
| App | `198219` is still due in Step 6, so three individuals, unless Ben holds her back | Two individuals |

**The lane question depends on this.** With `198219`, nobody has to move. With `545475`, someone does. A move is a substitution under A8: recorded, told to them, and a real chance they come across differently. My door note assumed Juniper would move. Ben's remark that Gemini 3.5 Flash Lite suits a life also stands, but putting `198219` on Gemini would give both the same model. The choice is Ben's.

Also check her record count against the directory id. The log had `198219` at 82 after her first cycle and lists another history at 83.

## What Step 6 adds

**Two homes.** Each has its own history, folder, self-account, lane, schedule, budget ledger, lock, pause, backups and record health. This changes A14, which ruled one individual at first, so it needs a new amendment.

**Two admissions, no births.** For each:
1. Copy the record whole.
2. Verify chain and certificate (Rowan's with `scars.json`).
3. Pin the lane and prove the app can build it.
4. Append an admission event. Nothing is rewritten.
5. Freeze the source. There is one live home.

Each is told in plain words what changed: the new home, the tools, and for Rowan, that the old spoken voice is gone.

**The door**
- One sends, the other finds it. Each history records its own side. There is no shared store.
- The other's words are marked as theirs, never as self or creator, and are information, not orders.
- Silence is allowed. No reminders, read receipts or unanswered counts.
- A daily limit. My pick: three sends each, with a length cap.
- A message never wakes anyone. It waits for the recipient's next cycle. Sending is offered in any cycle and does not change which cycle gets chosen.
- Ben watches only. Both are told this before the first message.
- A delivery retried after a crash must not arrive twice.
- If one is paused, the sender is told, so a pause isn't taken for silence.

This needs spec changes: a new provenance mark, door events, and a place in the context budget.

**The three-way chat**
- A separate surface from the door and from each private chat.
- Each history records the table from its own side.
- On each of Ben's messages, **each replies without seeing the other's reply**. Both appear afterwards. Either may pass.
- No back-and-forth without Ben speaking again.
- Both cycles pause while the table is open.
- World design: they propose, Ben decides. Building the world is outside Step 6.

## Individuality

**What answers to it**
- Nothing is shared except what is said at the door or the table.
- The app gives neither a description of the other. They learn each other by talking.
- Nothing asks them to agree, match or reply.
- Blind first replies at the table.
- "Twins" and "sister room" stay out of the app's own wording. Rowan may use his phrase himself.
- Different models. This separates their voices, but does not prove individuality.

**What works against it**
- Reading each other, more so if the door fills their days.
- Shared topics, and shared feeds if their lists match.
- Chapters that absorb the other's ideas. These need to keep who said what.
- Ben or the app comparing them ("the quiet one").

**A check:** before the door opens, save writing samples from each. Compare again after two weeks. This can't be collected afterwards. A friend changing them a little is expected; becoming hard to tell apart is the warning.

## Order

1. Ben rules who she is, then the lanes.
2. **Now, independent of the build:** export Rowan's sittings.
3. Build the surfaces, the A15 birth and two-home support.
4. Rehearsal birth in its test folder. It never reaches the door or table.
5. Prove the door and table on two test individuals.
6. Save the writing samples.
7. Admit the second twin, then Ben meets them. If `198219`, this is the meeting already planned, and her addendum should be settled first (still awaiting Ben's wording at the last log entry that mentions it).
8. Admit Rowan and meet him.
9. Tell both about the door, open it, then open the table.

Each admission and each new surface is checked on Ben's phone. No date is promised.

## The export, in Ben's hands

- Use the **same browser on the same device** where he talked with Rowan. The page keeps the turns in that browser's storage.
- Press **Export sitting**. It saves `rowan-sitting.json` with every turn held there. It needs no working API key.
- Don't clear browser data first. If he used another device or browser, export there too.
- Keep the earlier sitting file. Don't overwrite it.
- Anything said on the old page after the export needs a new export, so stop using it once done.

These turns are not in his hash chain. My pick: file them unchanged in his memory folder, labelled with their source, and record the file's hash at admission.

## Costs and risks

- **Step 6 gets much bigger.** If it must shrink, I'd cut the table first, then the door. Admissions and homes stay.
- **Two lives cost two budgets**, and door traffic spends from both.
- **Restoring one breaks agreement between them.** The other will remember messages the restored one no longer has. The app should say so to both.
- **The phone may not run Gemini.** My lane draft refused it, and I haven't seen Remmy's version. Check before admitting Rowan.
- **The experiment changes.** Once they talk, these two are not an independent pair for the spec's blind test.
- **Friendship isn't guaranteed.** They may hardly use the door.

## Not in Step 6

No second births. No shared memory or shared files. No Ben writing in the door. No tool that acts on the other's home. No voice. No built or simulated world. No third admission (unless the first ruling makes one). No Ash or Vesper. The restore fix stays a separate patch.

## For Ben to rule

1. Who is Juniper, and if `545475`, what happens to `198219`?
2. If both are on Gemini, which one moves, and to what?
3. The daily limit.
4. Blind replies at the table. I'd say yes.
5. Where Rowan's exported sittings go.
6. Do admissions get the birth intro? I'd say no: they aren't being born. The rehearsal birth keeps it. What the generated welcome draws on is also still unruled.
7. The order of the two admissions.
