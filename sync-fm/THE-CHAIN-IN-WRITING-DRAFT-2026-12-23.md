# sync fm — THE CHAIN IN WRITING (RECONCILED DRAFT)

**Version identity:** RECONCILIATION DRAFT 2026-12-23 · v0.2 · digest recorded in RECONCILIATION-SET-RECORD-2026-12-23.md.
**Status:** DRAFT. This draft supersedes nothing until Ben rules on the reconciled set. The standing text remains THE-CHAIN-IN-WRITING-2026-12-22.md.
**Basis:** SCOPE-DESK-PAPERS-RECONCILIATION-2026-12-23 (Ben's approval, 2026-12-23 02:14–02:15), phase 1. Every change from the 2026-12-22 text is named in the CHANGELOG at the end of this file, with its authority. Both of the scope's aims are held in every change: restoring the desks' ability to write the next block, and lifting the quality of what they write.

The station's machinery, stage by stage, in plain words. Where the record has not settled a point, the gap is named at the end — nothing below invents past it.

## 1 · The schedule — ships inside the app

The station's day is 24 named chunks — Overnight from midnight to
noon, Daylight from noon to midnight. Each chunk is a set of slots
at fixed minutes. The schedule ships inside the app; it is not
fetched. ProgrammeClock picks the current chunk from the phone's
LOCAL hour.

## 2 · Supply — the keepers and the catalog

The station does not fetch at production time. Its supply is
stocked ahead of need, by keepers, into one catalog — the desks'
own little internet: a walled, stocked, indexed universe instead
of the open web.

Two registers describe the supply. The **source registry** holds
every source the station draws on: its route in, its terms and
rights basis, its pacing, its fragility, its health, the keeper
who keeps it, and the wave it was activated in. The **item
catalog** holds what the keepers have stocked: tellings with
their full text, each carrying its canonical ID and a digest of
the stocked text pinned to it.

Keeping is split by retrieval mechanics, not piled on one desk.
Specialist keepers each gather their own way — a
structured-database keeper (testimony databases such as NUFORC),
a print-archive keeper (Fortean and folklore corpora, historical
newspapers, oral histories, government case files), a voice
keeper (interviews and transcripts), a flow keeper (the feeds and
Asks, which are flow, not stock), and the Reddit keeper, whose
shelves are stocked from a working set of twenty to thirty
subreddits, pulls sorted by top posts. The dead web is a second
wave. A **catalog keeper** — a separate desk with rejection
authority — stands at the catalog gate: nothing stocks that has
not passed gather → verify → class → measure → rights → the
gate.

Every stocked item carries, and never loses:

- its **evidence class** — first-person testimony, corroborated
  report, official record, folklore, or fiction — which travels
  with the item to the air and is never upgraded on the way;
- its **rights state** and terms basis, verified per source
  before stocking. Where a source's terms are silent,
  contradictory, or unclear, the station stocks unless the terms
  clearly forbid it (Ben's ruling: loose) — and the item is
  marked as grey-stocked, findable as such. The rights state
  travels downstream: it reaches the Writer and the production
  stage, it does not disappear at the catalog door;
- its **measured length in words** — lengths are words; minutes
  are derived from them, never the other way round;
- its **completeness state**, its **dedupe key**, and its
  provenance — which keeper stocked it, from which source, by
  which route.

A **pointer** — a listing, a summary, a link without its text —
is a lead, never stock. A lead counts toward nothing. It becomes
stock only when its full text has been lawfully pulled, verified
complete, measured, classed, and passed through the catalog gate.

The catalog is shaped for every source from day one; activation
is sequenced in waves, so the pipeline is proven one retrieval
route at a time before the next joins.

Server-side gathering is named in the Machinery as the
highest-ceiling architecture change. It is **not settled** — it
is Ben's call, and this chain does not build on it.

## 3 · The pools and the stock — a larder beside an archive

Flow and stock are different things, and the papers now keep
them separate.

The **flow pools** hold what the flow keeper brings: the news
pool refreshes three times a day, the bulletin pool runs on a
short cycle, the evergreen pool refreshes weekly. Pool entries
are perishable: a pool entry lives ONE WEEK (Ben, 2026-12-22),
then it is gone. Flow pools are capped — 12 entries, at most 4
from one source, as the standing starting numbers — and stock is
drawn freshest-first.

The **catalog stock** is the deep shelf: durable tellings the
keepers mined ahead of need. Durable tellings carry **no
expiry**. What expires is perishable by kind: pool entries,
checkouts, and leads (a lead dies at 30 days). Testimony and
transcript rights are re-verified every 90 days; public-domain
and government stock carries no expiry, its digest re-checked on
sync.

Whether **news as a class** should live shorter than the
standing one-week pool lifetime is **not settled**: the
examiners disagreed (48 hours against the standing one-week
ruling), Ben's approval of the caps-and-expiry call did not
cover the disagreement, and it stands open at the end of this
document.

The **matrix** is the desks' map of the supply: the forecast of
the next day or two of chunks set against verified stock, cell
by cell — which slots the coming hours need, in which evidence
class, at what length, stocked by which keeper. A cell is
healthy at verified stock of at least three times the next 48
hours' demand and at least ten tellings per length band, with no
source over half a cell. The gap between forecast and stock is
the keepers' work queue, prioritised by how soon production
feels it. The told ledger, the topic vetoes, the three-day
context, and the per-source caps travel with the matrix.

Residence is split. The master catalog and the bank stand
keeper-side. The phone carries a synced production slice — the
index and the stocked text for the next 48 to 72 hours —
digest-checked, versioned whole with rollback; a failed sync
degrades to older stock, never to live-fetching. The phone is
read-only for stock; its only write-back is checkout and told
events, queued offline and reconciled on sync, so the told
ledger never forks.

The phone cannot replenish the catalog itself. Stocking is the
keepers' standing work — supply-keeping does not finish.

## The listener's side — your hand on the station

The station is programme-only. There is no free stream and no
dial (both removed by Ben's ruling, 2026-12-22). The clock
governs.

Topics stand in three states: picked, untouched, vetoed. A veto
drops the topic's standing block the moment it is set. Your picks
and vetoes steer what the desks may programme.

The setup drawer holds five setup cards; card 04 carries the
register count and diagnostics. The all-files grant lives there:
given once, on a fresh install. Until the grant stands, the
register lives in the app's private folder and shelf files do
not come home. The grant is what lets the shelf stand as the
store.

## 4 · The desks — produce one block ahead of air

The Producer plans the block. He reads the schedule — the chunk,
its theme, its slots, their spans — and makes the block's
**slot-by-slot duration plan**: for every slot, its span in
minutes and its target in words. Targets are computed from the
**pace mechanic**: each voice's pace is measured from produced
work, lengths are planned in words, and minutes are derived —
the target count = the assigned voice's measured pace × 0.95
(the planning pace) × the slot's target minutes, and the
target word range runs from 0.95 × to 1.05 × that count. The
0.95 plans as if each voice speaks 5% slower than measured,
erring toward finishing inside the span; minutes are derived
from words at the planning pace, never at the unadjusted
measured pace, so the headroom is taken once, in the pace. A voice's pace is labelled provisional until it has been
trusted by measurement — three produced blocks and 10,000
measured words — and every plan that rests on a provisional pace
says so. There is no universal words-per-minute number anywhere
in the station.

From the plan, the Producer writes the Scout's prompt for that
block — the needs, the kinds allowed, the feel — and may
commission specific content. **The Scout's tasks derive from the
Producer's plan**: the Scout shops for what the plan calls for,
slot by slot.

The Scout shops the catalog and the pools — never the open web
at production time. He checks items out of the catalog: a
checkout carries the item's full text with its evidence class,
rights state, measured words, completeness, and dedupe standing
travelling with it. The keeper's summary travels as a labelled
finding aid; the full text governs. The Scout judges fit and
returns the material whole. The Scout reads the told ledger: a
told item is never supplied again.

The Writer writes the script from the Producer's briefs —
creative in presentation, never in evidence. The brief carries
the slot's target word range, computed by the pace mechanic, so
the Writer writes to words and the minutes take care of
themselves.

Cast interaction lives in the writing: the cast interact with
each other based on the content. A piece with several voices is
ONE piece, written from ONE brief carrying all its characters.
Interactions are never a schedule slot.

Then the gate: Producer Inspection, claim by claim, before air.

A block comes out FILLED — or SHORT ON SUPPLY, or SHORT ON
WRITING, named on the record. SHORT ON SUPPLY is a supply
failure, not a resting state: the keepers' standing work exists
so the condition does not arise, and where it is named it is
named as a failure of the supply, with the search record behind
it. A short slot closes honestly: the presenter closes that
section in words — a section close, never a station sign-off —
and register music plays out the span.

## 5 · Render — synthesis lives here, never on the air path

The whole block is rendered to audio ahead of air — Phonon
voices only. Music and video are NOT rendered: they are YouTube
links, played at air time.

The ready-gate: a block stands ready ONLY when it is rendered in
full — every voice section rendered AND every music and video
link found.

Then the render review gate: **the Producer performs the render
review**, the same desk as inspection (Ben's ruling,
2026-12-22). A block that fails render review does NOT air: it
is rewritten as fast as the desks can, and while they rewrite,
the host fills the time. The face shows the actual failure
reason in plain words.

## 6 · The phone store — syncfm-shelf

Rendered chunks, the two told books, the topics file, and the
phone's synced production slice live in the syncfm-shelf, which
survives the app closing and reinstalling.

Cold start: the app ships with the approved temporary block
inside it, as proof of the machinery. The shipped block never
serves twice — installed for over 24 hours, when that hour comes
round the phone's own production has replaced it.

The eviction rule: a rendered block is kept ONLY UNTIL IT HAS
AIRED (Ben's ruling, 2026-12-22). Once aired, it is evicted.

## 7 · On air

Press play once. The greeting is the block's OPENING SECTION —
switch-on only — and then play joins the current chunk at the
clock's position.

One playback owner: the engine. Voice units are rendered audio
through Phonon. Video and music slots are YouTube standing in
the circle. Every video return waits for the player's OWN ENDED
SIGNAL — the video itself finished — never a timer reckoned from
run length (an ad plays in front; length timing would cut the
song by the ad's length). The carried track has two lawful jobs
only: the dead-air wait, and short-slot play-out. It is never a
programme item.

Pause reaches the engine. The position inside the unit is kept,
and resume continues from where it stopped — "It should resume
the radio station where it was around when I paused it." (Ben,
2026-12-22.)

The face: the mouth moves from voice level — only while a voice
sounds. The phase word comes from the air state — never STANDING
BY over sound. On any failure, the face shows the ACTUAL failure
reason in plain words.

A dead YouTube link at air time is SKIPPED (Ben's ruling,
2026-12-22), and the face shows the reason in plain words.

There is no skip. The programme plays as scheduled (the skip
button was removed altogether, Ben's ruling, 2026-12-22).

## 8 · The seam — while a block plays

While a block plays, the desks write the NEXT block and the
phone renders it. The next block takes the SAME road as every
block — desks, inspection, render, ready-gate, render review,
the store — never around the gates.

At the hour's turn, the ready block plays — no wait, no press.
The next chunk initiates itself: the engine starts it at its
top.

If the next block is NOT ready at its hour, the host bridge: the
host talks until the next chunk is ready to start. No dead air
at the boundary, and the face shows the reason.

## 9 · The registers and the ledger — written at air, read by the desks

Two books, not one. The Producer's Book records told news and
stories. The Programme Register records told bank and video
material. Beside them, a three-day context: rolling theme
coverage. The two books do not catch each other's repeats.
Together the books are the station's **told ledger** — the one
record the catalog's checkout reads, so an item's life is
tracked in one place even though the books stay two.

An item is written to its book at air, when it finishes playing.
Told means expired: a played item never airs again — in catalog
terms it stands **aired**, terminal. The Scout and the pools
read the books, so "never again" actually holds.

An item's catalog life runs: quarantined → stocked → checked
out → aired, with rejected (reasons kept) and superseded
standing beside the road. A checkout expires if the block it was
drawn for passes without it.

What never played is settled at the turn: unplayed NEWS is
deleted at the turn; unplayed STORY, VIDEO, and INTERVIEW
material returns to supply as UNTOLD (Ben's ruling,
2026-12-22; interview material carries the same treatment as
the common core's master-unit entry, §5, already states) —
back into the catalog stock or the master unit, available to a
later block, never counted as told.

## Named open — the record has not settled these

Left named rather than invented:

1. **News expiry.** Whether news as a class lives shorter than
   the standing one-week pool lifetime (48 hours was proposed
   against the standing ruling). Ben's approval of the
   caps-and-expiry call did not cover this disagreement. Ben
   settles.
2. **Server-side gathering** (Machinery B3). The highest-ceiling
   architecture change; Ben's call, not settled into this
   machine.
3. Pause against the hour's turn, and an item overrunning the
   turn.
4. Which pool holds YouTube links.
5. Inspection findings the reconciliation note listed as
   unadopted (cast names, bumpers and links, the dark form,
   retry position, the fill measure, the OFF law, the intake
   door, air-prohibition gates, and others) — neither drawn nor
   silently dropped, for the scope or Ben to adopt or drop.

Settled since the 2026-12-22 text, and so removed from this
list: the failed-render-review road (item 1 there — rewrite
while the host fills, Ben 2026-12-22); the dead-link road (item
2 — skipped, reason on the face); the eviction specifics (item
3 — kept only until aired); render review's performer (item 7 —
the Producer); UNTOLD re-entry (item 8 — story and video return
as untold). The one-week lifetime (old item 4) stands as Ben
ruled it for pool entries, with durable tellings carrying no
expiry under the approved caps-and-expiry call; only the
news-class question inside it remains open, as item 1 above.

---

## CHANGELOG — every change from THE-CHAIN-IN-WRITING-2026-12-22, with its authority

Aim tags: [ABILITY] restores the desks' ability to write the next block · [QUALITY] lifts the quality of the output · [BOTH].

1. **Header and status.** New draft identity; the 2026-12-22 text stands until Ben rules. Authority: the reconciliation scope's discipline (drafts as new files; the set recorded). [BOTH — the set stays examinable.]
2. **§1 — the stale UTC parenthetical removed; local hour stated plain.** The 2026-12-22 text carried "(Scoped fix… the code today reckons UTC)"; the rebuild settled the clock to the phone's local hour. Authority: the settled chain record of 2026-12-22 (gap list item 1: clock UTC→local, fixed in the rebuild). [ABILITY]
3. **§2 rewritten whole — gather becomes supply: keepers, the source registry, the item catalog, the catalog gate, the catalog keeper with rejection authority.** Authority: Ben's catalog direction, 2026-12-23 01:16–01:17 ("use every single source… outline a catalog… the same philosophy as the Reddit folder for everything… a few specialized agents"); the joint catalog outline (homie + Remmy), 2026-12-23 01:21; homie's brainstorm naming the missing class (deep stock, mining not subscribing), 2026-12-23 01:14. [BOTH — the desks shop a stocked catalog instead of a feed pile; evidence and rights travel with every item.]
4. **§2 — evidence class named and made to travel, never upgraded.** Authority: the joint outline's disciplines, 2026-12-23 01:21; homie's brainstorm, 2026-12-23 01:14. [QUALITY]
5. **§2 — rights state verified per source, carried downstream; grey-middle sources stock unless clearly forbidden, marked grey-stocked.** Authority: Ben's rights ruling, 2026-12-23 01:30 ("I'd say loose"); Alex's examination, 2026-12-23 02:12 (the rights state must not disappear when material reaches the Writer or production). [BOTH]
6. **§2 — a pointer is a lead, never stock; conversion only on lawful full text through the gate.** Authority: the five calls, call 1, approved by Ben 2026-12-23 01:46. [QUALITY]
7. **§2 — the Reddit keeper's working set: twenty to thirty subreddits, pulls sorted by top posts.** Authority: Ben's rulings, 2026-12-23 01:51–01:52 ("Six isn't enough either" / "20 30" / sorting by top posts; widened in the running fill, a little wider still on the keeper's judgment with every addition named). [ABILITY — supply depth the slots actually draw on.]
8. **§2 — activation in waves; the catalog shaped for every source from day one.** Authority: the five calls, call 2, approved 2026-12-23 01:46. [ABILITY]
9. **§2 — server-side gathering named open, not built on.** Authority: Machinery §B3's standing stance; the five-calls delivery of 2026-12-23 01:27 (never part of the recommendation); Alex, 2026-12-23 02:12 (kept separate). No change of substance — carried and named, per the scope's hard rule. [—]
10. **§3 rewritten — flow pools and catalog stock separated; expiry belongs on pools, checkouts, and leads, never on durable tellings; flow caps 12 / ≤4 per source as standing starting numbers; leads die at 30 days; testimony/transcript rights re-verified at 90 days; public-domain and government stock unexpired, digest re-checked on sync.** Authority: the five calls, call 4 (shape and numbers), approved by Ben 2026-12-23 01:46; the one-week pool lifetime itself is Ben's ruling, 2026-12-22 20:17, and stands. [BOTH]
11. **§3 — the matrix written in: demand against verified stock, cell thresholds (≥3× next-48-hours demand, ≥10 tellings per length band, no source over half a cell), the gap as the keepers' work queue.** Authority: the joint outline, 2026-12-23 01:21; thresholds from call 2, approved 2026-12-23 01:46. [ABILITY — the desks and keepers can see thin supply as a number before it starves a block.]
12. **§3 — split residence: master catalog keeper-side; the phone's synced production slice (48–72 hours), digest-checked, versioned with rollback; phone read-only for stock, write-back only for checkout/told events.** Authority: the five calls, call 3, approved by Ben 2026-12-23 01:46. [ABILITY]
13. **§3 — the phone cannot replenish the catalog; stocking is standing keeper work.** Authority: the walk finding of 2026-12-22 20:18 (the phone reads the bank file it is handed, nothing else); Ben's ruling, 2026-12-23 01:04 (supply-keeping is standing work). [ABILITY]
14. **Listener's side — the free stream and the dial removed; the station is programme-only.** Authority: Ben's removals, 2026-12-22 22:54 ("I'm officially removing free stream ability and the skip button altogether"; the dial removed by his tap the same minute). Alex's examination, 2026-12-23 02:12, flagged the stale passages. [ABILITY — the papers stop teaching a station that no longer exists.]
15. **§4 — the Producer plans the block: slot-by-slot duration plan, from which the Scout's tasks derive.** Authority: Ben's direction, 2026-12-23 00:31 (the Producer adopts the planning: reads the schedule, creates the Scout's tasks, plans the hour, owns SHORT as a planning-time verdict); the reconciliation scope, phase 1; Alex, 2026-12-23 02:12 (§4 of the chain). [BOTH — planning is what makes an hour fillable; a plan in words is what makes it well-filled.]
16. **§4 — the pace mechanic written into the chain: measured per-voice pace, lengths in words, minutes derived, target words = measured pace × 0.95 × target minutes, provisional labelling until the trust threshold (3 produced blocks AND 10,000 measured words). The 140 words-per-minute figure is gone.** Authority: the five calls, call 5, approved by Ben 2026-12-23 01:46; the Producer trial's yardstick finding, 2026-12-23 01:13 (desks planned at 140; the engine measured 177.5 — pace alone cost 7:32 of an hour); Alex, 2026-12-23 02:12 (the replacement is the mechanic, not a new universal number). [BOTH]
17. **§4 — the Scout shops the catalog and checks items out; the keeper's summary is a labelled finding aid, the full text governs.** Authority: the joint outline, 2026-12-23 01:21; Alex, 2026-12-23 02:12 (the summary must never become a substitute for the evidence). [QUALITY]
18. **§4 — SHORT ON SUPPLY named as a supply failure, never an accepted resting state.** Authority: Ben's ruling, 2026-12-23 01:04 ("SHORT ON SUPPLY should not exist and I don't ever want to hear that again" — supply-keeping is standing work). The end-state name and the honest short-slot close stand (the play-out is Ben's settled ruling, 2026-12-22 00:32); what changed is its standing: a failure to be prevented by keeping, not an outcome to accept. [QUALITY]
19. **§5 — render review is the Producer's, written in as settled.** Authority: Ben's ruling, 2026-12-22 22:11 (item 4 of the five: render review performed by the Producer, same as inspection). Alex, 2026-12-23 02:12, flagged the chain leaving it unresolved in the document. [ABILITY]
20. **§5 — a failed render review: the block is rewritten as fast as the desks can while the host fills.** Authority: Ben's ruling, 2026-12-22 22:11 (item 1). Closes the 2026-12-22 text's open item 1. [ABILITY]
21. **§6 — eviction specifics settled: a rendered block is kept only until it has aired.** Authority: Ben's ruling, 2026-12-22 22:11 (item 3). Closes the old open item 3. [ABILITY]
22. **§7 — a dead YouTube link is skipped, the reason on the face.** Authority: Ben's ruling, 2026-12-22 22:11 (item 2). Closes the old open item 2. [ABILITY]
23. **§7 — the skip passage replaced: there is no skip; the programme plays as scheduled.** Authority: Ben's removal ruling, 2026-12-22 22:54 (the skip button removed altogether), superseding the 2026-12-22 20:09 ruling (skip disabled in programme, live in free roam) — free roam itself is removed with the free stream. Named here so the supersession is visible, not silent. [ABILITY]
24. **§9 — the two books named together as the told ledger for checkout purposes (the books stay two, with separate responsibilities — the merge is of the checkout read, not of the books); the catalog lifecycle written in (quarantined → stocked → checked out → aired; rejected with reasons kept; superseded); checkout expiry at its block's passing.** Authority: Machinery §C2 (two registers, non-overlap — unchanged); the joint outline's lifecycle, 2026-12-23 01:21; call 4's expiry-on-checkouts, approved 2026-12-23 01:46. [BOTH]
25. **§9 — unplayed story and video return to supply as UNTOLD.** Authority: Ben's ruling, 2026-12-22 22:11 (item 5). Closes the old open item 8 for story and video. [ABILITY]
26. **Named-open list revised.** Items settled by Ben's 2026-12-22 22:11 rulings and the approved calls are removed and their settlements recorded in the list's closing note; news expiry and server-side gathering stand open untouched, per the scope's hard rule; pause-at-the-turn, the YouTube-link pool, and the unadopted inspection findings carry over open from the 2026-12-22 text. [—]

**v0.2 corrections (2026-12-23, after Alex's examination of the set)**

27. **§4 — the pace mechanic states its range and its one derivation**: the target word range (0.95 × to 1.05 × the target count) and minutes derived at the planning pace, in the same formula every other paper now states. Authority: Alex's examination of the reconciled set, 2026-12-23 (correction 5). [ABILITY]
28. **§9 — interview material added to the hour-turn return.** The v0.1 text named only story and video; the common core's master-unit entry (§5) returns unplayed story, video, and interview material as untold, and §9 now matches it, with the same treatment. Changelog item 25 and the named-open list's closing note record the story-and-video settlement of 2026-12-22 as it stood; this entry extends the same ruling to interview material, per the core. Authority: Alex's examination, 2026-12-23 (correction 6). [ABILITY]
29. **§4 — the short slot's close named in the set's standing terms**: a section close, never a station sign-off — the distinction the Writer draft and the handoff contracts state, now stated here too. Authority: Alex's examination, 2026-12-23 (correction 3). [ABILITY]
30. **A note on correction 1 (SHORT) and this file**: the early SHORT trigger stood in the Producer draft's §3, where the correction landed (Producer changelog, v0.2 item 12). This chain's §4 never carried it — §4 settles SHORT ON SUPPLY "with the search record behind it," which is the corrected shape — so no §4 text changed on this correction. Changelog item 15's parenthetical ("owns SHORT as a planning-time verdict") records the v0.1 reading of Ben's 2026-12-23 00:31 direction and is superseded on that point by the same correction. Authority: Alex's examination, 2026-12-23 (correction 1). [ABILITY]

*End of the reconciled chain draft. Companion: MACHINERY-PASSAGES-DRAFT-2026-12-23.md carries the Machinery passages this reconciliation amends (A3, B3, B4, D2, E3, G2, H1) in the same form.*
