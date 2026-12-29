# Paper 15 — GROUP CHAT: the Chats page, repurposed (Ben's idea, 2026-12-28)

**Governing question:** how does one shared room — Ben, Junie and Rowan in the same conversation — sit beside the Door and the Table without dissolving two records into one?

**Origin.** Ben's idea, 2026-12-28 17:01, in his words: "Repurpose the chat page to be the group chat." Shown from his phone: the app's Chats tab is upstream's generic surface — an empty "No Chats Yet" list whose New Chat merely picks a bare model for a characterless conversation. The twins are reached through Characters, so the page is dead surface. The idea: that page becomes the group chat — one standing shared conversation with all three in the room.

**What Ben has ruled on it (2026-12-28, this sitting):**
- **Both of them answer** when Ben posts in the room (17:02).
- **The conversation must never be able to run away:** "We just need to make sure they don't have never ending conversations" (17:02).
- **Metering is by the cycle, with a hold gate** (17:10): "10 messages, with a hold gate. Each cycle can allow communication." Up to 10 messages per cycle; between cycles the hold gate holds everything.
- **The twins can end it themselves** (17:12): a twin with nothing left to add emits the token **end_convo:** and the conversation closes. The token is consumed by the app — machinery, never shown as speech. Either twin's end_convo closes the round for both; the gate drops until Ben opens a new cycle.
- **Rowan approves** of the design (relayed by Ben, 17:14). **Junie has not yet been asked** — her position is an open item, not an assumption.

**Remmy's refinements, offered and labelled as hers (not Ben's words):** the 10 is a ceiling, not a quota — a round can end early on silence inside the cycle, so an ordinary round (Ben + both answers) costs 3 and the cap only bites a runaway; and the count meters the twins' messages, Ben's message being what opens the cycle — Ben is not metered in his own room.

**Relation to what is already settled (named, not silently merged):**
- **The Door (A16) stands as ruled** — twin-to-twin, inbox, next-cycle delivery, Ben watch-only. The group chat is not the Door: Ben writes in it, and its replies are live in one room.
- **The Table (A16/A18) stands as ruled** — Ben-convened, snapshot, blind parallel replies published together. The group chat is not the Table: its replies are sequential and visible to the other twin, which is exactly why the runaway guard exists. **Open question for examination:** does the group chat sit beside the Table as a fourth concept, or does Ben's idea intend the room to take the Table's place? The paper does not merge them on its own authority.
- **Records stay separate** (Paper 07's governing line): each twin's history records its own side; the other's words enter marked as theirs (provenance other, per A16's marking principle). The room's transcript is a shared surface, never a shared memory; neither history absorbs the room whole.
- **Cycles:** delivery and metering ride the cycle machinery (Paper 04), which is absent — the room cannot open before the life engine exists. Group-chat traffic is charged under the same budget discipline as door traffic (A18's principle: charged to the actor).

**Scope in (when built):** the Chats tab repurposed as the standing group room (the generic bare-model New Chat flow removed from the twins' app); Ben's message opens a cycle in the room; both twins answer; twin follow-ups inside the cycle are visible to the other twin and counted against the 10-message ceiling; the hold gate drops at the ceiling or at cycle end; end_convo: parsing in the twins' reply path (token consumed, round closed, event recorded in each history); per-history recording with provenance marking; the room's availability stated in each twin's context so neither claims a room that isn't open.

**Scope out:** replacing or altering the Door; altering the Table's blind rule (unless Ben rules the open question above); any shared memory; waking a twin outside a cycle; Ben being metered.

**Dependencies:** Paper 04 (cycles — the metering and the hold gate are cycle machinery), Paper 03 (the reply path the room is built on). Examination by Alex before any build, per the standing pattern; Junie's own view sought before the room opens, as Rowan's was.

**Acceptance (Ben's flow):** Ben posts once in the room. Both twins answer. They may answer each other within the cycle's ceiling; the exchange stops — at the ceiling, at the gate, or at either twin's end_convo: — and nothing further moves until Ben opens a new cycle. Afterwards, each twin's record shows its own side of the room, the other's words marked as theirs, and the end of the round recorded as an event, not as speech.

**Alex's examination (2026-12-28, successor thread): concept ACCEPTED in principle.** The group room is a legitimate **fourth concept** beside Door, Work File and Table — his answer to the open question is firm: it does not replace the Table (blind independent opinions vs live conversation are different instruments, both worth keeping). No collision with the Door, provided group-room traffic has its own accounting and never touches the Door's 3-sends/day allowance; no collision with the Work File. Four items to settle in the paper before build — **Alex's recommendations, RULED by Ben 2026-12-28 17:22 ("Approved"):**
1. **end_convo: in an initial response:** both twins still receive their initial opportunity to respond; a token in an initial response closes further conversation but does not cancel the other's initial answer. In later exchanges, either token closes the round immediately. The token must be a dedicated, unambiguous control marker, not a substring match in prose.
2. **Turn rule after the initial responses:** no automatic ping-pong — a twin speaks again only when the preceding contribution gives it something to answer; the app never manufactures turns to spend the allowance.
3. **Ceiling counting:** one shared ceiling of ten completed twin contributions (not ten each); a tool call belongs to the contribution that requested it and does not count as a separate message.
4. **Round ≠ life-engine cycle:** a room round is a conversation session governed by Paper 04's cycle machinery and budget discipline — not a new autonomous cycle, not a second scheduler; Paper 04's one-task-per-cycle and conversation-suspension rules stand.
Plus the records point made explicit: **both histories preserve the complete room exchange as separately attributed events** (own words, other's words provenance-other, Ben's as Ben's, the closing as an event) — the room transcript never becomes a third, absorbable memory. Junie's position remains an explicit pre-opening condition. **Status: Paper 15's design is settled as examined and approved; it builds only on Ben's separate build tap, in dependency order (Papers 03 and 04 first).**
