# VERIFICATIONS — PHONE WRITING LANE/CREDENTIALS AND CLOCK BASIS

**Date:** 2026-12-23  
**Source inspected:** `~/workspace/night-service/syncfm-rebuild/`, the 9.1.1 tree, package `ca.mrnight.syncfm911`  
**Build configuration inspected:** `build_rebuild.py`, selected with the `9.1.1` configuration  
**Reference documents:** `SCOPE-FULL-LOOP-TEST-APP-2026-12-23.md`; `trigger-audit/TRIGGER-AUDIT.md`  
**Method:** read-only source and package-configuration inspection. No source was changed, no credential was reproduced, and no external model lane or API was called.

## Verdicts in plain words

### 1. Lane and credentials

The inherited 9.1.1 writing chain has a hard-coded four-entry cascade:

1. NVIDIA — `nvidia/nemotron-3-ultra-550b-a55b`
2. NVIDIA — `nvidia/nemotron-3.5-lightning-30b-a3b`
3. Groq — `openai/gpt-oss-120b`
4. OpenRouter — `nvidia/nemotron-3-ultra-550b-a55b:free`

The credential standing is:

- **NVIDIA: PRESENT**
- **Groq: PRESENT**
- **OpenRouter: ABSENT**

Thus the effective configured cascade has three model entries, but only two independent credentialed provider families: NVIDIA and Groq. The two NVIDIA entries share the same `nvidia` credential entry. OpenRouter is skipped by the code because it is unkeyed.

The configuration is **statically attempt-ready but not verified usable**. It contains enough configured lane access for the code to attempt both the Writer call and the Producer-inspection call without human assistance. It does **not** prove that either present credential is valid, that the named models are available to the relevant account, that quota remains, or that the phone can reach and complete a call to either provider. The only concrete missing item in the full four-entry cascade is the OpenRouter credential. The missing item for Alex's stronger word “verified” is operational proof, not another field visible in the source.

### 2. Clock basis

The clock is a **hybrid**:

- the block identity, `absHour`, is an **epoch-hour number** — elapsed milliseconds since the Unix epoch divided by 3,600,000, so its changes are aligned to the top of the UTC hour;
- the schedule hour, current minute and current date are interpreted through **`Calendar.getInstance()`**, meaning the device’s default time zone at the moment each helper is called;
- no explicit station time zone, named time-zone ID, UTC zone object or persisted zone selection appears in the 9.1.1 source.

The main paths share the same `absHour` identity, so they are internally consistent for a device whose default zone has a whole-hour offset. They are not a pure local-clock design: in a fractional-hour-offset zone, `absHour` changes in the middle of the local clock hour while the schedule is still selected by local hour-of-day. Daylight-saving repeated and skipped local hours are likewise not specially reconciled. A separate metadata inconsistency is that a produced block’s manifest date is the production date current when it is made, not necessarily the local date of its target `absHour`.

The code therefore proves the intended reckoning and its edge cases. It does not prove the time zone, clock accuracy or boundary behaviour of Ben’s actual phone during a run.

---

# INSPECTION 1 — THE PHONE'S WRITING LANE AND CREDENTIALS

## 1.1 How the lane client is wired

`Production.produce()` creates a new `LaneClient` for each production run from the packaged asset named `embedded-keys.txt`:

- `java/ca/mrnight/syncfm911/Production.java:151-152`

`MainActivity` creates a second `LaneClient` from the same asset solely so the setup drawer can display each lane’s keyed standing:

- `java/ca/mrnight/syncfm911/MainActivity.java:156-157`
- `java/ca/mrnight/syncfm911/SetupDrawer.java:879-891`

The setup drawer’s key display is read-only; the source contains no runtime path for entering or replacing a lane credential. Credentials are therefore package-time configuration, not phone-side settings. The relevant read-only status construction is also described at:

- `java/ca/mrnight/syncfm911/SetupDrawer.java:52-53`
- `java/ca/mrnight/syncfm911/SetupDrawer.java:332-339`

