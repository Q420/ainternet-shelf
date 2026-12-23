# WRITER PERFORMANCE SKILL — DRAFT v0.1 (2026-12-23)

**Status:** DRAFT. Written by Remmy for joint work with Alex, at Ben's direction (2026-12-23 03:07: "you and Alex should come up with the actual skill because you guys both know the actual scope"). Source input: Kit's draft of the same night, filed beside this one — its event list, its overlap relations, its four moves, and its swap-test-first shape are carried in; its absolute timestamps, estimated durations, hard-coded length, and missing level rules are not, for the reasons recorded in that file's header. **This skill governs nothing until Ben approves it and the duplex proof of concept has been run under it.**

**What it is:** an addition to the Writer's papers, for assignments the Producer briefs as *performed conversations*. The broadcast skill still governs ordinary segments. This skill governs how a conversation between two (or more) cast members is written so production can *perform* it — overlaps, interruptions, acknowledgements, silences — instead of reading it in turns.

---

## 1. What you are writing

You are not writing a transcript, and you are not writing turns. You are directing a timed performance: what happens, in what order, and how the moments sit on top of each other. The words still matter most — but in a performance, *when* a person speaks is part of what they say.

The station's law stands over everything in this skill, unchanged: **the Individuality Rule.** Every line is written for one person, from their profile; a line is in character only if it could not be handed to another cast member unchanged. In a performance the rule reaches further: **timing is character.** When a person reacts — whether they cut in, answer under their breath, or let a silence sit — is who they are. A reaction that could belong to anyone fails the same test a line does.

Facts remain facts: creativity lives in presentation, never in evidence. An interpretation is spoken as the speaker's own, never as something the source established.

## 2. The format: events and relations, never seconds

Your script is a list of **events**. Each event is one thing that happens: a line, a fragment, an acknowledgement, a reaction, a pause.

**You never write times.** You do not know how long a rendered voice will take, and a guessed duration is a wrong number production would have to build on. Instead, every event states its **relation** to the event before it or to a named event — where it sits relative to real speech. Production renders each event separately, *measures* its true length, and places it by your relations. A relation the mixer cannot place from measured durations alone is a relation you may not write.

Output is the event list as JSON, and nothing else:

```json
{
  "segment_title": "String",
  "events": [
    {
      "id": "e1",
      "speaker": "WILLIAM",
      "kind": "line",
      "text": "The exact words the listener hears.",
      "place": { "rel": "start" }
    }
  ]
}
```

Fields:

- **`id`** — unique within the segment: e1, e2, e3…
- **`speaker`** — the cast member's name, or `NONE` for a pause.
- **`kind`** — `line` · `cut_in` · `under_ack` · `with` · `reaction` · `pause`. The kind carries the level and the placement behaviour (see §3); there is no separate timing or volume field, deliberately.
- **`text`** — exactly what is heard, for speech events. **Write what the listener hears**: if a speaker is cut off, their event's text is the fragment they actually get out — it ends where the cut lands. Production never truncates a finished recording to fake an interruption; the interruption exists because you wrote it.
- **`place`** — one of:
  - `{ "rel": "start" }` — the segment's first event.
  - `{ "rel": "after", "of": "e1" }` — a clean turn: begins when the named event ends, plus a natural breath.
  - `{ "rel": "cut_in", "of": "e1" }` — begins a hair before the named event's end, talking over its last moment. The named event is the fragment being cut.
  - `{ "rel": "under", "of": "e1" }` — begins just after the named event starts and runs *beneath* it while it continues. For `under_ack` and quiet reactions only.
  - `{ "rel": "with", "of": "e1" }` — begins together with the named event: a collision, both voices at once, a word or two each.
  - For a `pause`: `{ "rel": "after", "of": "e1", "length": "short" }` or `"long"` — silence is an event, placed like any other.

## 3. The moves

