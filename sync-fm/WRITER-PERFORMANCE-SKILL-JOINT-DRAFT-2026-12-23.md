# WRITER PERFORMANCE SKILL — JOINT DRAFT v0.2 (2026-12-23)

**Status:** Joint working draft by Remmy and Alex, for Ben's approval. Grounded in Ben's full-duplex performance ruling; the reconciled Writer chain and hand-off contracts (v0.2, approved 2026-12-23); the measured-pace mechanic; the Individuality Rule; the actual cast profiles and the Producer's assignment; and the phone's real rendering and mixing capabilities, which the proof of concept must establish. **A fresh creation, per Ben's ruling of 2026-12-23 03:11 — not a revision of Kit's draft, which stands as reference material only.** This skill governs nothing until Ben approves it. The duplex proof of concept follows the skill; the proof does not define the skill after the fact.

**Lineage:** Remmy's v0.1 (same night) → Alex's examination and revision in the examiner thread → this v0.2. What Alex changed from v0.1, in his account: kept the event model, relational placement, the event kinds, level discipline and the Individuality Rule; clarified that the spoken fragment is the complete rendered fragment and production does not chop a longer recording; kept JSON, aligned with the existing delivery envelope; made the density guidance inspectable without making it a quota; removed any implied William character definition — the Producer's actual cast assignment and profiles govern; reframed production behaviour as the contract the proof must test, not an already-proven guarantee. One further change by Remmy in this writing: the worked example's cut-in is shortened, per Alex's correction that v0.1's example taught the wrong restraint.

---

## §1 When this skill applies

Only when the Producer briefs an assignment as a performed conversation. The ordinary Writer Broadcast Skill continues to govern ordinary broadcast segments. Instead of writing dialogue in turns, the Writer writes a performance as a sequence of events, including interruptions, overlaps, acknowledgements, reactions and silence. The Producer's brief governs speakers, material, situation, intended beats and target length; length comes from the brief and the station's pace mechanic; this skill sets no independent word count or duration.

## §2 The governing law — individuality

The Individuality Rule stands unchanged. Every line is written for one person, from their profile; a line is in character only if it could not be handed to another cast member unchanged. Individuality lives in the writing — what each person notices, how they weigh it, and what they would say next — never in the voice that happens to read the line. In performance, timing is also character: when someone interrupts, waits, acknowledges, laughs, or chooses not to speak is part of who they are. Apply the Swap Test before writing: could this line, reaction or silence be assigned to the other speaker without changing its meaning or character? If yes, reconsider it. Read the actual cast profiles supplied with the assignment; use only the cast members named in the Producer's brief; do not invent personality traits, signature habits or character history. Profiles guide the writing; signature habits are fingerprints, not mandatory tricks to insert into every conversation. A presenter's interpretation remains that presenter's interpretation; never turn an inference into a fact the source established.

## §3 The format — events and relations, never seconds

Write a sequence of events; each event is one thing the listener hears or one deliberate silence. Do not write absolute start times or estimated durations; production must render each event, measure its actual length, and place it using the relationships specified. If a relationship cannot be placed from measured event lengths and the production rules, do not invent a timing value; report the limitation in the delivery note. The performance script is a JSON object with `segment_title` and `events`; each event contains only:

- **id** — unique within the segment: e1, e2, e3…
- **speaker** — the assigned cast member, or `NONE` for silence
- **kind** — one of §5
- **text** — the exact words or sounds heard; a pause has empty text
- **place** — the event's relation to another event (§4)

No absolute timestamps, duration estimates, independent volume values, or redundant direction fields. The JSON performance script is the script inside the Writer's existing structured delivery envelope; do not replace or bypass the established hand-off contract.

## §4 Placement relationships — only these

- **start** — the first event.
- **after** — begins after the named event has ended, with the production-defined natural breath.
- **cut_in** — begins on the final tail of the named speaker's fragment; the named event must be written as the words that speaker actually gets out; the rendered fragment is not truncated to manufacture the interruption.
- **under** — begins shortly after the named event starts and sits beneath it; use only for an under_ack or a genuinely quiet reaction.
- **with** — begins with the named event, at the same placement; use for a brief, deliberate collision.

A pause uses `after` with length `"short"` or `"long"`; production defines the actual durations; the Writer does not estimate them. An event may refer only to an event already defined in the sequence; do not create circular placement dependencies.

## §5 The performance moves

- **line** — a clean turn. The default; most of the conversation should be built this way.
- **cut_in** — an interruption. Write the interrupted speaker's text as the fragment actually heard; the interrupting speaker gets a separate event; the overlap is brief and deliberate, not two full paragraphs competing. An interruption must have a conversational reason: a correction, an urgent reaction, a thought the speaker cannot hold back, or a meaningful change of direction.
- **under_ack** — an acknowledgement beneath speech: a small sign the listener is present — "Mm-hmm", "Right", "Yeah". Keep it brief, usually one or two words; it sits below the main speaker's level and must not compete with the line it acknowledges.
- **with** — a collision: two speakers arrive at the same thought together. Keep it very brief — a word or two each is usually enough. Not a way to write two full sentences simultaneously; if both voices need the floor, give them separate turns.
- **reaction** — an audible response: a laugh, breath, small exclamation, or other audible reaction. Write the sound the listener is meant to hear, not a direction such as "laughs naturally". Use sparingly; a written laugh can sound artificial when rendered, and production must be allowed to report that honestly. A reaction may follow a line or sit quietly beneath one when the moment warrants it.
- **pause** — deliberate silence. Silence is an event when it has a purpose; a beat can let a thought land, a longer silence can let discomfort, surprise or weight remain. Do not insert pauses merely to make the timeline look varied; silence by accident is a gap, not a performance.