The manifest grants the application Internet access:

- `build-work/AndroidManifest911.xml:3,9`

That permission proves the app is allowed to attempt network calls. It does not prove reachability or provider acceptance.

## 1.2 The exact cascade in the code

The cascade is hard-coded in `LaneClient.CASCADE`:

- declaration and all four entries: `java/ca/mrnight/syncfm911/LaneClient.java:43-60`

| Order | Provider endpoint in code | Model, in the code’s own string | Credential label | Credential standing |
|---:|---|---|---|---|
| 1 | NVIDIA, `integrate.api.nvidia.com/v1/chat/completions` | `nvidia/nemotron-3-ultra-550b-a55b` | `nvidia` | **PRESENT** |
| 2 | NVIDIA, `integrate.api.nvidia.com/v1/chat/completions` | `nvidia/nemotron-3.5-lightning-30b-a3b` | `nvidia` | **PRESENT** |
| 3 | Groq, `api.groq.com/openai/v1/chat/completions` | `openai/gpt-oss-120b` | `groq` | **PRESENT** |
| 4 | OpenRouter, `openrouter.ai/api/v1/chat/completions` | `nvidia/nemotron-3-ultra-550b-a55b:free` | `openrouter` | **ABSENT** |

`LaneClient.call()` walks the array in that order, skips a lane whose credential label is absent, and returns the first non-empty response:

- `java/ca/mrnight/syncfm911/LaneClient.java:104-119`

Consequently:

- failure of the first NVIDIA model can fall through to the second NVIDIA model, but both depend on the same NVIDIA credential;
- failure or rejection of that credential can still fall through to Groq;
- OpenRouter cannot be reached in the delivered configuration because the code skips it before making a request.

The per-call output ceiling is 3,200 tokens:

- `java/ca/mrnight/syncfm911/LaneClient.java:29`

No conclusion about provider context limits, account quota or rate limits can be drawn from that constant.

## 1.3 How the credentials enter the build

The runtime code expects an asset, but the key source itself is not stored inside the `syncfm-rebuild` tree. The build script defines an external key-source path and, for the 9.x configurations, fails if that source is absent; it then writes the source directly into the APK as `assets/embedded-keys.txt`:

- external source definition: `build_rebuild.py:118-121`
- 9.1.1 configuration selection: `build_rebuild.py:100-105`
- absence check and APK entry: `build_rebuild.py:463-473`

A presence-only check was made against both the build’s current key source and the delivered 9.1.1 APK’s `assets/embedded-keys.txt` entry. The check recorded only the PRESENT/ABSENT results in the table above. No credential value, fragment or reversible representation is included in this report.

The parser’s own acceptance rule is syntactic: it accepts the labels `nvidia`, `groq` and `openrouter`, and stores a value only when the text after the label is longer than eight characters:

- `java/ca/mrnight/syncfm911/LaneClient.java:63-84`

Therefore **PRESENT** in this report means only:

1. an entry for that label is in the packaged key asset; and
2. `LaneClient` would load it under its own rule.

It does not mean the provider would accept it.

The drawer's `keyed(lane)` method exposes the same presence-only fact and no value:

- `java/ca/mrnight/syncfm911/LaneClient.java:87-102`
- `java/ca/mrnight/syncfm911/DrawerRoom.java:31-41`

## 1.4 Which production calls actually use the lanes

In the current 9.1.1 `Production` code, the model client is called for:

1. **the Writer’s script**, using the Writer packet plus the broadcast skill as the system text:
   - `java/ca/mrnight/syncfm911/Production.java:216`
2. **the Producer’s inspection verdict**, using the Producer packet:
   - `java/ca/mrnight/syncfm911/Production.java:230`

Those calls repeat inside the write/inspect/render attempt loop.

The Scout stage does **not** make a `LaneClient` call in `produce()`. Its packet text is loaded and passed to `scoutSupply()`:

- packet loading: `java/ca/mrnight/syncfm911/Production.java:151-160`
- Scout entry point: `java/ca/mrnight/syncfm911/Production.java:413-416`

