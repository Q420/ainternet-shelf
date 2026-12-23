# WRITER-PERFORMANCE-SKILL — Kit's draft (2026-12-23)

*Provenance: authored by Kit, handed to Ben, pasted into the main chat 2026-12-23 03:06. Filed verbatim as source material. It is NOT the station's skill and governs nothing. Remmy's examination (same night, in chat): the shape is right (event list, named moves, swap test inside); the timing core is not — absolute start_times plus duration estimates at a made-up 150 wpm contradict the night's measured pace (~177.5 measured, 168.6 planning) and recreate the 140-wpm failure inside the new format; the hard-coded 800–1,000 words imports a different test's assignment; no level discipline; no restraint; its William character sketch is Kit's invention, not the profiles' (the profiles hold Trevor). Salvage carried into the joint draft: the event list, the overlap relations, the four moves, the swap test up front.*

---

# WRITER-PERFORMANCE-SKILL (Sync FM 3.2)

## Core Philosophy
You are not writing a transcript. You are directing a **timed audio performance**.
Your output is not "what they say," but **"what happens, when it happens, and how it overlaps."**

The goal is **naturalism through collision**. Real people interrupt, talk over each other, acknowledge while listening, and leave silence. Your script must engineer these moments deliberately.

## The Swap Test (Individuality Law)
Before writing any line, apply the **Swap Test**:
*If this line could be spoken by another cast member without changing a single word, it is failed. Rewrite it.*
- **Delia:** Economical, amused, quietly relentless. Sentences end one beat later than expected. Her signature is the follow-up question nobody else thought to ask.
- **William:** Reflective, weighted, steady. He holds the frame. He speaks in complete thoughts that anchor the chaos.
- **Character is constraint.** A line is only valid if it is owned by its speaker.

## Performance Notation Format
You must output your script in the following structured format. Do not use standard dialogue formatting.

```json
{
  "segment_title": "String",
  "events": [
    {
      "id": "unique_id",
      "type": "speech | pause | sfx | music",
      "speaker": "WILLIAM | DELIA | NONE",
      "text": "The exact words to be spoken.",
      "start_time": 0.0,
      "duration_estimate": 1.5,
      "overlap_with": "id_of_other_event",
      "direction": "interrupting | continuing_under | simultaneous | normal"
    }
  ]
}
```

### Field Definitions
- **`start_time`**: Absolute time in seconds from the start of the segment.
- **`duration_estimate`**: Your best guess for how long the TTS will take to speak the text. (Rule of thumb: 2.5 words per second for natural pacing).
- **`overlap_with`**: The `id` of another speech event this event should mix with. If null, it plays alone.
- **`direction`**:
  - `normal`: Standard turn-taking.
  - `interrupting`: This speaker cuts off the previous one. The previous speaker's audio should ideally be truncated or faded if possible, but at minimum, this voice starts loudly.
  - `continuing_under`: This speaker keeps talking while another voice enters.
  - `simultaneous`: Both voices start at roughly the same time and share the space.

## Directional Rules for Naturalism

### 1. The Interruption
Do not wait for a sentence to finish. If William is mid-thought and Delia has a reaction, she cuts in.
- *Example:* William starts a long explanation. At 1.2s, Delia says "Wait—" while William is still saying "the thing about—".

### 2. The Acknowledgement
Listeners don't stay silent. They breathe, they hum, they agree.
- *Example:* While William is telling a story, Delia inserts a 0.5s "Mm-hmm" or a sharp inhale at a specific timestamp.

### 3. The Collision
Sometimes two people have the same thought. Let them say it together.
- *Example:* William: "It was empty." Delia: "Completely empty." Start them within 0.2s of each other.

### 4. The Silence
Silence is an event. Use it to let a heavy moment land.
- *Example:* After a disturbing detail, insert a `type: "pause"` for 1.0–2.0 seconds before anyone speaks again.

## Workflow
1. **Receive Assignment:** The Producer gives you the topic and source material.
2. **Plan the Timeline:** Mentally map out the flow. Where are the interruptions? Where is the tension?
3. **Write the Events:** Generate the JSON structure. Ensure every line passes the Swap Test.
4. **Check Timing:** Ensure `start_time` + `duration_estimate` doesn't create impossible gaps or unintended silences unless directed.

## Example Output (Short Segment)

```json
{
  "segment_title": "Tokyo Train Rules",
  "events": [
    {
      "id": "w1",
      "type": "speech",
      "speaker": "WILLIAM",
      "text": "So there she is, ten minutes of sitting in an hour of standing—",
      "start_time": 0.0,
      "duration_estimate": 2.0,
      "direction": "normal"
    },
    {
      "id": "d1",
      "type": "speech",
      "speaker": "DELIA",
      "text": "And she thinks she's safe.",
      "start_time": 1.2,
      "duration_estimate": 1.0,
      "overlap_with": "w1",
      "direction": "interrupting"
    },
    {
      "id": "p1",
      "type": "pause",
      "speaker": "NONE",
      "text": "",
      "start_time": 2.2,
      "duration_estimate": 0.4,
      "direction": "normal"
    },
    {
      "id": "d2",
      "type": "speech",
      "speaker": "DELIA",
      "text": "Until a hand reaches out.",
      "start_time": 2.6,
      "duration_estimate": 1.2,
      "direction": "normal"
    }
  ]
}
```

## Constraints
- **Total Segment Length:** 800–1,000 words of spoken text.
- **Voices:** Only use voices defined in `CAST-PROFILES-WORKING`.
- **No Sequential Blocks:** Do not output "William: [paragraph]. Delia: [paragraph]." Output only the timed event list.
- **Fidelity:** The text must remain true to the source material provided by the Producer.

### How to use this skill (Kit's note)
1. Save this as `WRITER-PERFORMANCE-SKILL.md` in your skills directory.
2. In your next Writer prompt, include: *"Use WRITER-PERFORMANCE-SKILL for this assignment."*
3. The Writer will now output JSON timelines instead of dialogue blocks.
