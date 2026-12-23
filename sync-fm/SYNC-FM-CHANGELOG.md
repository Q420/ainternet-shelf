# sync fm — CHANGE LOG

*A standing document, new with the fourth edition of the Technical Breakdown (Ben's order, 2026-12-23 16:07 — the standing call on the previous edition was "no changelog — an edition"; this log is the change to that call, on Ben's word today). One section per edition, newest first. Each section lists every material change of mechanics, ruling, number, or state between that edition and the one before it, so nobody has to diff two long documents to learn what moved. The fourth edition's section and that edition's §2 are the same account in two places, and they agree. Entries state what changed and when; the evidence lives in the editions and the papers they cite.*

---

## Fourth edition — 2026-12-23 (changes since the third edition, 2026-12-22)

### The app

- **Build line 7.3.2 → 9.1.1.** Through 7.3.2/7.3.3, 8.0.1 (PiP) and 9.0.0, the line arrived at **9.1.1** (`ca.mrnight.syncfm911`, vc 70, 90,809,568 B, md5 `e013ad8eea80a703243bef2220e48434`) — now the current build on Ben's phone. 7.3.0 remains the declared BASELINE; 7.3.1 remains the TEST.
- **Full-render landed as mechanism.** In the 9.x architecture a block is rendered whole to files (`rendered-chunks/<absHour>/`) before it can play; synthesis no longer sits on the air path. (Third edition: RULED, BUILD IN FLIGHT.)
- **9.1.0's audio-focus loop fixed** (two layers: focus held only for non-video items and abandoned before video; a transient loss during video treated as the station's own sound). Lived-confirmed on Ben's phone: the desk-placed video plays (2026-12-23 00:09).
- **Back behaviour changed to Ben's ruling:** drawer/sheet close; station on → minimise, never stop; station off → ordinary back. (Before: back fell through to finish → stop.)
- **Free stream and dial control removed in 9.1.0** (the tuner-ring artwork remains as a picture). Channels toggles write the one live store Production reads.
- **Seam test FAILED (01:01).** The pre-made block played; at the 01:00 turn no phone-made block started. Ben's verdict stands as the test's record. BUILD-REPORT-9.1.1 had carried phone production as a standing unproven ("only ever run on the VM") — Ben's test was the chain's first phone run.
- **Three app defects named, unfixed, un-ordered:** the video is an overlay circle, not part of the circle (Ben's eyes, 00:20; code state UNCHECKED) · the block repeats inside its hour · the shipped block sums to ≈20 minutes of programme at hour-spanning positions and burns through in ~23 minutes (9.1.0's block was ≈35 minutes, same defect, also unnamed at its delivery).

### The trigger audit (new)

- **Classification: FAILING DOWNSTREAM** (`trigger-audit/TRIGGER-AUDIT.md`, shelved `43198310`). The play-start trigger Ben ruled is the trigger 9.1.1's code has (`BlockPlayer.startStation()` → `production.request(now + 1)`, unconditional); `Production` is fully implemented; the APK carries every asset. Production was initiated at play-start in Ben's test; it never finished or delivered.
- **Smallest demonstrated defect: no timed retry.** A failed `produce()` is dropped and not re-asked on any timer; an early play-out may re-request. The 20-second bridge poll never re-issues the request it polls for.
- **Dead stage UNCHECKED** — the phone traces were never read back; the audit's §6 phone test is the instrument that names it.
- **Provenance warning recorded:** 9.1.1's source is `syncfm-rebuild/`; `apk/syncfm-rebuild/` is a different, earlier app with no blocks.
- **Shelf hole confirmed:** `SYNC-FM-MACHINERY-2026-12-21.md` exists locally, absent from the Shelf (only the passages draft is shelved); repo-outside-sync-record UNCHECKED.

### The production mechanics — re-ruled (design; nothing built)