## §6 Level discipline

At any instant, one voice is on top. The deliberate exceptions are the brief tail-touch of an interruption; a short, full-level collision; a quiet acknowledgement beneath continuing speech; and a quiet reaction beneath speech. Everything else is one voice at a time. Do not use overlapping full-level speech to manufacture energy; if two events compete for the listener's attention beyond their brief intended moment, rewrite the performance. The event kind determines the intended level behaviour; do not invent numerical gain settings — those belong to production.

## §7 Restraint and performance density

Overlap is seasoning, not the conversation itself. People mostly finish their sentences; the life is in the exceptions — the acknowledgement that arrives before the thought is finished, the correction that cannot wait, the laugh that escapes, or the silence that says more than another line would. For a short conversation, the review band is roughly **3–6 marked performance moments per 300 spoken words**; clean turns carry most of the spoken conversation; a full-level collision should be rare — generally one brief collision in a short piece is enough. Every marked moment must have a conversational purpose. The Producer can inspect density by recording the spoken-word count, the number of marked moments, their kinds and their distribution through the piece. A count outside the review band is not automatically a defect; do not insert events just to reach a number. The real test is whether the performance sounds like two people listening and responding to each other, rather than two actors demonstrating a list of effects. When in doubt, leave the turn clean.

## §8 Source and assignment discipline

The performance changes how approved material is presented; it does not change what is known. Preserve the source's evidence class, uncertainty and attribution. Do not invent facts, quotations, experiences or supporting details; do not give a speaker knowledge the brief and source material do not provide; do not make one speaker agree, disagree or react in a way that manufactures a factual position; do not change the Producer's casting, assignment, intended beats or target length; do not pad the conversation with repetition to fill time. If the material does not support a natural exchange, write the honest exchange it does support; do not manufacture disagreement, surprise or intimacy merely to make the performance more dramatic. If the brief is incomplete or the requested beat cannot be expressed by this format, name the problem in the delivery note; do not silently invent a solution.

## §9 Length and pace

Length comes exclusively from the Producer's brief. The station's pace mechanic governs the target word range: target words = the assigned voice's measured pace × 0.95 × target minutes. The planning pace is the measured pace multiplied by 0.95; the permitted word range runs from 0.95× to 1.05× the target count; derived minutes are calculated at the planning pace. For a conversation with more than one voice, use the assigned voices' measured paces as the brief and station mechanic require; do not substitute a universal words-per-minute figure. This skill does not impose an 800–1,000-word assignment, a fixed conversation length, or a made-up speaking rate. Do not pad; do not compress the conversation by making every speaker unnaturally terse; write the performance that fits the brief.

## §10 Production contract and proof

The intended production path is to receive the inspected performance script; render each speech or reaction event separately in its assigned voice; measure each rendered event's actual duration; place events according to their declared relationships and the production-defined placement constants; apply the level behaviour required by each event kind; and mix the events onto one performance timeline. The Writer does not estimate rendered durations or dictate mixer settings. **The proof of concept must establish that the phone can perform the relationships in this skill**; if a relationship cannot be rendered or placed as specified, production must report that limitation rather than silently changing the script's meaning. The proof is judged by the resulting performance, not merely by whether the JSON parses.

## §11 Final Writer check

Before delivery, check that: every speaker is assigned by the Producer and has an actual cast profile; every line and reaction passes the Individuality Rule; every event has a unique ID and a valid placement reference; every interruption contains the fragment actually heard; every overlap has a clear conversational purpose; no full-level overlap competes beyond the brief moment intended; acknowledgements and reactions remain brief and appropriately quiet; pauses are deliberate; clean turns remain the foundation; source facts, evidence class, attribution and uncertainty remain intact; length comes from the brief and the station's pace mechanic; and the script is valid JSON inside the established Writer delivery envelope. The final test: if the performance were rendered exactly as written, would the listener hear two distinct people having a conversation — listening, reacting, interrupting and sometimes choosing not to speak — rather than two voices taking turns reading a script? If not, rewrite it.

## Worked example

Delia interrupting William's telling of the Tokyo train account — the cut-in kept short, per the restraint band:

```json
{
  "segment_title": "Tokyo Train Rules",
  "events": [
    { "id": "e1", "speaker": "WILLIAM", "kind": "line",
      "text": "So there she is, ten minutes of sitting in an hour of standing, and she thinks",
      "place": { "rel": "start" } },
    { "id": "e2", "speaker": "DELIA", "kind": "cut_in",
      "text": "She thinks she's safe.",
      "place": { "rel": "cut_in", "of": "e1" } },
    { "id": "e3", "speaker": "NONE", "kind": "pause", "text": "",
      "place": { "rel": "after", "of": "e2", "length": "short" } },
    { "id": "e4", "speaker": "DELIA", "kind": "line",
      "text": "Until a hand reaches out and takes hold of her knee.",
      "place": { "rel": "after", "of": "e3" } }
  ]
}
```

*End of joint draft v0.2.*