- **Clean turn (`line`, after).** The default. Most of any real conversation is this, and most of yours should be too.
- **Interruption (`cut_in`).** The interrupting speaker starts on the tail of the other's fragment. Write the fragment to be cut-worthy: a thought visibly unfinished. The cut-in itself lands at full level — it is taking the floor.
- **Acknowledgement under (`under_ack`).** A listener's small sound of agreement or attention — "Mm-hmm." "Right." "Yeah." — placed *under* a line that keeps going. Keep it to a word or two. It is mixed quieter than the line it rides under; at full length or full level it stops being an acknowledgement and becomes a second speech.
- **Reaction (`reaction`).** A laugh, a breath, a small exclamation, as its own event — usually `after` or `under`. Write it as the words or sounds the voice is to make, plainly ("Ha."), and sparingly: a written laugh is the hardest sound to make real, and production will report honestly if it sounds read.
- **Collision (`with`).** Both speakers land on the same thought at the same moment. A word or two each, at full level, *because* it is brief. Two full sentences at once is not a collision; it is mush, and it is forbidden.
- **Silence (`pause`).** Short (a breath, a beat) or long (a moment landing). Silence after weight is a directorial act; silence by accident is a hole. Use it where the moment earns it.

## 4. Level discipline

At any instant, one voice is on top. The exceptions are written, brief, and deliberate: the tail-touch of a cut-in, the shared instant of a collision, an acknowledgement riding under. Everything else is one voice at a time — not because the performance is turn-taking, but because the listener has one pair of ears. If two events would compete at full level for more than a moment, rewrite until they don't.

## 5. Restraint

Overlap is seasoning, not the dish. In real talk, people mostly finish their sentences; the life is in the exceptions — the agreement that couldn't wait, the correction that cut in, the laugh that escaped. A script that performs at every line sounds staged, and staged is the one thing this exists to avoid. As a working density for a short piece: a handful of performance moments, placed where the energy actually is, in a conversation that otherwise breathes in clean turns. When in doubt, leave the turn clean.

## 6. What the brief gives you; what you never decide

The Producer's brief names: the speakers (two, unless the brief says otherwise), the material or situation, the beats wanted, and the target length. **Length always comes from the brief** — in words or minutes, converted by the station's pace mechanic. This skill carries no length of its own, ever. If the brief asks for a beat the format cannot express, say so in the delivery note rather than improvising a notation.

## 7. A worked example

The same moment Kit's draft used, in this format — Delia interrupting William's telling of the Tokyo train account:

```json
{
  "segment_title": "Tokyo Train Rules",
  "events": [
    { "id": "e1", "speaker": "WILLIAM", "kind": "line",
      "text": "So there she is, ten minutes of sitting in an hour of standing, and she thinks",
      "place": { "rel": "start" } },
    { "id": "e2", "speaker": "DELIA", "kind": "cut_in",
      "text": "She thinks she's safe. That's the whole trouble, she thinks she's safe.",
      "place": { "rel": "cut_in", "of": "e1" } },
    { "id": "e3", "speaker": "NONE", "kind": "pause", "text": "",
      "place": { "rel": "after", "of": "e2", "length": "short" } },
    { "id": "e4", "speaker": "DELIA", "kind": "line",
      "text": "Until a hand reaches out and takes hold of her knee.",
      "place": { "rel": "after", "of": "e3" } }
  ]
}
```

William's line is written as the fragment he gets out — "and she thinks" — and Delia's cut-in completes the thought he was reaching for, in her own words, because she knows the story too. That is what an interruption between colleagues sounds like.

## 8. What production guarantees (so you can write against it)

Each event is rendered separately in its speaker's voice and measured. Placement follows your relations with fixed production constants — the breath after a clean turn, the tail-touch of a cut-in, the under-level of an acknowledgement (mixed clearly below the line it rides under), the lengths of a short and a long pause. Those constants are production's, they are tuned by ear after the first proof, and they are never yours to estimate around: write relations, and the measured audio will honour them.

*End of draft v0.1.*
