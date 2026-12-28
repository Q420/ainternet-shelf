# CODE SURVEY — PaperButterfly adoption tree (read-only, first-hand)

Surveyed: 2026-12-28 (overnight scope run). Tree: `~/workspace/pb-build/tree-adoption/PaperButterfly-main`.
Scope of the survey: the Android/Kotlin app (`android/app/src/main/java/com/xhyyxl/paperbutterfly/`, abbreviated below as `src/…`) plus spot checks of the Swift side where noted. Evidence only — no design, no recommendations. Anything not verified is marked UNCHECKED.

---

## 1. Tool system: AgentLoop / ToolRegistry, and the twins' bypass

**Verdict: PRESENT (tool system) / the twins' chat path bypasses it — confirmed at a specific file/line.**

### AgentLoop and ToolRegistry

- `src/domain/agent/AgentLoop.kt` — `internal class AgentLoop` (L9), implements `ChatResponder`.
  - `respond()` (L10) runs `run()` and then `CardCompletion(client).finish(...)` (L12).
  - `run()` (L17) creates a `ToolRegistry` (L20) and loops over phases `SAMPLING → DISPATCH → FINAL_ANSWER`: in SAMPLING it samples the model with `registry.definitions()` as the tool list; in DISPATCH it executes the pending call via `registry.execute(call, state)` (L87); in FINAL_ANSWER it samples once more with the tool-result transcript.
  - `respondOnce()` (L15) is a different entry point: `client.sample(ModelStep(request)).text` — exactly one model sample, no registry, no loop. (`ModelStep`'s `tools` parameter defaults to `emptyList()` — `src/domain/agent/ModelClient.kt` L13–21.)
- `src/domain/agent/ToolRegistry.kt` — `internal class ToolRegistry` (L10).
  - `definitions()` (L43) assembles the offered tools: web-research session tools, creation tools, `use_native_web_search`, `report_progress`, the skill tool (`read_skill`, via the request's `appGuide`), and the character-draft tool (via `characterCreator`).
  - `execute()` (L61) dispatches a call: creation tools, native search, `CharacterDraft.TOOL`, `BundledSkill.TOOL_NAME` (→ `guide.read(...)`), web-research session tools; enforces an action limit.
- The design intent is stated in code: `src/domain/ChatResponder.kt` L32 — "A turn-scoped responder. Only ordinary chat runs tools and card completion."

### How the ordinary conversation path uses them

- `src/ui/chat/ChatViewModel.kt` L564 (factory): the `DirectTurnExecutor` is constructed with `AgentLoop(ModelClient(application.modelProvider::sample))` as its `chatResponder`.
- `src/ui/chat/ReplyTask.kt` (ordinary branch): builds a full `ChatRequest` (L264) including `webResearch = research` (L286), `creationTools = creationTools` (L287), `appGuide = BundledSkill.paperButterflyDocs(appContext)` (L288), `characterCreator = BundledSkill.characterCreator(appContext)` (L289), `agentCheckpoint = checkpoint` (L290), and calls `chatResponder.respond(request)` (L294) — i.e. the full AgentLoop.

### The twins' bypass point

- `src/ui/chat/ReplyTask.kt` L102–104: at the top of `ReplyTask.execute`, **any** conversation with `characterId != null` returns immediately into `executeCharacterReply(...)`. The comment at L101 (translated): "Character conversations take simple Q&A; they do not go through the Agent engine (no search, no tools, no context pipeline)."
- `executeCharacterReply` (L595) has a twins-specific branch (L608 onward) that assembles system text via `TwinsContext.prepareAndAssemble(...)` (L645), then builds its `ChatRequest` at L692 with `webSearchEnabled = false` and **without** setting `webResearch`, `creationTools`, `appGuide`, `characterCreator`, or `agentCheckpoint` (all default to null in `ChatRequest`, `src/domain/ChatResponder.kt` L13–31).
- The request is sent via `chatResponder.respondOnce(request)` (`ReplyTask.kt` L713) — the single-sample entry point above. No `ToolRegistry` is created on this path, and no tool definitions are offered to the model.
- One related use inside the twins' machinery: `TwinsContext`'s sitting fold also calls `responder.respondOnce(ChatRequest(...))` (`src/twins/TwinsContext.kt` L244) with `webSearchEnabled = false` and no tool fields — a single-sample call used to fold the sitting carry, not to execute tools.

---

## 2. Skills: BundledSkill

**Verdict: PRESENT as a mechanism / ABSENT from the twins' path.**

- `src/domain/agent/BundledSkill.kt` — `class BundledSkill` (L11).
  - Loads a skill from app assets at path `"${AppLocalization.language.tag}/$name/SKILL.md"` (`load()`, L42), parses a single-line front matter (`name:` / `description:`) plus level-two (`## `) topic headings (`parse()`, L52–71).
  - Two bundled instances: `paperButterflyDocs(context)` → skill `paperbutterfly-docs` (L38), and `characterCreator(context)` → skill `character-creator` (L39).
  - The skill files live in the repo at `Packages/PaperButterflyCore/Sources/PaperButterflyCore/Skills/{en,zh-Hans}/{paperbutterfly-docs,character-creator}/SKILL.md` and are wired into the Android assets by `android/app/build.gradle.kts` L34 (`bundledSkills` dir) and L73 (`assets.srcDir(bundledSkills)`).
  - `read_skill` mechanism: the skill exposes a tool definition named `read_skill` (`TOOL_NAME`, L34) via `definition()` (L16); when the model calls it, `ToolRegistry.execute` routes it to `guide.read(arguments)` (`ToolRegistry.kt` L84 in the read order — the `BundledSkill.TOOL_NAME` branch of `execute`), and `BundledSkill.read()` (L24) validates `{name, topic}` and returns the topic's Markdown body, or `{"error":"invalid_skill_or_topic"}`.
- Twins' path: `executeCharacterReply`'s `ChatRequest` (ReplyTask.kt L692) does not set `appGuide` or `characterCreator`, and the path never constructs a `ToolRegistry`, so `read_skill` is never offered or invoked for the twins. `TwinsContext`'s fold request (TwinsContext.kt L244) likewise sets neither field. A tree-wide grep for `BundledSkill` outside `domain/agent/`, `ChatResponder.kt`, `ModelClient.kt`, `ReplyTask.kt` (ordinary branch only) and tests returned no other call sites.

---

## 3. Feeds / RSS

**Verdict: ABSENT (no feed polling, no RSS/Atom parsing, no scheduled retrieval anywhere in the Android tree).**

- Case-insensitive grep for `rss`, `atom`, `feed` over `android/app/src/main/java` returned exactly three hits, none of them feed machinery:
  - `src/twins/TwinsContext.kt` L496–499: reads a `feeds` array out of a twin's genesis/certificate JSON and renders the names as text inside the assembled context ("feeds: …"). This is record data being quoted into a prompt — no retrieval, no parsing of any feed.
  - One further hit in `src/updates/UpdateViewModel.kt` was a substring false positive in unrelated update-signature code — a non-hit.
- No RSS/Atom parser library in the Android build: grep for `rome|rss|feed` in `android/app/build.gradle.kts`, `android/build.gradle.kts`, `android/settings.gradle.kts` returned nothing.
- No polling: grep for `poll` over the Android main source returned only video-task UI polling in `src/ui/chat/ChatScreen.kt` L412–420 (lifecycle observer for a submitted video task), unrelated to feeds.
- Spot check of the Swift side (`Packages/`, `PaperButterfly/`, `--include="*.swift"`) for `RSS|Atom` returned only the word "atomic" (file-write options). No feed implementation found there either.
- Web research exists but is request-driven, not feeds: `WebResearchSession` / `WebPageReader` (`src/domain/WebResearch.kt`, `src/domain/WebPageReader.kt`) run inside a user turn via the tool system in §1. UNCHECKED: whether any docs under `docs/` describe a planned feed feature (docs were not surveyed for this item).

---

## 4. Cycle / scheduler machinery for the twins

**Verdict: ABSENT — no autonomous cycle runner or scheduler runs the twins; everything twin-related executes inside a user-initiated chat turn.**

- No WorkManager: grep for `WorkManager|Worker|PeriodicWork` over the Android main source returned no hits, and `android/app/build.gradle.kts` has no `work-runtime` / WorkManager dependency.
- No AlarmManager / JobScheduler / foreground service: grep for `AlarmManager|JobScheduler|startForegroundService|ForegroundService|setExact|setRepeating|scheduleAtFixedRate` returned no hits.
- `AndroidManifest.xml` declares exactly one activity (`.MainActivity`) and one provider (`androidx.core.content.FileProvider`) — no `<service>`, no `<receiver>`, no boot receiver.
- All `delay(...)` hits in the Android main source are UI or in-turn retry delays (e.g. `ChatScreen.kt` typing/reveal intervals; `ReplyTask.kt` L447 a 4 s retry delay inside a turn) — none schedule future work.
- The twins' own vocabulary in code is the **sitting**, not an autonomous cycle: `src/twins/TwinsContext.kt` is a context assembler + sitting fold (header L18–19; `prepareAndAssemble` runs the fold "if the live stretch has outgrown the verbatim window", L88) and it is invoked from `ReplyTask.executeCharacterReply` — i.e. only when the user sends a message in the twin's conversation. `TwinsProjection` is likewise triggered from `TwinsSeed.install` / context assembly, not from any timer.
- The only `CoroutineScope(...).launch` outside UI/ViewModel lifecycles found is the first-launch seed in `PaperButterflyApplication.onCreate` (see §7) — a one-shot migration, not a cycle.
- Spot check of the Swift side for `BGAppRefresh|BGProcessingTask` returned no hits.

---

## 5. App start destination

**Verdict: the premise does not match this tree — there is no "Life" surface or route in the Android app; the start destination is the Conversations tab.**

- `src/ui/navigation/AppNavHost.kt` L255: the root `NavHost` is declared with `startDestination = Routes.CONVERSATIONS_TAB`.
- Nested graphs: Conversations graph starts at `Routes.CONVERSATIONS` (L286), Characters graph at `Routes.CHARACTERS` (L333), Settings graph at `Routes.SETTINGS` (L371).
- The tab bar (`AppNavHost.kt` L97–104) has exactly three tabs: Conversations ("对话"), Characters ("角色"), Settings ("设置"). `Routes.kt` defines no other top-level destination.
- A grep for `Life` as a surface/route name over the Android main source returned only the phrase "Digital Life" in a `TwinsContext.kt` comment (L18). No route, tab, or composable named "Life" exists in this tree.
- Note for the reader: if a shipped build opens on a surface called "Life", that surface is not in this Android tree — UNCHECKED against the iOS app and against any other build branch.

---

## 6. Attachments (non-image files in chat)

**Verdict: ABSENT — chat attachments are image-only end to end; there is no non-image file attachment path.**

- The chat composer offers exactly two attachment sources, both image-only:
  - Gallery: `ActivityResultContracts.PickMultipleVisualMedia(maxItems = 8)` (`src/ui/chat/ChatScreen.kt` L450–453), launched with `PickVisualMediaRequest(PickVisualMedia.ImageOnly)` (L644).
  - Camera: `ActivityResultContracts.TakePicture()` (L459).
  - The composer itself (`ChatScreen.kt` L631–652) exposes only `onOpenCamera`, `onOpenGallery`, `onSend`, `onStop` — no generic file picker. No `ActivityResultContracts.OpenDocument` / `GetContent` call exists anywhere in the chat UI (grep over the whole Android main source found `OpenDocument`/`GetContent` nowhere; the only `StartActivityForResult` in chat is `GeneratedImageCard.kt` L79, which *exports* a generated image to a user-chosen document — outbound save, not an inbound attachment).
- The attachment data model is image-typed at every layer:
  - Draft: `DraftImageAttachment(id, mimeType = "image/jpeg", data: ByteArray)` (`src/domain/VisionModels.kt` L45); `ChatViewModel` holds only `_imageAttachments: List<DraftImageAttachment>` (`ChatViewModel.kt` L148).
  - Persisted: `PersistedMessageImageAttachment(id, fileURL, mimeType = "image/jpeg", visionAnalyses)` (`VisionModels.kt` L35), stored on the message as `imageAttachmentsJson`; the turn-event form is `UserAttachmentPayload(id, fileURL, mimeType = "image/jpeg", visionAnalyses)` (`src/domain/TurnEventStream.kt` L16–22).
  - Storage/decoding assumes images: `ImageAttachmentStore.imageForRequest` decodes with `BitmapFactory` and re-encodes as JPEG (`src/domain/ImageAttachmentStore.kt` L74–110); `persist` (L143) writes `PersistedMessageImageAttachment`s.
  - Provider encoding assumes images: in `OpenAICompatibleProvider.prepareCompletion`, attachments become `image_url` parts with a `data:image/jpeg;base64,…` URL (L182–196), and only when `model.hasVisionCapability()`.
- Consequence in evidence terms: a non-image file (e.g. PDF, text, audio) cannot be picked, stored, or sent through any code path found. A19 parity for non-image attachments is not wired — not partially: there is no generic-file branch to be partial in. (The twins' character path additionally skips the image-understanding pipeline entirely — `ReplyTask.kt` L101 comment and §1 — so even image attachments on a character/twin turn ride only as raw history attachments into the provider encoding above; whether the twins' seeded conversations surface the composer attach buttons is a UI-state question — UNCHECKED.)

---

## 7. TwinsSeed.install and PaperButterflyApplication.onCreate

**Verdict: PRESENT as described — the install is wrapped in a bare `runCatching` with no failure handling and no logging anywhere on the path.**

- `src/PaperButterflyApplication.kt` L79–88 (`onCreate`): after `AppLocalization.initialize` and `OpenUIRuntime.initialize`, it launches a coroutine on `CoroutineScope(SupervisorJob() + Dispatchers.IO)` and inside it:
  - L85–87: `runCatching { com.xhyyxl.paperbutterfly.twins.TwinsSeed.install(this@PaperButterflyApplication, database, apiKeyStore) }` — the `Result` is discarded: no `.onFailure`, no `Log`, no retry, no user-visible signal.
- `src/twins/TwinsSeed.kt`: `object TwinsSeed` (L48); `suspend fun install(context, database, apiKeyStore)` (L120) loops `twins()` calling `installTwin(...)` (L122–124). A grep for `Log.`, `println`, `onFailure` over both `TwinsSeed.kt` and `PaperButterflyApplication.kt` returned **zero hits** — a failure inside `install` (or inside either twin's `installTwin`) is swallowed silently and leaves no trace in logcat, in the record package, or in the UI. (Contrast inside the same codebase: `TwinsContext`'s fold path does write failure records — `sitting.fold_failed` — into the twin's own record log, TwinsContext.kt L147–149; the seed/install path has no equivalent.)

---

## 8. Provider tool-call parsing, and where the results go in the twins' path

**Verdict: parsing is PRESENT in the provider (ordinary path) / in the twins' path tool calls are never requested and any emitted calls are dropped, not executed and not surfaced.**

### Where parsing happens (ordinary path)

- `src/domain/OpenAICompatibleProvider.kt`, `internal suspend fun sample(step: ModelStep)` (L306):
  - When `step.tools` is **non-empty**, streamed chunks go through `ResearchDraft.append(payload)` (L428), which accumulates `tool_calls` fragments by index — id, function name, and argument-string concatenation (L437–452).
  - After the stream ends, calls are validated (≤8, unique ids, size caps) and converted: `ModelReply(answer, calls.map { AgentToolCall(it.id, it.function.name, it.function.arguments) }, …)` (L385–387). `AgentToolCall` is defined in `src/domain/agent/ModelClient.kt` L35.
  - From there, in the ordinary path, `AgentLoop.run` receives the calls in `ModelReply.calls`, accepts them into `AgentState`, and executes them in its DISPATCH phase via `ToolRegistry.execute` (§1).
  - When `step.tools` is **empty**, a different consumer runs (`consumeJSONPayload`, L466) which extracts only text/reasoning/web-search events — `tool_calls` in the payload are not read at all.

### In the twins' path

- The twins' request is sampled through `AgentLoop.respondOnce` = `client.sample(ModelStep(request))` with the default `tools = emptyList()` (AgentLoop.kt L15; ModelClient.kt L13–21). Therefore:
  - No `tools` array is sent in the request body (`prepareCompletion` sets `tools = … researchTools.ifEmpty { null }`, OpenAICompatibleProvider.kt L207–208), so a conforming model has nothing to call.
  - If a model nevertheless emitted tool-call markup/calls, the empty-tools consumer branch would ignore the `tool_calls` payload, and `respondOnce` returns only `.text` — `ModelReply.calls` is discarded by construction.
  - Nothing on the character/twin path executes a tool call or renders one as a distinct UI element; the reply text (whatever the model wrote, including any tool-shaped JSON it produced as text) is completed as the assistant message via `completeAssistantReply(assistantMessage, reply, env)` (ReplyTask.kt, end of `executeCharacterReply`, L718).
- UNCHECKED: whether the Gemini/Anthropic format translation (`AnthropicMessages.Response().translate`) preserves or drops tool-call blocks on Rowan's lane — the translation code was not read for this item; the twins'-path conclusion above holds regardless, because the request is made with no tools and the response is consumed through the text-only branch.

---

## Summary table

| # | Item | Verdict |
|---|------|---------|
| 1 | AgentLoop / ToolRegistry; twins' bypass | PRESENT; bypass confirmed at `ReplyTask.kt` L102–104 + L713 (`respondOnce`) |
| 2 | BundledSkill / `read_skill`; twins' use | PRESENT (ordinary path only); ABSENT from twins' path |
| 3 | Feeds / RSS / scheduled retrieval | ABSENT |
| 4 | Twins cycle / scheduler machinery | ABSENT (sitting fold runs only inside a user turn) |
| 5 | Start destination = "Life" surface | NOT FOUND in this tree — start is `Routes.CONVERSATIONS_TAB` (`AppNavHost.kt` L255); no "Life" route exists |
| 6 | Non-image file attachments | ABSENT — attachments are image-only at picker, model, storage, and provider layers |
| 7 | `TwinsSeed.install` under `runCatching`, unlogged | PRESENT as described — bare `runCatching` (`PaperButterflyApplication.kt` L85–87), zero logging on the path |
| 8 | Tool-call parsing → twins' path fate | Parsing PRESENT (`OpenAICompatibleProvider.kt` L428/L385); in twins' path calls are never requested and any emitted calls are dropped (text-only return) |
