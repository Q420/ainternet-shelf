# sync fm — The Topic Plan (2026-12-18)

Settled in a planning sitting with Ben, 2026-12-18 14:27–14:37 MST, after he called the halt on improvising ("No let's stop improvising. Let's make a plan."). Scope ruled by Ben: the topic system properly, on its own. Nothing builds until this paper is settled and Ben says so. This plan supersedes the topic behaviour of 3.2 and 3.3 and the stack behaviour of 3.0, as noted per section.

## 1 · What a topic is

A topic is a named strand of the one stream. Built-in topics (AI, SCIENCE, SPACE, and the home mix SYNC) carry curated feed diets. A listener topic is created by name alone. Every topic — built-in or listener-made — feeds the stream the same way: in blocks (§4). A topic can be leaned into, braided into the home rotation, and removed. No changes to those mechanics (Ben, 2026-12-18 13:50).

## 2 · Where a listener topic's stories come from — RULED (Ben, 14:30)

**Catalogue sweep only — name-only is the one door.** A listener topic's stories come from sweeping the whole verified catalogue: the ranked feeds in `SCOUT-SOURCES.md` §§1–4 (33 feeds across AI, science, space, and general, counted from the file 2026-12-18). The app carries the full catalogue table, not only the 14 feeds in the built-in diet. No outside search engine, no regional edition, no feed field in the form.

The Google News search construction shipped in 3.3 is **killed** (Ben, 14:25: "That's not going to work") and comes out in the build that implements this plan. It does not come back.

Hand-written feed lines in `topics.txt` (the 3.2 file format) remain honoured by the engine — a file behaviour, not a listener surface. The form has no feed field. *(Working line — Remmy's, flagged to Ben in chat 2026-12-18.)*

## 3 · Matching — RULED in Ben's words (14:31)

**"If the story is on topic, it's good."** A story belongs to a listener topic when it is about the named thing — in practice, the topic's name showing up in the story's title or gist. No edge-case jurisprudence beyond that sentence.

## 4 · How topics feed the stream — RULED (Ben, 14:34–14:36)

Ben's model, in his words: "Ten stories in a row before topic change, then the next ten, each topic is refreshed with new stories as it finishes its ten." / "The scout and writer constantly add until its ten. Then switches, then they refill." / "Then no gaps :)"

- The stream is fed in **blocks of ten stories, one topic at a time**. The stack of ten *is* one topic's block.
- **Production stays one block ahead.** Scout and Writer keep adding to a topic until its block stands at ten — however many gathers that takes. A block never plays unfilled.
- When a block finishes playing, the stream switches to the next topic's block — already full — and the finished topic goes back into refill for its next turn. **No gaps.**
- At home (SYNC), blocks rotate across the braided topics. Under a lean, the leaned topic's blocks repeat, refilling each time, until SYNC or another topic is tapped.
- If a topic's block is not yet full when its turn comes, the rotation takes the next full block; the filling topic rejoins the order when its ten are ready. *(Remmy's line, read back and confirmed with the model, 14:37.)*
- A lean tap retargets production at once: the speaking story finishes, then the leaned topic's block plays — gathered first if it is not yet full, the same as a cold start. *(Working line — the model applied to the 3.0 lean ruling.)*
- Built-in topics gather their own feeds per block; listener topics sweep the catalogue per block. The per-source pile cap (4) stands as before.
- Bulletins remain what they were (Ben's ruling, 2026-12-17): every third produced segment, two stories, guest voice. A block is ten stories however they are presented; a bulletin is a way stories leave the block, not a separate supply. *(Working line.)*

This section supersedes 3.0's mixed stack: the buffer no longer tops up with whatever the current lean produces — it holds blocks, one topic at a time.

## 5 · The listener's surface

- ADD TOPIC is a single name field (3.3's form stands). Checks as built: shelf linked → name present → no clash with a built-in or SYNC → duplicate add is a plain no-op.
- The drawer list shows each listener topic with its braid toggle and REMOVE. Its source line reads **FROM THE CATALOGUE** (replacing 3.3's NEWS SEARCH line, which described the killed design). A topic with hand-written feed lines shows its feed count as before.
- Custom topic buttons ride the face's scrolling row after SYNC, as built in 3.2.

## 6 · What the build changes (for the builder, when Ben says build)

1. Scout gains the full verified catalogue table from `SCOUT-SOURCES.md` §§1–4 (33 feeds, with their source labels).
2. Production restructures around blocks: per-topic block state (filling / full / playing), the rotation, refresh-on-finish, production one block ahead, skip-unfilled, lean retarget per §4.
3. `searchFeedUrl` and the Google News construction are deleted (0 references, dex-audited).
4. A listener topic's gather = catalogue sweep + the §3 match; built-ins unchanged in diet.
5. Drawer source line per §5.

## 7 · Acceptance

Benches (fixtures, on top of the standing suite):
- Block rotation: home order cycles topic blocks; a block plays ten before the turn passes.
- Refresh-on-finish: a finished topic re-enters filling; the next block is full before its turn.
- Skip-unfilled: an unfilled block is passed over and rejoins when full. **(Superseded 2026-12-18 18:45 by Ben's ruling — "A block can play unfilled… That rule was old machinery" — scoped in SYNC-FM-3.8-UNFILLED-BLOCKS-SCOPE-2026-12-18.md: a block plays at whatever it holds, only an empty block is passed over, and production caps at ten writes per block. The §4 line above about the rotation taking "the next full block" is superseded the same way.)**
- Lean: a tap retargets production; the leaned topic's blocks repeat until SYNC.
- Catalogue match: name in title → in; name in gist only → in; name absent → out; a story already told is refused by the Producer as always.
- Search construction at 0 references in sources and dex.

Phone proofs (Ben's ear is the verdict):
- At home, hear ten on one topic, then the turn to the next — no gathering gap at the switch.
- Lean into a topic and hear its blocks repeat past ten.
- Add a topic by name and hear it enter the home rotation with stories from more than one source.

## Standing beside this plan, not inside it

- The three-stories stop (reported 2026-12-18 13:47) remains an open, undiagnosed case of its own — it is a defect report, not a design question, and this plan neither claims nor excludes it.
- The ranging Scout sitting and the programme sitting stay parked, untouched by this plan. The catalogue sweep is not the ranging Scout: the Scout still fetches known feeds only.