Inside that method the supply is assembled by live RSS fetching, told-register filtering, the local Reddit bank and YouTube oEmbed checks, not by a model call:

- live feed definitions: `java/ca/mrnight/syncfm911/Production.java:58-64`
- Scout fetch/filter path: `java/ca/mrnight/syncfm911/Production.java:413-585`
- oEmbed check: `java/ca/mrnight/syncfm911/Production.java:587-603`

This matters to the meaning of “writing chain”: the inherited phone chain is not a model call at every desk. Its model-dependent gates are the Writer and Producer inspection. If either call returns no text after the keyed cascade is exhausted, production fails rather than falling back to a local fake:

- Writer failure: `java/ca/mrnight/syncfm911/Production.java:216-225`
- inspection failure: `java/ca/mrnight/syncfm911/Production.java:230-245`
- no-fake-fallback statement in `LaneClient`: `java/ca/mrnight/syncfm911/LaneClient.java:10-25`

## 1.5 Completeness verdict

### Proven from source and package configuration

- The lane order, providers, endpoints and model strings are identified exactly.
- NVIDIA and Groq credentials are **PRESENT** under the app’s own parser rule.
- The OpenRouter credential is **ABSENT**, and that lane is skipped.
- The delivered APK contains the expected embedded-keys asset entry.
- The app has Internet permission and code paths for both model-dependent production calls.
- No additional lane, account login or phone-side credential entry is configured in the 9.1.1 source.

### Exactly what is missing

1. **OpenRouter credential — ABSENT.** This is the only concrete missing credential in the configured cascade.
2. **Proof that the present credentials are valid.** Source inspection cannot distinguish a live credential from an expired, revoked, mistyped, wrong-account or otherwise unacceptable string that merely satisfies the parser’s length rule.
3. **Proof that the named models are available to those accounts at run time.** The model strings are present; entitlement and current provider availability are not source facts.
4. **Proof of remaining quota/rate capacity and successful network completion on the phone.** No lane call was made during this inspection, by instruction.

### Plain conclusion

The phone’s inherited writing configuration is **identified and populated enough to attempt unaided model calls through NVIDIA or Groq**. It is **not verified as a usable writing lane** in the operational sense Alex required. Calling it verified would need evidence from an actual accepted provider response under the intended run conditions; the source alone cannot supply that evidence.

## 1.6 Difference from the scope paper

There is **no factual contradiction** between the code and the scope paper on the points the paper states:

- The paper says the desk papers bind no model and that the 9.1.1 cascade is an as-built fact rather than a design ruling: `SCOPE-FULL-LOOP-TEST-APP-2026-12-23.md`, §3.4.
- The paper says which lanes the in-phone chain calls and whether the shipped keys are valid were **UNCHECKED**, and specifically carries the old cascade’s last resort as unkeyed: §3.4 and §8, question 10.

This inspection narrows the paper’s unchecked point as follows:

- the code—not the desk papers—does bind the exact four model strings listed above;
- the last-resort OpenRouter credential is confirmed **ABSENT**;
- NVIDIA and Groq are confirmed **PRESENT** as parser-loadable entries;
- validity remains unproven, so the paper was right not to treat presence as verification.

A second distinction must not be blurred: the inspected cascade belongs to the inherited 9.1.1 `Production.produce()` shape. The scope paper says that old shape is what the proposed build replaces (§2 and §3.4), and its §8, question 10 says the lane set for the new chain is not yet a record-made decision. The current hard-coded cascade therefore must not be mistaken for a lane decision already made for the full-loop build.

## 1.7 Unproven remainder — Inspection 1

The following remain unproven after this inspection:

- whether the NVIDIA credential is accepted by NVIDIA;
- whether the Groq credential is accepted by Groq;
- whether either account can currently serve the exact named models;
- whether quota, rate limits or provider policy would allow a complete Writer call and a complete inspection call;
- whether Ben’s phone, network and Android background state would allow those calls to complete during playback;
- whether the rest of the inherited production chain—live supply, render and review—would complete even if a lane call succeeds.

