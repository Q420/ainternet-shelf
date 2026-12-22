# SYNC FM — THE IN-PHONE INSTRUCTIONS: SCOPE

*Scope paper, written 2026-12-21 at Ben's order ("Write the scope paper on that shape," tapped 23:42), on his correction of 23:41: the agents must understand that they're in the phone, and they need the whole pipeline explained to them, because Remmy is not going to be there holding their hand. Ben, same minute: "It has to come before the app build because the app build depends on this."*

---

## The governing sentence

**In the phone, nobody carries the papers to the desks. Each agent's instruction packet carries its whole world with it — who the agent is, where it is, the whole pipeline it sits inside, the laws that bind its work, and the forms its hand-offs must take — because every lane call wakes cold, unsupervised, with nothing but the packet and the station's files in front of it.**

Everything in this paper is measured against that sentence.

## Why this paper exists — the gap, stated from the record

Tonight (2026-12-21, 22:59–23:37) the chain ran in chat for the first time and produced Hour 0 end to end: the Producer's night pass, his Hour 0 re-cut, the Scout's hand-off, the Writer's script, the Producer's inspection (five exact changes), the Writer's rework, the Producer's verification (APPROVED). It worked — the desks caught a wrong launch year, an anecdote no source supplied, an unattributed claim of tradition, a stale figure their own changes had made. Nobody freelanced, nobody padded.

It worked because Remmy stood over every hand-off carrying the full governing papers to each desk by hand: the agent's own spec whole, the Machinery, the hand-offs before it, the approved cast profiles, and Ben's rulings of the night as they landed.

**In the app, none of that carrying happens.** What the in-app lanes actually receive today, read from the tree itself (`apk/syncfm-7000`, this evening):

- **The Writer's call** (`Writer.java`, `systemFor`): a two-sentence identity, the profile of the character being written for (from the profiles file), the brief's repertory truth, a delivery-discipline constant, and the output form. Well-built and compact — but it is not the Writer spec. It carries no pipeline, no factual-integrity law in the spec's terms, no fill and end-state law, no account of where the brief came from or where the copy goes.
- **The Inspector's call** (`Inspector.java`, `systemText`): a tight four-grounds consistency check — same ground covered twice, one item contradicting another, a link speaking of content that is not there, a cast member out of character — judging "consistency only, not taste." That narrowness was deliberate at Stage 4. It is a fraction of the Producer's inspection desk as specified and as exercised tonight: it would not have caught the wrong launch year (a fact against the source, not an inconsistency inside the hour), the unsupplied anecdote, or the unattributed stigmata.
- **The Producer's block prompt and the Scout's prompt** are composed in code (`Producer.java` §B2, `ScoutPrompt.java`) — the assignment machinery exists; what the choosing and judging lanes are *told about themselves and the pipeline* is the thin part.

That is the gap this scope covers. Not new machinery — the desks' understanding.

## §1 — The packet: the common core (every desk carries this)

Each agent's packet, whatever its desk, opens with the same core, in the agent's own packet file, stated whole:

1. **Where you are.** You are a desk of sync fm, a 24-hour radio station that runs inside an app on the listener's phone. There is no supervisor in the room with you. No one will clarify an ambiguity for you, carry a paper to you, or catch your mistake after you — except the desks downstream of you, working from what you hand them. Production runs ahead of air: what you produce now is broadcast later, to a listener who hears only the finished programme.
2. **You wake cold.** You do not remember previous calls. The station's memory lives in its files and registers, which are placed in front of you with your assignment. What is not in front of you, you do not know. Write for the next desk exactly as you needed this desk's inputs written for you.
3. **The whole pipeline.** Gather → Scout → Producer → Writer → Speaker, drawn whole in every packet: what each desk is, what it receives, what it produces, and where this packet's desk sits in the flow — including the desks this agent never talks to directly, so it understands what its output becomes. The three-agent relationship stands in Ben's keeping: Producer — *what does this hour need?*; Scout — *what is worth telling?*; Gatherer — *where can we find it?*; Writer — turns the material into a programme; Speaker — renders the finished text with Phonon.
4. **The standing laws.** The laws that bind every desk, stated once, identically, in every packet: no invented stories, people, events, quotations, or facts; no sports, at any hour; claimed things are attributed, contested things are labelled contested in the copy; a slot is done when its minutes are full or it stands in one of the three named end-states (FILLED / SHORT ON SUPPLY / SHORT ON WRITING) — short is named, never padded over, never concealed; marking happens at play, never at writing; the station never says good night; no silent changes to any mechanic — a packet is not a licence to improvise around a rule it finds inconvenient; where a requirement is not defined, preserve the uncertainty and say so.
5. **File literacy.** What the station's files are and what each one means: the rundown and the clock, the cast profiles file, the two told registers and their separate responsibilities, the rolling programme context, the pools and their tiers, the master unit and what survives the hour's turn into it. An agent that cannot read the station's own record cannot keep it.

