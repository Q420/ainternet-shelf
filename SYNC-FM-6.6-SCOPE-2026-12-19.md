# sync fm 6.6 — Scope Paper (completed draft, awaiting Ben's rulings)

**Written:** 2026-12-19, Remmy's hand. First written 19:47 and found untrue to the discussion at Ben's question (19:57). **Rewritten complete 20:00 at Ben's order: "it needs to be completed before anything else happens."**
**Status:** NOT an approved build scope. It is a true record of what is settled, what is proposed, and what is open. Nothing builds from it until Ben rules the open items and says go.
**Vocabulary:** Ben's terms govern this paper. A **topic is a block**. The **buffer** is what the speaker draws from. **Gathering** is fetching the world's stories. The **book** is the told-register.

Every statement below is labelled: **[BEN]** his words or ruling · **[CODE]** read first-hand from the shipped 6.5 code, 2026-12-19 · **[PROPOSAL]** Remmy's, not ruled · **[OPEN]** Ben's to decide.

---

## 1 · What Ben settled

- **[BEN]** "Gathering should only happen once at the very beginning of the press play." (19:45)
- **[BEN]** "That's why we have the buffer it just feeds them all the time. It keeps stories coming in so the blocks constantly have something to feed the buffer." (19:46) — the inside of the station is in constant motion: blocks feed the buffer, the buffer feeds the speaker, so the stream doesn't stop.
- **[BEN]** "We need to find the middle ground what's the appropriate amount of stories to find and have in the block What's the appropriate amount of stories to have in the buffer? To make sure that streams doesn't stop." (19:45)
- **[BEN]** "If the issue is not enough sources open it up to the full 100 and something that we originally found." (19:41)
- **[BEN]** "A topic is a block." (19:58)
- **[BEN]** "Regardless of that though we still have to get the stream working." (19:49) — the stream first; everything else after.
- **[BEN]** "50 Stories is a lot we have to break that up." (19:48) — noted as a design concern; at 19:49 Ben put the stream first, so breaking up the stream (bumpers and the like) is **parked by Ben**, recorded here so it is not lost and not built.
- **[BEN]** "make it so" (19:47) was given to the design as discussed. The build launched on the first version of this paper was **stopped** (19:57) when the paper proved untrue to the discussion. That order does not carry to this rewritten paper; a fresh go is required.

## 2 · What the shipped station does today [CODE]

Read from the 6.5 tree on 2026-12-19:

- Gathering happens **per production cycle, per topic** — not once.
- One gather yields at most **12 stories per topic, at most 4 from one source**.
- Anything older than **48 hours** is dropped before it can be used. (Ben asked the measure at 19:41; it stands as a code fact, not his ruling.)
- A topic's block holds **10 written stories**. The buffer takes **3**.
- Stories are marked told in the book **when written**. The book refuses only exact title or source-link matches.
- Writer lanes, in order: NVIDIA → Groq → OpenRouter. Keys ride inside the app (Ben's own file, injected at packaging).

## 3 · The change, in Ben's mechanism

1. **Gather once.** At press play, one sweep gathers the session's stock for every topic. After that, no gathering until the next press play. A fresh press play is a fresh gather.
2. **The stock fills the blocks.** Each topic's block is stocked from that one gather, up to the block depth ruled in §4.
3. **The buffer feeds constantly.** Blocks keep the buffer full behind the speaker for the whole session — Ben's standing buffer law, served from the session's stock instead of from re-gathering.
4. **The per-cycle re-gather is removed.** It is the loop that can starve in silence; nothing replaces it.

## 4 · The numbers

- **[PROPOSAL]** Block depth: **40 stories per topic** (from today's cap of 12 gathered / 10 held). Remmy's number, offered 19:45 as the middle ground. **Not ruled.**
- **[PROPOSAL]** Buffer depth: **5 stories** (from 3). Remmy's number, same standing. **Not ruled.**
- **[PROPOSAL]** Per-source guard inside a topic's take: **at most 6 from one source** (from 4), so one fast wire cannot fill a topic alone. **Not ruled.**
- **[OPEN]** Whether these numbers are Ben's — or what numbers are — is his ruling to give.

## 5 · Sources

- **[BEN]** Open the sources up to "the full 100 and something that we originally found" (19:41).
- **[CODE/RECORD]** The station's source list was built from two surveys (2026-12-15 and 2026-12-18, `SCOUT-SOURCES.md`), which also list feeds that were verified but not carried, and feeds that failed from this network. The figure "82 feeds" used in chat is a survey figure; **the number of feeds the shipped app actually carries has never been counted first-hand — UNCHECKED.** Any build under this paper counts the shipped list first-hand and reports the true count, and states exactly which of the originally-found feeds the widening adds.

## 6 · Open — Ben's to rule, nothing assumed

1. **Block depth and buffer depth** (§4) — Remmy's proposals stand at 40 and 5.
2. **A full day of playing** — Ben asked at 19:48 whether this design ensures it. Honest answer given then and standing: **not guaranteed** — the stock is bounded by what the world published inside the 48-hour gate that she hasn't already told. The levers, his pick, none chosen: widen the 48-hour gate · allow a spent topic to re-gather on a long timer (bends the gather-once rule) · neither — a press of play re-sweeps the world.
3. **A topic whose stock runs out mid-session** — re-gather, retell from the book, or rest until the next press play. Offered 19:45; **not chosen.**
4. **A topic switched on mid-session** — it was not in the opening gather. Does it join at the next press play, or gather once when switched on? (Raised by Remmy in the first paper as if ruled; it was not. Open.)
5. **Steering onto a topic whose stock is spent** — what the listener hears. Open.

## 7 · Acceptance (standing, from Ben's earlier rulings today)

- Benches prove the mechanisms changed and the absences of what was removed, per the 6.5 pattern.
- Pre-ship validation: keys aboard (presence/size only), payload integrity, shipped source count reported (§5).
- **The room test on the finished tree, before the APK is offered to Ben's phone** — his standing playground rule. Protocol as scoped earlier today: one guest, one install, one continuous session; cold open, press play once, she writes; then stop → start cycles in the same session, a fresh write confirmed after each start, at least 60 seconds between a start and the next stop, a per-cycle record. If she never writes on the first start, that is the answer — report and stop. A forced fresh session or reinstall means NOT RUN, never substituted.
- Identity: package `ca.mrnight.syncfm39`, versionCode 32, versionName 6.6.0, drawer tag "SF 6.6 · LIVE SYNTHESIS", APK `sync-fm-6.6.apk`.

## 8 · What this build does not do

- No bumpers or stream-breaking elements (parked by Ben, §1).
- No diagnostic log lines, no pill changes (Alex's proposal of 19:39 sits with Ben, unruled).
- No lane changes. No retell and no background fill return (cut in 6.5, standing).

---

*End of paper. It is complete when every [OPEN] is either ruled by Ben or carried into the build as an explicitly named open item — and not one line before.*
