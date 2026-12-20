# sync fm 6.5 — The Signal Flow, Laid Out

*Read first-hand from the shipped 6.5 tree (`apk/syncfm-65`) on 2026-12-19, at Ben's direction: "put yourself inside the code and follow the signal the whole way from point A to speaking." Every step, every timing, every bound below is in the code as shipped — file and line named where it matters. Nothing here is a fix or a proposal. It is the machine, described exactly.*

Build: package `ca.mrnight.syncfm38`, versionName 6.5.0, drawer tag SF 6.5.

---

## 1 · The cast

| Who | Code | What they own |
|---|---|---|
| The engine room | `PlaybackService` | The run itself: start, stop, the writer loop, the speaker. Every loop lives here. |
| The researcher | `Scout` | Goes out to the feeds, brings back the pile of stories. |
| The librarian | `Producer` | The book (`told-register.txt`): what has been told, and the only door a story is taken through. |
| The writer | `Writer` | Phones the outside lanes to turn a story into a spoken script. |
| The blocks | `Blocks` | One reservoir of ten scripts per topic, the rotation, the buffer the speaker reads from. |
| The carried pile | `PileCarry` | The researcher's pile, kept between cycles so a block does not re-gather for every story. |
| The voice | `PhononVoice` / device TTS | Renders text to sound. Phonon on-device, or the Android device voice. |
| The generation stamp | `EngineEpoch` | A number that advances at every stop and every start. Any thread holding an old number is a ghost: it drops its work and exits at its next check. |

## 2 · The path, point A to speaking

### A. Press play — `startEngine()` (PlaybackService:458)

1. The previous run's writer thread is interrupted, then **joined with bounds: writer 1,200 ms, generation 600 ms, player 600 ms**. A thread that outlives its join is not waited for — the epoch covers it (step 2).
2. **The epoch advances.** This run carries the new number. Any survivor of the old run is now stale by construction.
3. The slate wipes: **all blocks emptied, the carried pile emptied.** Nothing written survives a stop. The only memory that crosses a stop is the book.
4. `openingPending = true` — the first script this run produces is the opening, and must carry the greeting. Every start is a first start.
5. The pill is set: **GATHERING**.
6. Topics load: Ben's ten seed topics are written into `topics.txt` if missing; the registry syncs; a standing steer is re-landed by name or dropped if its topic is gone.
7. The Writer is built from the keys on hand (the embedded keys file, SETUP entries, or the linked keys file). The voice is chosen: if the engine preference is Phonon and the model is ready, the Phonon threads start and the corner reads PHONON — LOADING; otherwise the device voice carries the run and the corner says so.
8. The writer thread starts. The speaker is called once (`pump()`), finds nothing, and waits.

### B. The writer loop — `writerLoop(epoch)` (PlaybackService:1458)

One loop, running the whole run, cycle after cycle. Each cycle:

1. **Every 45 seconds** (checked at the cycle head): re-read the lane keys; if they changed, rebuild the Writer. Read the programme clock and set the Writer's word band (default **150–190 words** when no programme band stands).
2. Refresh the rotation: the registry in order, minus topics whose face box is off. A standing steer lands here.
3. Ask the blocks: **whose block does production fill?** (`productionTarget`, Blocks:438) — the first unfilled block in turn order after the topic that fed last. A dry-marked topic is passed over while any unmarked unfilled block waits; if only dry ones remain, they are the targets again. Null only when every block stands at ten.
4. **If no target** (all blocks full): sleep **10 seconds** (`WRITER_POLL_MS`), look again. Nothing signals this loop; the timer is the notice.
5. **If the target stands marked dry**: sleep **10 seconds**, **wipe every dry mark** — the cycle has turned, every topic gets a fresh hearing — and look again.
6. Otherwise run one production cycle (step C). If it produced nothing and nothing interrupted it, **mark the target dry for this cycle** and loop.

There is no latch and no event-wait anywhere in this loop. It polls on a plain 10-second timer or it produces. It cannot be locked out; it can only be starved (§5).

### C. One production cycle — `produceOne(epoch, target)` (PlaybackService:1741)

