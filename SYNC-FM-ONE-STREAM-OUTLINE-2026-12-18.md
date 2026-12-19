# sync fm — One Stream: design outline (2026-12-18)

Ben's rulings, 2026-12-18 18:10–18:17 MST, set down as an outline at his request before anything is scoped or built. This supersedes the lean model (3.0–3.6) as the design on the table. Nothing here is a build order.

## 1 · The radio

There is exactly **one stream engine** — one gather, one production pipeline, one playback buffer, one player, one told-register. **SYNC is the radio itself**: not a button, not an option, not a mode you return to. The SYNC button comes off the face's topic row; the row holds topics only. The number of active topics never changes the number of streams. It is always one.

## 2 · Topics are inputs

A topic is a source of eligible material feeding the one stream — never a stream, a queue, or a producer of its own. Each topic carries **two controls**:

- **The box** — the input switch. On: the topic feeds gathering. Off: it stops contributing to future gathering and leaves the rotation. Toggling never interrupts the stream: the current story always finishes, and the stream itself stays alive either way.
- **The button itself** — the steer. Tapping it turns the stream toward that topic: the current story finishes, then that topic's block plays next — even if another block was mid-play. The change is announced at the head of the incoming story, per the standing sign-in rule.

## 3 · Blocks of ten — the feeding unit

Blocks stay, as how topics feed the stream, under the Topic Plan §4 law: production fills one topic's block at a time in rotation order and stays one block ahead; a topic that cannot fill its block never blocks the others (the dry-mark correction from the 3.6 build stands). Playback plays blocks in rotation order.

**Amendment (Ben's rulings, 2026-12-18 18:45, scoped in the 3.8 scope):** the full-ten gate is old machinery and is removed — **a block plays unfilled**, at whatever it holds, because by the time the speaker is done with it the next block will be complete; only an empty block is passed over. Production never writes more than **ten writes per block**. The refill law below stands as behaviour; its reach-ten gate falls with the rest.

**The steer and the rotation:** a steer re-anchors the rotation. The current story finishes → the directed topic's block plays → the rotation **resumes from that directed block**, continuing in order from there (Ben, 2026-12-18 18:17: "it resumes from that new directed block").

**The interrupted block (Ben's ruling, 2026-12-18 18:20 — this replaces the outline's first-draft reading):** a block interrupted by a steer keeps its unplayed stories — switch away during the third of ten and the seven remaining stay in the block — and production **refills it to a full ten with fresh, unread stories** before it can rejoin the rotation. When its turn comes it plays as a whole block of ten: as far as the listener is concerned, a brand new block.

## 4 · What this removes

The lean as a state: no lean, no lean epoch, no discarding the buffer on a topic tap. A steer is an event at a story junction, not a mode. The drawer's strand toggles fold into the face boxes — one switch per topic, on the radio itself. Per-topic ownership of anything below gathering: none.

## 5 · What does not change

The catalogue and the pool (82 verified feeds), the strand registry, the Producer and its proof-only doorway, the Writer, Kokoro and the voices, the drawer, the face. Production and playback below the gathering layer stay exactly as topic-agnostic as they already are in the shipped chain.

## 6 · Acceptance, in Ben's terms

- One topic switched on → one stream. Three on → one stream. All on → one stream.
- Switch topics off and on during playback → the same stream continues; the current story finishes.
- Steer mid-block → after the current story, the directed block plays; the rotation then resumes from that block.
- A topic with nothing to gather does not stall the others (carried from the 3.6 fixtures).

## Open detail, flagged not decided

Whether switching a topic's box off mid-block lets its playing block finish or hands over at the next story junction. The outline's working reading: the current story finishes, then the rotation moves on without it. Ben's word settles it at scoping.