Those are runtime facts. They cannot be settled by reading the source.

---

# INSPECTION 2 — THE CLOCK BASIS

## 2.1 The foundation: one identity, two kinds of reckoning

### A. `absHour` is an epoch-hour identity

`Store.currentAbsHour()` takes the current instant in milliseconds and divides it by 3,600,000:

- `java/ca/mrnight/syncfm911/Store.java:230-233`

That number is the count of whole hours since the Unix epoch. Its boundary is therefore the top of the **UTC hour**, regardless of the device’s local offset. The code comments call the result “device-local,” but the arithmetic itself does not use a local hour field:

- comment and method: `java/ca/mrnight/syncfm911/Store.java:229-233`
- the same “device timezone” description in Production’s header: `java/ca/mrnight/syncfm911/Production.java:17-21`

### B. Local wall-clock labels come from the device default zone

`Store.hourOfDay(absHour)` creates a `Calendar` with `Calendar.getInstance()`, sets it to the start instant of the given epoch hour, and reads `HOUR_OF_DAY`:

- `java/ca/mrnight/syncfm911/Store.java:236-240`

`Calendar.getInstance()` uses the device’s default time zone at that call. The source names no zone and never calls `setTimeZone`; a repository search of the 9.1.1 source, shared `syncfm` package, build script and generated 9.1.1 manifest found no explicit `TimeZone`, `ZoneId`, UTC/GMT zone selection or named zone such as America/Dawson_Creek.

The current minute and date use the same default-zone source:

- current minute: `java/ca/mrnight/syncfm911/Store.java:243-245`
- current local date: `java/ca/mrnight/syncfm911/Store.java:248-255`

### C. A local date/hour can be converted back to the same identity

`Store.absHourFor(date, hour)` creates a default-zone `Calendar`, sets the supplied local year, month, day and hour, zeroes minutes/seconds/milliseconds, and divides the resulting instant by 3,600,000:

- `java/ca/mrnight/syncfm911/Store.java:210-224`

It is used for the shipped block’s adoption, where the manifest’s local date and hour are converted to the folder’s `absHour`:

- `java/ca/mrnight/syncfm911/Store.java:156-173`

Thus the design is not “UTC instead of local” or “local instead of UTC.” It is:

> **an epoch/UTC-aligned hour counter for identity and storage, interpreted as a schedule through the device’s default local time zone.**

## 2.2 Schedule lookup

Production receives an `absHour`, converts that exact target—not the time at completion—to a local hour-of-day, and asks for that hour’s brief:

- `java/ca/mrnight/syncfm911/Production.java:142-144`

`producerBrief()` then finds the `HH:00` section in `rundown.txt` and takes text until the next hour marker:

- `java/ca/mrnight/syncfm911/Production.java:355-385`

**Finding:** schedule lookup is target-based and local-hour based. A production job that starts for the next hour does not accidentally select the current hour merely because it is still the current hour when the job begins; it derives its schedule from its assigned `absHour`.

## 2.3 Play-start and join position

At play-start, `BlockPlayer.startStation()`:

1. obtains `Store.currentAbsHour()`;
2. treats that value as the current block’s identity;
3. loads `rendered-chunks/<absHour>/block.txt` through the store;
4. requests production for the current hour if needed and for `now + 1` in either case.

Anchors:

- play-start selection and requests: `java/ca/mrnight/syncfm911/BlockPlayer.java:396-418`
- folder identity: `java/ca/mrnight/syncfm911/Store.java:86-89`
- block loading: `java/ca/mrnight/syncfm911/BlockPlayer.java:419-431`

For the join position, `beginBlock()` reads the current **local minute** and asks the manifest for the item whose slot contains that minute:

- `java/ca/mrnight/syncfm911/BlockPlayer.java:435-455`
- slot selection: `java/ca/mrnight/syncfm911/BlockManifest.java:86-99`