1. If the Writer holds no key at all: pill = **SETUP NEEDED**, cycle ends fruitless.
2. The cycle's shape is decided: the opening (if `openingPending`), else a **bulletin every third segment** (`segCount % 3 == 2`), which takes two stories and writes them as one segment; otherwise one story.
3. If the blocks stand empty, the pill is set: **GATHERING**. (Note §4: during the opening cycle the pill is *never* set to WRITING — see step 6.)
4. **The pile.** If the carried pile holds stories for this target, walk it — no new gather. Only when the carry stands empty, or the target changed, does the researcher go out (step D). A refused candidate is dropped as the walk passes it; untaken candidates stay carried.
5. **The librarian's walk.** Each candidate is validated (`Producer.validate`, Producer:366): refused on exactly two proofs — the book's **exact title**, or the book's **exact source link** — and nothing else. First candidate that passes is the story (two on a bulletin turn). If none passes: cycle ends fruitless, **the lanes are never called**, the target is marked dry back in step B6.
6. The pill is set **WRITING** — *only if* this is not the opening, the blocks are empty, and nothing is uttering. On the opening cycle this line is skipped by design: the whole first write displays as GATHERING.
7. **The write** (step E). Three stale doors guard the result: if a steer landed mid-write, if the control sequence moved, or if the epoch is no longer current, the text is **dropped** and the cycle counts for nothing.
8. If the lanes returned nothing: pill = **WRITER WAITING**, sleep **10 seconds** (inside the cycle, PlaybackService:1831), cycle ends fruitless, target marked dry.
9. On success: the story is **marked told in the book at write time** (`markTold` — this is why a climbing HISTORY count is the direct witness of writing). The segment — five elements: text, title, story IDs, voice override (bulletins carry the guest pick; stories carry −1, the host), render stamp — is **offered to the target's block**. If the rotation moved under the write and the block was set aside, the offer is refused and the cycle counts for nothing.
10. A landed segment signals the generation loop (the voice renders ahead from this moment) and calls the speaker.

### D. The gather — `Scout.gatherFeeds` (Scout:429)

Called only when the carried pile stands empty for the target.

1. The strand's feeds fetch **in parallel**, one thread per feed. A built-in strand takes its own table unfiltered (general news: nine feeds). A listener's name-only topic sweeps the **whole 82-feed catalogue**, and the filter keeps a story when the topic's name appears in its title or gist — Ben's rule: if the story is on topic, it's good.
2. Per feed: **connect timeout 15 s, read timeout 20 s**. Items older than **48 hours** are dropped at ingest; the gist is capped at **900 characters**.
3. **The silence budget: 10 seconds without progress closes the pile** (`GATHER_SILENCE_MS`). Progress means bytes arriving or a feed landing *or failing* — either restarts the clock. A feed still downloading is never cut. A straggler past the close contributes nothing to this gather; its thread ends on its own timeouts.
4. The merged pile: cross-feed, freshest-first, duplicates by link removed. Then — the 4.0 order — **the told are dropped before the cap**, using the book's read-only lookup. Then the cap: **12 stories, at most 4 from any one source**.
5. The pile stocks the carry under the target's name and the walk (step C5) draws on it.

A gather cannot hang. Its worst case is bounded by the silence budget plus one feed's timeouts, and it can return empty or thin without anything being broken.

### E. The write — `Writer.writeSegment` / `callLanes` (Writer:251, 320)

1. The prompt is assembled: the task (opening / bulletin / story, with the sign-in rule on a subject change) and the source items as facts.
2. **The lanes, in standing order**, each skipped if its key is absent (a key of eight characters or fewer counts as absent):
   1. **NVIDIA** — `nvidia/nemotron-3-ultra-550b-a55b`, reasoning off (`reasoning_budget: 0`)
   2. **Groq** — `openai/gpt-oss-120b`, `reasoning_effort: "low"`
   3. **OpenRouter** — `nvidia/nemotron-3-ultra-550b-a55b:free`
   
   Request: streamed, **max_tokens 3,200, temperature 0.7**.