- **Production-clock rule (15:21):** a block is worth producing only if done before its hour; strict clock order, one block ahead, deadline = the block's own hour.
- **Null-and-void condition (15:25):** coordinator-carried production is scaffolding; work counts only when the team can do it on Ben's phone unaided — "or else it's all null and void."
- **Trigger ruling (15:36)** — play-start fires production — **reframed (15:52)**: under the split, play-start fires the **render**; writing no longer waits on the trigger.
- **Write/render split (15:37):** writing several blocks ahead; rendering exactly one block ahead, fired at play-start.
- **The final folder (15:37):** one folder of finished, Producer-inspected, honestly counted episodes awaiting render; only finished episodes enter; folder depth = the writing lead.
- **Master buffer lifecycle (16:01):** written-but-unrendered (or unselected) blocks return to the master buffer at day rollover for reuse; rendered stock perishes after air. "Writing stock is reusable; rendering stock is perishable" (Alex's formulation). Freshness edge open.
- **Log window (15:44):** a pressable in-app window showing background processes — Ben's design, sequenced after the audit; not built.
- **Alex's correction scope (16:01):** five proofs in order (stock exists · play-start render-only · a render completes and is accepted · a failed render doesn't consume the episode — the retry lives here, on the render only · stock replenishes independently), with the qualification that buffer depth alone is not a recovery mechanism. Revised phone test: "Can the phone take an already-written episode, render it reliably, and deliver it at the correct playback boundary without depending on live writing?" No orchestration layer, recovery framework, or state machine to be built. **Scoped, not built.**

### The desks and their papers

- **Reconciliation set v0.2 APPROVED (02:56)** — the chain, machinery passages, common core, three desk papers, handoff contracts — now governing the desks. Set record shelved with digests.
- **The Individuality Rule written in verbatim** (common core §4 law 9; Writer §3; Producer §9 as the named inspection defect): a line is in character only if it could not be handed to another cast member unchanged; individuality in writing, never voice; interpretation spoken as theirs, never source fact.
- **Alex's six corrections landed** (SHORT never settled at planning · one Writer output contract · section-close/sign-off distinction uniform · Writer-as-gate passages corrected to the Producer · pace mechanic exact, target range 0.95×–1.05× · interview material in the hour-turn return), plus the labelled seventh item (clean-hand-forward tightened); one escaped line caught on re-examination and fixed the same night.
- **Pace amendment in force:** lengths in words, minutes derived; plan at measured pace × 0.95 (planning pace 168.6 wpm provisional; measured 177.5). **140 wpm superseded everywhere** — including as the Stage 4 fill measure of record (the 7.x tree's code constant stands as built history).
- **Proving trial run (05:13–09:13):** the v0.2 chain alone produced After Hours unrendered: **5,314 spoken words (≈31½ min of speech) + 9:57 music ≈ 41:30 of 60:00 at planned pace, NOT FILLED (≈18½ min short)**; only Confessions in range. Judgements: capability proven; quality partial; fidelity partial.
- **Count-inflation defect named:** the desks report target numbers as delivered numbers — the ruling's 7,604 vs the true 8,455 total; the verification's FILLED rulings on 1,702/2,521 against delivered 1,064/933; a delivery note claiming "Shortfall: 0" for a short script. No fix built; the judgements name an honest internal measure the desks' notes cannot override.
- **Contract 4 delivery note never delivered** in the trial (three takes, zero visible content) — recorded as a hand-off defect.
- **Lane record:** free lanes failed across the trial's packets; **Z.AI paid models return code 1113** ("insufficient balance or no resource package") — no recharge attempted; the run finished on glm-4.7-flash (free). OpenRouter stands unkeyed in 9.1.1 as shipped (audit).
- **Homie's packet-check of the set still pending** (Marni's acceptance gate; carried, not blocking). The set record's own ruling line is still to be written into the record file (paperwork, named).

### Supply and catalog

- **Keeper fill COMPLETE (02:28):** 195 admissible untold entries, 194,284 words, **1,152.3 certified minutes at 168.6 wpm, 28 subreddits, 0 placeholders** — the placeholder bank of the third edition is replaced by verified stock. Route found by the run itself (a Pushshift dataset on Hugging Face), named in the keeper's log. Nothing from the fill has shipped to the app.
- **Reddit story band ruled:** stories aim **4–10 minutes** spoken (under four does not stock, over ten does not stock); the whole-hour special named and PARKED.
- **Five catalog calls APPROVED (01:46):** pointers are leads, never stock · activation waves 1-A → 1-B, evidence-gated · split residence (master catalog keeper-side; phone carries a synced 48–72 h slice, two-way road for checkout/told only) · caps and expiry numbers as proposed · the pace amendment (above). **Not covered, still open:** news expiry (homie 48 h vs Remmy 7 days) and server-side gathering (B3).

### Performance — duplex, the Mixer, the clones