**Finding:** play-start uses the epoch-hour identity to choose the folder and the device-local minute to choose the position inside the block. In a whole-hour-offset zone those two measures describe the same elapsed position in the local hour. In a fractional-hour-offset zone they do not: the folder identity changes at the UTC top of hour, which falls part-way through the local hour, while `joinAt()` is still being fed the local minute.

## 2.4 Boundary detection and switching

The player does not set an exact wall-clock alarm for the next boundary. During normal playback it re-reads `currentAbsHour()` when an item finishes and switches if the value has changed:

- `java/ca/mrnight/syncfm911/BlockPlayer.java:459-477`

If a block exhausts early, it either switches immediately when the epoch hour has already changed or starts the bridge and requests the next hour:

- `java/ca/mrnight/syncfm911/BlockPlayer.java:479-492`

`switchHour()` evicts the old folder, loads the new `absHour` folder if present, and requests the new current and next hours:

- `java/ca/mrnight/syncfm911/BlockPlayer.java:494-512`

While bridging over the carried track, a poll every 20 seconds re-reads `currentAbsHour()`, switches on a change, or loads a newly landed current block:

- `java/ca/mrnight/syncfm911/BlockPlayer.java:738-765`

A production completion for an hour other than the then-current hour does not force playback; it waits to be found by the folder-based turn logic:

- `java/ca/mrnight/syncfm911/BlockPlayer.java:361-384`

**Finding:** the *reckoning* used at the turn is the same `absHour` used at play-start and in production. The *detection* of the turn is event-driven—item completion or the bridge poll—not a precise boundary timer. Correct reckoning therefore does not by itself prove delivery exactly at the boundary if an item overruns.

## 2.5 Production clock

`Production.request()` preserves caller order in a linked set, short-circuits when the target folder already contains `block.txt`, and the single worker drains targets in request order:

- `java/ca/mrnight/syncfm911/Production.java:89-140`

The caller’s standing order is current hour first, then next hour:

- `java/ca/mrnight/syncfm911/BlockPlayer.java:396-418`
- `java/ca/mrnight/syncfm911/BlockPlayer.java:494-512`

Once `produce(absHour)` starts, the target remains fixed. Its schedule is derived from that target (§2.2), and its output is written to `renderedDir(absHour)`:

- `java/ca/mrnight/syncfm911/Production.java:142-152`
- `java/ca/mrnight/syncfm911/Production.java:255-263`
- `java/ca/mrnight/syncfm911/Store.java:86-89`

There is no explicit production-deadline comparison in `Production`—for example, no check that completion still precedes or falls within the target hour. Timeliness is therefore a consequence of when the work finishes and how the player’s turn logic then treats the folder, not a deadline enforced by the production class.

### Date metadata is not target-derived

A newly produced block’s manifest date is set from `Store.todayDate()` during production:

- `java/ca/mrnight/syncfm911/Production.java:263`

That is the local date **when production is running**, not a date derived from the target `absHour`. For a next-hour job crossing local midnight, the schedule hour comes from the target hour but the manifest date can belong to the previous local day.

This does not change ordinary playback selection: `BlockPlayer.loadBlock()` loads by folder identity and parses the manifest’s items; it does not reject or select a produced block by comparing its manifest date/hour with the folder. It is nevertheless a real end-to-end basis mix in the metadata:

- folder and schedule target: assigned `absHour`;
- manifest date: production-run date.

The shipped block is different: adoption does use its manifest date and hour to calculate the folder identity (§2.1C).

## 2.6 Consistency verdict

### Consistent in the central path

The following all use the same `absHour` identity:

- current block at play-start;
- next block requested at play-start;
- production request and output folder;
- production completion callback;
- hour-turn comparison;
- next block loaded at the turn;
- rendered-folder eviction.

The schedule is then consistently obtained by converting the target `absHour` to the device-default local hour-of-day. On a device set to a whole-hour-offset zone, the epoch-hour boundary and local top of hour coincide, so the identity and the local schedule describe the same hour.