3. **One lane's leash:** the exchange runs on a worker thread under supervision. **Ten seconds of silence** — no first byte within ten seconds of the call starting, or a ten-second gap between bytes — **abandons the lane** (`SILENCE_BUDGET_MS`; the supervisor polls every 100 ms). Inside the exchange: **connect timeout 10 s, read timeout 90 s** as the outer backstop.
4. A lane's answer counts only if it carries **at least 40 words**. A too-short or failed lane passes to the next. All lanes failing returns null (step C8).
5. **The short-write retry:** if the winning text falls more than 40 words under the band's floor, the lanes are called **a second full time** with a rewrite instruction; a null retry keeps the original short text.
6. Edge guard: a greeting first sentence is stripped from non-opening segments; a sign-off last sentence is stripped from all. The body is never touched.

Worst case for one write attempt: three lanes × (silence budget or 90-second backstop), ×2 for the retry — minutes, all of it inside step C, all of it invisible behind the pill (§4).

### F. The block and the buffer — `Blocks` (Blocks:163, 527)

1. A block holds **ten** segments (`BLOCK_SIZE`). Production fills one block at a time, one block ahead of the speaker, and never writes into the block that is playing.
2. **The feed:** when the buffer stands empty, it takes **three** segments (`FEED_SIZE`) from the top of the in-turn block — the steered topic's block while a steer stands over stories, otherwise the first block holding stories in turn order. A block holding two feeds two; **a short batch plays short — nothing completes it.** A feed that moved a story becomes the turn anchor and **wipes the dry marks**.
3. A steer sets the playing block down: its unplayed segments return to the **head** of their own blocks, ahead of anything produced since; the current story always finishes.

### G. Speaking — two paths

**The device voice — `pump()` (PlaybackService:828).** The speaker takes the buffer's next segment and speaks it; each finished utterance calls `pump()` again. On an empty take: pill = **GATHERING** (or SETUP NEEDED if no lane is keyed), a re-check is posted at **1.5 seconds**, and if the dry spell passes **25 seconds** the bridge line is spoken once ("the bridge line is made, not taken") and the status flips to ON AIR for its duration.

**Phonon — `genLoop` / `playLoop` (PlaybackService:913, 1071).** Two threads:
- The generation loop takes the next text (same take, same 25-second bridge rule, made not taken), renders it ahead into a **one-slot** audio queue, and waits — indefinitely, on the change signal, not a timer — when there is nothing to render or speech is paused. A segment rendered before a steer is set aside by its stamp and never speaks.
- The player drains the queue to the audio track in 8,192-byte writes, publishing the face's mouth level from the **playback head** — what is sounding now. A write error is counted; **three in a row** (`WRITE_ERROR_LIMIT`) abandons the item. Paused, both loops sleep in 200 ms checks.
- Rendering: 24 kHz mono PCM from the on-device model; the raw Writer text goes in as written (Phonon normalises numbers herself; the device path expands numbers at its own speak site).
- If Phonon fails to come up or falls over mid-run, the run falls back to the device voice and the corner reports it. On a fresh install the engine preference defaults to the **device voice**; Phonon is a drawer pick.

**Hold music** runs under neither path's voice: one embedded track, only while gathering or writing, never under speech, fading as the voice comes in. Its ticker reposts every **80 ms** while armed and parks in the steady states.

### H. Press stop — `shutdownEngine()` (PlaybackService:632)

1. **The epoch advances first** — every loop of the run is sentenced at once, whether its interrupt lands now or later. Then the interrupts: writer, generation, player.
2. Pill = **OFF AIR**. The slate wipes again: blocks and carry emptied, in memory, with no store to save to. **A stop throws written stories away.** The book keeps what was told.
3. The voice engine is shut down (device TTS stopped and released), focus abandoned, the music released.

A stop → play pair is therefore mechanically a first start in every respect except one: **the book remembers.**

## 3 · Every timing in the machine

| Bound | Value | Where |
|---|---|---|
| Join on stop/start — writer thread | 1,200 ms | startEngine |
| Join — generation / player threads | 600 ms each | startEngine |
| Writer loop idle poll (all full / all dry) | 10 s | WRITER_POLL_MS |
| Writer loop sleep after a null write | 10 s | produceOne:1831 |
| Lane-key re-check | every 45 s | writerLoop head |
| Gather silence budget | 10 s without progress | Scout |
| Feed connect / read timeouts | 15 s / 20 s | Scout fetch |
| Story age limit at ingest | 48 h | Scout |
| Gist cap | 900 chars | Scout |
| Pile cap | 12 stories, ≤4 per source | Scout |
| Lane silence budget (first byte / between bytes) | 10 s | Writer |
| Lane connect / read timeouts | 10 s / 90 s | Writer |
| Lane supervisor poll | 100 ms | Writer |
| Minimum words for a lane answer to count | 40 | Writer |
| Word band (default) | 150–190 | Writer / Programme |
| Block size / buffer feed | 10 / 3 | Blocks |
| Speaker re-check on empty (device path) | 1.5 s | pump |
| Bridge line after a dry spell | 25 s | pump / nextSpeechText |
| Audio write-error limit (Phonon player) | 3 in a row | playLoop |
| Music ticker while armed | 80 ms | PlaybackService |

