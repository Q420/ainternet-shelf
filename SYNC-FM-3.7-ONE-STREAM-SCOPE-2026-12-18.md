# sync fm 3.7 — One Stream: build scope (2026-12-18)

Written at Ben's tap ("Scope it for a build", 2026-12-18 18:20 MST), from the One-Stream Outline he confirmed word for word ("You got it exactly right", 18:19). Base: the shipped 3.6 tree (`apk/syncfm-36/`). Nothing builds until Ben taps this scope.

## 1 · Governing texts

- `SYNC-FM-ONE-STREAM-OUTLINE-2026-12-18.md` — the design, whole. It governs; this scope only fixes the build's edges.
- Ben's rulings, in his words: "Sync is the radio the topics are what feeds sync. So I would like to remove sync from the options and go from there." (18:14) · "We should still have blocks of 10 and instead of clicking the box if I click the button itself then it steers towards music after that current story not after that block." (18:15) · "Yes it resumes from that new directed block." (18:17) · "I switch gears during the third of 10 stories in a certain topic the seven remaining stories get left in the block, the writers refill it with three more that have not been read yet so as far as the user is concerned it's a brand new block." (18:20)
- Standing law carried in: the Topic Plan §4 block law; the Identity Plan registry; the 2.9 proof-only doorway; the sign-in rule (a change is announced at the head of the incoming story).

## 2 · The changes

1. **SYNC comes off the row.** The face's topic row holds topics only. There is no SYNC button, no home-mix button, no return target — the stream is the radio, and it is always the stream.
2. **Two controls per topic.** The **box** is the input switch: on, the topic feeds gathering and stands in the rotation; off, it stops contributing and leaves the rotation. The **button itself** is the steer.
3. **The steer.** Tapping a topic's button: the story currently speaking finishes; the directed topic's block plays next, even if another block was mid-play; the change is announced at the head of the directed block's first story. The rotation then **resumes from the directed block**, continuing in order from there. A steer is an event at a story junction — there is no steer state, no held mode.
4. **The interrupted block refills.** A block cut short by a steer keeps its unplayed stories; production tops it back to a full ten with fresh, unread stories; it rejoins the rotation only when full again, and plays as a whole block of ten — to the listener, a brand new block. (Worked example, Ben's own: steer away during story 3 of 10 → 7 remain in the block → the writers add 3 fresh → the block returns as ten.)
5. **The lean is removed, whole.** No lean state, no lean epoch, no buffer discarded on a topic tap, no LEANING readout. The face readout names the topic whose block is playing, and the directed topic once its block begins.
6. **One switch per topic.** The drawer's per-strand on/off toggles retire; topic on/off lives on the face boxes only. The drawer keeps ADD TOPIC and the station-topics list (names and feed counts), unchanged in shape.
7. **Box switched off mid-block** — the outline's flagged working reading, carried as this scope's line for Ben's correction: the current story finishes; the topic leaves the rotation at that junction; its block waits as it stands, and if the box is switched back on, the block refills to a full ten before rejoining, per §2.4's law.

## 3 · What does not change

The 82-feed catalogue and SCOUT-SOURCES.md; the strand registry and topics.txt; the block machine's production side (rotation order, one block ahead, the dry mark, the passed-over rule); the Producer, the Writer, Kokoro and the voices; the drawer beyond §2.6; the face beyond the topic row and its readout. Search construction stays at zero references.

## 4 · Acceptance (benches)

The 3.6 suite (385) carried; every change in count named with its reason. The lean fixtures retire with the lean and are replaced, not dropped:
- **Steer fixtures:** a steer during story 3 of a block → the current story finishes → the directed block plays → the rotation resumes from the directed block; the interrupted block holds 7 and, after production, stands at 10 with 3 fresh stories before it can rejoin; a block never rejoins below ten.
- **Box fixtures:** toggling a box during playback never stops the stream; an off topic leaves the rotation at the next story junction and gathers nothing while off; switching it back on returns it only with a full block.
- **One-stream fixtures:** the face model carries topics only (no SYNC entry); one stream engine regardless of how many boxes are on (structural — the bench holds the row model and the single-service shape).

## 5 · Phone proofs (Ben's ear)

- The row shows topics and no SYNC.
- Steer mid-block: the story finishes, the directed topic starts, announced at its head.
- Steer back later: the interrupted topic returns as a full block of ten.
- Flip boxes off and on while she talks: she never stops.

## 6 · Build identity

Fresh package, per the standing delivery rules: **sync fm 3.7**, package `ca.mrnight.syncfm25`, versionCode 18, versionName 3.7.0, drawer label "sync fm 3.7", corner tag SF 3.7, hold-music cache `airport_lounge_37.mp3`. Delivered as one APK labelled exactly `sync-fm-3.7.apk`.

## Standing beside this scope

The trade flag, unchanged: the programme sitting and the ranging-Scout sitting stay parked; the three-stories stop (2026-12-18 13:47) remains an open case this build neither claims nor excludes.