## §2 — The packet per desk

Each desk's packet is its **specification whole** — the three specs Ben presented on 2026-12-21 (Producer, Scout, Writer), carried the way Remmy carried them tonight: entire, not summarised — wrapped in the common core of §1 and the hand-off forms of §3. Desk-specific notes:

- **Scout.** The spec whole, including its source discipline (the 119-feed catalogue, the ten Asks and their laws, GDELT's pacing law, CBC through its fallback door only, Reddit from the offline bank — never a live production dependency) and its six-stage process. **The Gatherer is machinery, not a desk:** in the phone, retrieval is code (feeds, Asks, the bank) working under the Scout. The Scout's packet explains what the Gatherer brings, what its outputs look like, and its limits — the Scout directs and judges; it does not invent retrieval routes of its own.
- **Producer.** The spec whole: programming, commissions (both kinds of traffic to the Scout — the block prompt that names kinds and never the story, and the commission that names the specific thing), casting from the profiles file, segment briefs carrying the real content on both sides, and the pre-air inspection. The packet states his context instruments by name — registers, context, master unit — and that they reach him as files at his desk, not as memory.
- **Writer.** The spec whole, including the pronunciation rule (Ben, 2026-12-21 19:25) and Ben's architectural point: the cast profiles and the actual neighbouring content arrive as structured inputs in the brief — the Writer is never expected to retrieve them independently. Creativity belongs in the presentation, not in the evidence.
- **Speaker.** No judgment, no packet in the desks' sense — it renders. One instruction-shaped gap stands open and is named in §6 rather than silently absorbed here: the greeting copy is caller-supplied in the tree (Stage 5, gap 6), and Ben's direction for it (2026-12-21 21:01 — the greeting explains that the station is curating the list) has its wording still unchosen.

## §3 — The hand-off forms (the contracts between desks)

Tonight the desks passed papers, and the papers' completeness is why the chain held. In the app the desks pass what the code passes — so this scope fixes, for each hand-off, the contents without which the next desk cannot work unsupervised:

- **Producer → Scout: the block prompt + any commission.** The block's editorial needs, the kinds of material that may fill its slots, balance and variety, feel and energy, relevant recent programme context. Never which story. A commission travels alongside, never over it, and carries enough to identify the material and retrieve its supporting sources.
- **Scout → Producer: the return.** Per candidate: identification, a concise factual summary, the original source and link, supporting sources, dates and context, editorial value, any uncertainty, contradiction, or verification limitation, the recommended treatment, and why it fits. Commissions answered explicitly: found, partially found, or not found. Failed or thin assignments reported as such — never dressed as success.
- **Producer → Writer: the segment brief.** Segment identity and rundown position, assigned presenter(s), the relevant cast profiles, editorial purpose, the source material and verified content, the actual content immediately preceding and immediately following, the block prompt and any commission, the assigned duration. If a retry changes a segment or its neighbours, the joins regenerate against the final sequence.
- **Writer → Producer: the produced chunk + its delivery note.** Complete structured copy in the production format, with per-slot end-states named and any shortfall stated in the note itself — the note the Writer leaves is how the desk knows what it is inspecting. What the Writer could not do is reported with its reason, never silently omitted.
- **Producer → the record: the inspection verdict.** Approved, approved with named changes (exact, mechanical, complete — the R1–R5 form tonight is the model), or held for rework with instructions. A chunk-level shortfall stands on the verdict's face.

## §4 — What stays code, what becomes instruction

The line, drawn once, applied per desk in the packet drafts:

- **Code (machinery, not instruction):** the 24-hour clock and rundown, pool tiers and their expiry, gather cadence, the Writer lane cascade and its order, marking at play, the master unit's hour-turn settle, the prohibitions the code can enforce, the hand-off plumbing itself.
- **Instruction (judgment, carried in the packets):** choosing what is worth telling, evaluating sources, programming and commissioning, casting, writing to character, writing links against real neighbours, inspecting, and every honest naming of a shortfall.
- **The test for the line:** if a behaviour must be identical every time regardless of judgment, it is code. If it must be *judged*, it is instruction — and the packet must carry enough for the judgment to be the station's, not a stranger's.

## §5 — Where the packets live

- The packets ship **inside the app as text**, composed into the lane calls the way the profiles file is composed into the Writer's call today — the cast-profiles precedent (Machinery §F1: a hand-editable file, read whole at use) is the model.
- Each desk's packet is **one file, whole** — never scattered through code as string fragments. A packet you cannot read end to end in one sitting is a packet no one can examine.
- Packet files are **station papers**: drafted on the shelf, versioned like the other papers, and changed only as named changes. Editing a packet is changing how the station thinks; it is never a silent build detail.
- The app build consumes the packets **as proven** (§6) — the build does not redraft them.

## §6 — The acceptance test: the cold-start trial

Before any app code is written against these packets, the packets are proven the same way tonight's run was proven — in chat, where Ben can watch — with the one condition changed that defines this whole scope: **no hand-carrying.**

1. Fresh agents are given **only** their desk's packet, the station files the packet names, and their assignment. No spec handed over separately, no Machinery on the side, no rulings relayed by Remmy mid-run. If a desk needs something, it must already be in its packet or in the files — a need discovered in the trial is a packet defect, fixed in the packet, and the trial reruns.
2. The trial block is a **fresh hour**, not Hour 0 — the packets must generalise, not memorise.
3. The bar is tonight's Hour 0 standard, named concretely: sourcing checked claim by claim at inspection; an unsupplied anecdote caught; attribution enforced; end-states honest; joins written against real neighbours; character passing the swap test; a shortfall named on its face rather than covered.
4. Ben watches the hand-offs whole, as tonight, and his verdict closes the trial. Packets that pass ship in the app **unchanged**.

## §7 — Sequence

1. This scope paper → Ben's rulings on §8's open questions.
2. The packet drafts — one paper per desk, written whole, read by Ben.
3. The cold-start trial in chat (§6) → packet fixes → rerun until it passes.
4. **Then** the app build: the revert finished, Hour 0 shipped inside as the first produced chunk, the proven packets wired in — the build this paper had to come before, because the build depends on it.

## §8 — Open questions, Ben's to rule (named, not buried)

1. **The inspection desk's width. — RULED by Ben, 2026-12-21 23:45: the full desk.** ("You might as well go for the full desk… That sounds more proper.") The question as posed: as built at Stage 4, the in-app Inspector is the narrow four-grounds consistency check; tonight's catches — the launch year, the anecdote, the attribution — came from the Producer's **full** desk, which checks the copy against its sources claim by claim, and the narrow desk would have passed all three. **The ruling settles it: the in-phone Producer inspects at the full desk's width.** Consequence, named as a change: the Stage 4 Inspector's narrow system text is superseded when the app build wires the packets in — the build implements the full-desk packet, it does not quietly keep the narrow check.
2. **Does the packet name the listener? — RULED by Ben, 2026-12-21 23:47: impersonal, for now.** The desks know they work on the listener's phone, for the listener's station — no name, no person. Named future direction, Ben's to call and not part of this scope: personalized radio, where he is mentioned in the streams. When he calls for it, it arrives as its own scope — it touches the packets, the greeting, and the profiles at once, and it is not to be smuggled into this work.
3. **Hand-editable packets. — RULED by Ben, 2026-12-21 23:47: yes — the packet files live in the FM folder.** Ben's words: "the packet file will live in the FM folder where I grab my keys from" — the phone's `syncfm-shelf` folder, the station's files home, where his keys and the cast profiles file already live. The packets sit there as files Ben can read and edit himself; the app reads the packet file at use, exactly as it reads the cast profiles. A packet edit is still a named change to how the station thinks — but the hand that makes it can be Ben's own, with no rebuild.
4. **The greeting. — RULED by Ben, 2026-12-21 23:48: the greeting is in the script that we just settled on.** Two rulings landed together. First, the premise (Ben, 23:48): "right now the greeting is false because we've just fixed the curation — the content is already there on load." The 21:01 direction (the greeting explains that the station *is curating* the list) was written when curation happened at switch-on; under the settled design — the schedule ships with the app, the first chunk produced and loaded, production running ahead of air — nothing is being curated at the moment the greeting speaks, and a present-tense curation claim would be false on its face. Second, the wording (Ben, 23:48): it already exists, in the approved Hour 0 script's opening, which claims nothing false — it names the station, the shift, and the host, and promises company:

> "You're listening to sync fm. This is the Night Shift. I'm Trevor, and I'll be here until the light comes back."

The caller-supplied greeting slot in the tree (Stage 5, gap 6) takes its copy from there. §8 stands fully ruled.

---

*What this paper is not: it is not the packets themselves, not a build brief, and not a change to any mechanic. It scopes the instruction layer the app build will consume. Drafted by Remmy from the record — the three agent specifications, the Machinery, tonight's Hour 0 run and its papers, and the tree's own system texts, all read first-hand this evening.*