## 4 · The pill, honestly

The pill has one word for at least five different states. **GATHERING is set by:**

1. `startEngine` — every start, before anything has happened.
2. `produceOne` — whenever a production cycle begins with the blocks empty, including every cycle of a starving run.
3. `pump` (device voice) — whenever the speaker takes and finds the buffer empty.
4. `nextSpeechText` (Phonon) — the same empty take on the voice path.
5. `resumeSpeech` — on resume, when the blocks are empty and Phonon is not active.

And **WRITING is never set during the opening cycle** (step C6): the first write of every run — gather, book, and the whole lane attempt, however long the lanes take — displays as GATHERING from first to last.

So the pill means exactly this and no more: *the buffer is empty and nothing is speaking.* It cannot say whether she is fetching, being refused by the book, or waiting on a lane. **WRITER WAITING** exists and means one thing — a write attempt ended with every lane returning nothing — and it shows for the 10 seconds of that cycle's sleep before the loop comes round to GATHERING again.

## 5 · Where the flow can circle forever without breaking

No loop in this machine can deadlock: every wait is bounded, polled, or signalled, and the writer loop re-hears every topic at every cycle turn. A permanent GATHERING is therefore never a lock. It is a **starvation loop** — a cycle that completes correctly, yields nothing, and repeats. The flow has exactly three places where a cycle can yield nothing forever:

1. **The book (step C5 / D4).** The feeds bring today's stories; the book has told them; the told are dropped before the cap and validate refuses the rest. The cycle gathers, refuses, marks dry, and — at the cycle turn — re-hears the same feeds with the same book. Nothing changes until a feed publishes something untold. This starvation **cannot occur on a first-ever start** (empty book) and **grows likelier with every story told**, because the book is the one thing a stop does not wipe. On Ben's phone the book stands past 245 told.
2. **The lanes (step E).** Every lane returns nothing — refused, throttled, unreachable, or answering under 40 words — every cycle. The cycle's shape: gather (bounded), walk (passes), write attempt (up to minutes), WRITER WAITING for 10 s, GATHERING again. From the listener's seat this reads as GATHERING without end. For this to be the cause, all three lanes must fail together, every time — which needs either a shared fault beneath them (the connection, the one keys file all three read) or a shared refusal.
3. **The gather itself (step D).** The feeds yield nothing the strand keeps — a name-only topic whose word appears in no current headline, or feeds that never land inside the silence budget in that place. The cycle is fruitless before the book and before the lanes. In a fresh room with an empty book, this and the lanes are the only two suspects the flow allows.

A fourth candidate is cleared by the flow: a previous run's ghost thread (step A2) cannot starve the new run — the epoch sentences it and its write drops at the stale doors (step C7).

## 6 · What the flow cannot tell us

- **Why a lane failed.** The lane exchange discards error bodies by design; a refusal, a rate limit, and a dead network all arrive at the cycle as the same nothing. (NVIDIA's unexplained HTTP 400 lives in this blind spot.)
- **Which starvation is running.** The pill's single word (§4) and the absence of any stage readout mean a book-starvation, a lane-starvation, and a gather-starvation are indistinguishable from the face. HISTORY separates only one thing: it climbs at write time, so a frozen HISTORY with a live station means no write has landed — it cannot say where the cycle is dying.
- **The room's share.** The flow is identical on the phone and in a test room; the feeds, the lanes, and the network beneath them are not. A stall observed in one place does not convict the same step in the other.

*End of paper. Read from the code, 2026-12-19. The WasmDroid room test dispatched the same evening is the behavioural observation this paper frames; no fix is proposed here.*