### Where the bases mix or remain unreconciled

1. **Identity vs label:** `absHour` changes on the UTC hour; its schedule label is local. The source comments call the identity device-local, which is accurate only after the local conversion and only as an intended interpretation, not as the arithmetic of `currentAbsHour()`.
2. **No named station zone:** every local conversion uses the device default at call time. The app does not state or store the zone it is using. If the device default changes, existing epoch-hour folder identities remain stable, but the local hour/date assigned to a given identity by later calls can change.
3. **Fractional-hour offsets:** if the default zone’s offset from UTC is not a whole number of hours, the epoch-hour boundary falls inside the local hour. The source contains no offset correction to align `absHour` to the local top of hour.
4. **Daylight-saving transitions:** because local labels come from `Calendar`, a repeated local hour can be produced by two different `absHour` values and a skipped local hour by none. `absHourFor()`’s result for an ambiguous or nonexistent local date/hour depends on the platform Calendar’s resolution. The source has no explicit rule for either case.
5. **Produced-block date:** as §2.5 records, the manifest date is production-current, not target-derived. Playback ignores that mismatch, but the record a block carries is not wholly target-based.
6. **Boundary detection:** the turn is noticed at item boundaries or by a 20-second bridge poll, not by an exact scheduled boundary event. This is a delivery-timing limitation separate from the hour calculation.

### Plain conclusion

For the expected whole-hour-offset device setting, the code’s schedule lookup, play-start selection, production target and turn switching are **substantially consistent**: one epoch-hour identity runs end to end, and local time is used where a schedule label, minute position or date is needed.

The reckoning is **not purely local and not explicitly zoned**. Its weak points are exactly the places where the epoch-hour identity and default-local interpretation can diverge—fractional offsets, zone changes and daylight-saving transitions—and one metadata field, the produced block’s date, that is not derived from the target.

If a later decision changes this basis, the source surfaces it would have to touch are `Store.currentAbsHour()`, `Store.hourOfDay()`, `Store.absHourFor()`, `Store.minuteOfHour()`, `Store.todayDate()`, their `BlockPlayer` boundary/join callers, and `Production`’s target-hour/date construction. This report makes no recommendation about whether to change them.

## 2.7 Unproven remainder — Inspection 2

The following cannot be proven from the source:

- the actual default time zone on Ben’s phone during the 9.1.1 test or a future test;
- whether that phone’s clock was accurate and synchronized;
- whether the phone changed time zone, date or daylight-saving state during a run;
- how Ben’s specific Android version and time-zone database resolve an ambiguous or nonexistent local hour in `absHourFor()`;
- whether the app process remained alive and reached its item-boundary or bridge-poll checks at the relevant turn;
- whether a block was actually delivered at its boundary on the phone.

Those require a phone run and the resulting store/face evidence. They are not established by this code inspection.

---

# FINAL SUMMARY

| Question | Proven result | Unproven remainder |
|---|---|---|
| Which lanes does the inherited phone chain call? | NVIDIA Nemotron Ultra, NVIDIA Nemotron Lightning, Groq GPT-OSS 120B, then OpenRouter Nemotron Ultra Free, in that order | Whether the keyed providers accept the calls and serve those models at run time |
| Which credentials are in the build? | NVIDIA **PRESENT**; Groq **PRESENT**; OpenRouter **ABSENT** | Validity, account entitlement, quota and network completion |
| Is the lane configuration complete? | It is populated enough to attempt the Writer and inspection calls through two provider families; the full cascade lacks only the OpenRouter credential | It is not operationally verified as usable |
| How does the clock reckon a block? | `absHour` is an epoch-hour identity; schedule hour, minute and date are device-default local interpretations of that identity | The phone’s actual zone, clock accuracy and live boundary behaviour |
| Is the clock consistent end to end? | Yes in the central path for whole-hour-offset zones; no explicit zone is stored | Fractional-offset, zone-change and DST behaviour are unreconciled in source and unobserved on the phone |

**No changes were made by this inspection.**