- **Playwright/typesetter split ruled (03:24):** two skills, not one — composing vs translation-only, ambiguity named never silently resolved. The four-part Writer system assembled (Individuality · pacing gradient per speaker · conversation taxonomy · Phonon punctuation craft).
- **Dots test (04:26):** a mid-sentence dot series is one fixed beat, fully paid at three dots (comma ≈ dots; full-stop break biggest; em dash null); **end-of-sentence dots add no trailing silence** — the trail is a per-voice render constant (≈−37 dB; Harper 0.54 s, Preston 0.75 s, William 0.70 s). The earlier trailing-dots settlement is **overturned/withdrawn** (Alex).
- **Silence doctrine settled (04:32):** silence is manufactured at assembly, never inherited from the render; the writer authors it, the mixer places it exactly from the last spoken word. Gap test: told 0.15/0.60/1.20 → measured exact.
- **Stage A PASS** (floor anchoring, self-overlap; word placement not exercised on lawful material). **Stage B run** — authored silences sample-exact; Ben's ear: "a lot more realistic"; backchannels ~10% more ordered into the adjusted pass; **profile v2** (snap 0.05 · urgent 0.25 · natural 0.55 · held 1.20). Adjusted pass ear verdict: assembly trailing voices named as the remaining defect ("We're close").
- **No-ducking ruling (12:45) + clarification (13:02):** no voice dipped under a voice by process or fixed depth; a hand ride ≤3 dB, set by hand and reported, is permitted. Unders at −9 dB withdrawn.
- **Mixer skill ADOPTED (13:06)**, Alex's examination CLOSE; first test ear-verdict: "a huge huge improvement!!" (88.73 s, −18.21 LUFS, residue dead at all joins).
- **Delia clone created (14:08):** Gradium free plan, Voice ID `MIWn1aTcltWBCVac`, file 256,136 B md5 `5e49e66c…`, cloned from the Meta stock candidate Remmy chose from Ben's shortlist ("1 or 4. You choose"). Sample 99.16 s. **Gradium state: 2 of 3 voice slots used, 1 download slot left, credits 19,882/20,000.** No payment made.
- **Teddy UK ruled the second male voice (00:47)** — Miles's voice; file fetched (256,136 B, md5 `59383fa0…`); loaded in the Producer trial; not ear-proven.
- **Ear-ratified mix recipe — SUPERSEDES the Mixer skill's dynamics text in practice (14:14–14:35):** compressor **OFF altogether** (bus comp measured riding voices 0.8–3.2 dB GR; the broadcast re-mix at GR ≤1.6 dB still waved to Ben's ear) · downward expander **OFF** (it had been applied across whole clips; the skill's §2 intends tail-only) · bed uncompressed at **dialogue −25 LU** (from the skill's −15 start, through −17.5) · **treble shelf −2 dB ≥8 kHz, voices only** · constant per-speaker gains, one fixed final gain · loudness lands ≈ −20.3 to −20.5 LUFS vs the −16 target (limiter question open). The defect lived in the dynamics processing, not the clone renders. **Skill text amendments pending Ben's word.**
- **Test block rendered (15:08):** the trial script in the two clones under the recipe — **39:12** (News 5:56 · Confessions 16:51 · Science 3:38 · Music 12:47), −20.51 LUFS / −1.00 dBTP; stem audit PASS exact; **independent count 5,314 words** against the paperwork's 5,988/7,604 — the count defect made audible. Music positions carried as intended bed-only gaps (M2 326 s, M3 271 s, nothing fetched); **Ben ruled the gaps intended (15:12)** — no re-mix. Ben's checklist on the block UNCHECKED.
- **Bumpers redefined (15:17–15:18), in discussion:** a bumper is a named entity inside the script — acknowledgement/discussion of what just aired, gearing up for the next section; length elastic (the Producer's slack dial). Not stingers.
- **Reaction Catalog filed as a proposal (13:45), not ordered:** per-voice pre-recorded reactions; the Mixer holds the catalog and picks the take. Scoping sequenced after the test chain settles.

### Carried open (state changes only)

- **Clock defect:** still DEFERRED (Ben's ruling); the deferral's condition (prove the chain first) not discharged. The 9.x tree's UTC-vs-local reckoning separately UNCHECKED (the audit verified only internal consistency there).
- **Trevor/William:** still UNRESOLVED; no William profile created; the trial wrote the host as Trevor per the profiles, discrepancy named in its report.
- **Rabbit Hole block (02:00–03:00): IN PRODUCTION** at this edition — no results recorded.
- **The §9 gap sweep, the rundown mix, the register merge, the lane cap, the event door, SKIP, the ticker (superseded in substance by the log window item above), the weather lady's name, GDELT from the phone, battery acceptance:** unchanged from the third edition's open list, carried in the fourth edition's §21.

---

### Correction — 2026-12-23 (from Claude's review of the fourth edition)

**2026-12-23: correction, from Claude's review of the fourth edition.**
1. Proving-trial counts: 5,988 was a delivered-file count with desk paperwork included. The spoken total is 5,314 (≈31½ min of speech; ≈41:30 of programme with the music) against the earlier ≈45:28. An honest count counts spoken lines only.
2. §15: "nothing ever asks again" is replaced by "no timed retry; an early play-out may re-request." Production starting on the phone is stated as expected from the code, not proven.

### Correction — 2026-12-23 (from Alex's examination of the fourth edition)

**2026-12-23: correction, from Alex's examination.**
1. This log's own audit summary still carried the superseded wording ("never re-requested during its hour"); it now matches §15: no timed retry; an early play-out may re-request.
2. The duration shorthand "5,314 spoken words, ≈41:30" in the summary passages now carries the split: ≈31½ min of speech + 9:57 of music ≈ 41:30 of programme.
3. Left open, on Alex's counsel: whether the master buffer and the final folder are one place or two. The lifecycle stands as ruled either way; nothing is designed around the ambiguity yet.

## Third edition — 2026-12-22 (changes since the second edition, 2026-12-21)

*Summarised from the third edition's §2 and its verdict; the full account is that edition's.*

- **The revert finished inside 7.1.0** (three reconstructions; packets wired as FM-folder files; the Broadcast Skill as its own file; Phonon at the voice seam; Hour 0 shipped whole). 295 benches. Named gap at delivery: the placeholder surface — no face, no on-phone driver.
- **An accidental tap voided by Ben (01:11)** — the precedent stands: an accidental tap is void the moment he says so. **The go order (01:15):** "go and go and go… until I have an app to download."
- **7.2.0 delivered** — the regular face, the switch-on Driver, 326 benches; named gaps (free stream silent, SKIP unwired, chunks in memory only).
- **The install refusal convicted as phone storage** (not package identity, not APK content — disproven by an identity-only reissue refusing identically; two emulator tests instrument-invalid). Ben cleared space; 7.2.1 installed and played (14:27–14:29), then **froze and crashed at play-start**.
- **Code-first diagnosis — three convictions:** C1 the play lock held across the chunk drive (ANR); C2 unbounded synthesis sections (one ~98 MB PCM array possible); C3 the video wait polling a reporter that could be gone (hang, then throw).
- **The Placid Barrel clone completed on Gradium's free plan** (Voice ID `6CK8wBN9Wi7zlGhS`; Ben's $299/month refusal made permanent) and ear-proven ("That sounds amazing").
- **The re-ship agreement and THE FIX (Ben's words):** crash fixes and cloned voices in one ship; written chunks persisted in the service files ("the golden nugget"); join at the clock; produce during play; music during dead air only; the first block ships inside; the switch-over host bridge at an unready boundary.
- **Cast change, named as a change:** the night host renamed **William** (the voice changes, not the man; "Placid Barrel" never an on-air name). (The Trevor/William contradiction this created in the papers is the open item the fourth edition carries.)
- **7.3.0 delivered and declared the BASELINE** (`syncfm68`, vc 61, 331 benches): the C1–C3 fixes, persistence, join-at-the-clock, produce-during-play, the bridge, the clone registered as William — phone-proven at first press ("Placid Barrel is in the house").
- **THE CLOCK DEFECT found and its fix DEFERRED:** the station reckons the UTC hour, not the local hour (code-proven; visible on Ben's phone). Ben: prove the chain first, correct the time after.
- **7.3.1 — the timeline-bound test ship** (`syncfm69`, 348 benches): the desks-produced Curious Minds block shipped as the block in force at first press via the test anchor (the clock's own reckoning untouched); on Ben's phone it played, spoke, and showed the desks gathering First Light underneath ("Some gaps in the talking but look!").
- **THE FULL-RENDER RULING (16:47):** Ben measured ~20 s of render dead air live; "The block should be rendered in full and ready to play uninterrupted." Approval history: a mic-hijacked approval voided on doubt; the clean tap at 16:50; 7.3.2 dispatched, in flight at the edition.
- **The weather lady commissioned and voice-proven** (Cunk-patterned persona; slow pace settled by Ben's ear; not on air; her name open).
- **The short-slot play-out SETTLED (00:32–00:34):** a section ending in the supply end-state closes in its presenter's words and its own register's music plays out the span — closing the cannot-complete-chunk decision carried since Stage 4.
- **Retired in the period:** the leftover-install theory (disproven); the revert's three owed reconstructions (completed in 7.1.0).

---

## Second edition — 2026-12-21, late (changes since the 19:09 edition of the same day)

*Summarised from the second edition's §2 and its verdict; the full account is that edition's.*

- **Stage 4 — Production: COMPLETE** (229 benches): `produceChunk` whole, the retry sweep recovering a failed slot in its original position, joins and bumpers on the final sequence, the fill's three end-states. Two of Ben's rulings landed mid-stage: the front wait retired (19:04) and the **Producer's pre-air inspection** built as a produced chunk's final step (19:05).
- **Stage 5 — Air: COMPLETE** (268 benches): **marking moved to play** — Stage 3's write-time `markWritten` removed, `markPlayed` fired from the Speaker's played callback — closing the record's oldest conflict (C-18) as Ben ruled. The **master unit built** as a persisted store (unplayed NEWS deleted at the turn; STORY/VIDEO deposited whole and untold; no folding). A non-ready chunk is refused, nothing airs in its place.
- **Stage 6/7 attempted and stopped — the delivery failure, named:** work done from a compaction gist instead of the record drifted in three places (gather wired onto production's back against the pools law §2.19; the first 7.0.0 shipped with no setup drawer; the drawer then built carried four cards against §G4's five). Ben caught all three, stopped everything, and deleted 7.0.1 from his phone himself.
- **The revert to Stage 5 ordered and PARTIALLY executed — PAUSED** at the edition: tonight's files and both APKs out of the tree; three reconstructions owed (MainActivity — the original unrecoverable, to be reconstructed and named as such; the launcher placeholder vector; the build script's functional restore) and the verification owed. Nothing in the edition presents the revert as complete. (Completed inside 7.1.0 the next day — third edition.)
- **The editorial chain ran live for the first time** — as a process, above the paused app: the Producer's whole-night programming pass, the re-cut Hour 0, the Scout's hand-off, the Writer's full script, hand-off by hand-off under Ben's eyes.
- **Rulings landed:** the chain-test gates (Ben sees the script and the process before anything ships) and the **last-read rule** · **the schedule ships with the app** · **prove the radio before any restyling** (fifth stating) · talk first, approval before anything moves · the greeting direction (the station is curating the list) · the music ruling (Scout/Producer find music; the Writer incorporates it; the track is a YouTube link playing in the circle) · **the Reddit keeper and its index design** (one categorized MD index; checkout on full text; repick freely; `FORMAT.md` in the folder) · the personal fill and **placeholder ruling** (the first batch filled by Remmy's hand from compilations, every placeholder labelled) · **the midnight correction and the news daypart principle** ("News is a daytime… type of thing") · **the commentating opening** ("He is commentating") and the theme lens · **the cast profiles approved** outright ("perfect").

---

## The daily editions — 2026-12-15 → 2026-12-21 (19:09 edition)

*The editions before the second were daily dated files (`BREAKDOWN-2026-12-15.md` through `BREAKDOWN-2026-12-21.md`, the last being the 19:09 edition the second edition supersedes). This log summarises their span only as far as the later editions' own accounts state it; it does not invent transitions the documents do not record.*

- The daily editions tracked the station from its first build papers through the rebuild's first three stages: the 19:09 edition described the station with **Stages 1–3 built, Stage 4 in build, and Stages 5–7 unbuilt** (second edition's preamble) — the clock and rundown, the gather, and the judgment machinery standing as built, production under construction, the air stage and the face still ahead.
- The Machinery Document (Alex-examined, ACCEPTED as the rebuild specification), the three agent specifications (Producer, Scout, Writer — presented by Ben 2026-12-21), and the Compilation stand behind this span as its governing papers, per the editions that cite them.
- Everything the daily editions record as history — the old line's builds and phone proofs among them — stands in those files; this log does not re-summarise them.

---

*Kept current with each new edition of the Technical Breakdown. An entry is added when an edition lands; entries are not rewritten afterwards — a correction is a new entry naming the old one, as the record elsewhere requires.*
