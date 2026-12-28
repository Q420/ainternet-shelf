# Image Diagnosis — twins reply as if no image was attached

Read-only code trace, 2026-12-28. Codebase: `~/workspace/pb-build/tree-adoption/PaperButterfly-main`,
Android app sources under `android/app/src/main/java/com/xhyyxl/paperbutterfly/` (paths below are
relative to that directory unless noted). Every claim is cited; "Verified" = read first-hand in the
code this session. "Inference" = reasoned from verified code + Ben's phone reports, not directly observed.

## Headline

The image is stored correctly and survives all the way into the reply task. It is dropped in the
**character/twin reply path**, which is text-only by construction, and a second, independent gate
in the provider would drop it even if it got that far. Neither twin's request ever contains an
image part. This is provider-independent — which is why the OpenRouter door change made no
difference to Junie, and why Rowan fails the same way on a completely different backend.

## The chain, stage by stage

### 1. Send + storage — WORKS (verified)

- `ui/chat/ChatViewModel.kt:243-275` — `sendMessage` persists draft attachments via
  `ImageAttachmentStore.persist(...)` and puts the encoded list on the user `MessageEntity` as
  `imageAttachmentsJson` (line 268-270). A send is allowed when text is empty if attachments
  exist (line 248).
- `data/database/MessageMigration.kt:118-160` — `MessageEntity.toEventRows` writes one
  `userMessage` event (`UserMessagePayload`, text only — `domain/TurnEventStream.kt:9-13`)
  plus one `userAttachment` event per file (`UserAttachmentPayload` id/fileURL/mimeType,
  `TurnEventStream.kt:15-21`).
- History rebuild: `ui/chat/DirectTurnExecutor.kt:71-75` builds history from `TurnView`s;
  `ui/chat/TurnOutput.kt:14-25` — `TurnView.userMessage()` re-attaches the attachment rows to
  the message as `imageAttachmentsJson`. So the `MessageEntity` handed to the reply task **does
  carry the image**. The drop is downstream of here.

### 2. The character diversion — the vision pipeline never runs for the twins (verified)

- `ui/chat/ReplyTask.kt:102-105` — `execute()` diverts **every** character conversation
  (`state.conversation?.characterId != null`; both twins are characters) straight to
  `executeCharacterReply(...)`.
- The app's image machinery, `ImageUnderstandingPipeline.prepareMessages(...)` — which either
  passes images through to a vision-capable main model or has a separate vision model describe
  them and injects the description as text (`domain/ImageUnderstandingPipeline.kt:69-167`) —
  is only called at `ReplyTask.kt:142`, in the **non-character** path. It is unreachable for
  Junie and Rowan.
- The twins' conversations also have no vision-model fallback configured:
  `twins/TwinsSeed.kt:201-225` creates their `CharacterProfileEntity`/`ConversationEntity`
  without a `visionModelProfileId` (field exists on both entities,
  `data/entity/Entities.kt:66,86`; it is simply never set for them).

### 3. The twin request assembly is text-only at three successive points (verified)

In `executeCharacterReply`, twin branch (`ui/chat/ReplyTask.kt:613-671`):

- **(a) The blank-text filter.** Live turns are built at lines 622-636 with the filter
  `it.text.isNotBlank()` (line 625). A photo-only user message (text = "") is **excluded from
  the turns entirely**. A photo+text message survives — but only its text is copied.
- **(b) The Turn type has no attachment field.** `twins/TwinsContext.kt:55-61` —
  `TwinsContext.Turn(eventId, seq, speaker, role, text)`. There is nowhere for an image to ride.
  A grep of the whole of `twins/TwinsContext.kt` (875 lines) finds **zero** occurrences of
  "image" or "attachment": the context assembler cannot see images at all.
- **(c) The window stubs are rebuilt text-only.** Lines 662-664:
  `MessageEntityStub(role = it.role, text = it.text)` — `imageAttachmentsJson` is left at its
  default `null` (`domain/MessageEntityStub.kt:9-23`).

- **The exactly-once guard** (lines 656-671, added by SCOPE-TWINS-REQUEST-SHAPE-2026-12-28):
  if the assembled window does not already end with the current user message, the current turn
  is appended as `MessageEntityStub(role = ROLE_USER, text = content)` (line 670) — again
  text-only, no attachments.

### 4. The provider gate — a second, independent drop (verified)

- `domain/OpenAICompatibleProvider.kt:176` (`prepareCompletion`):
  `val attachments = if (model.hasVisionCapability()) stub.imageAttachments else emptyList()`
  — attachments are silently discarded when the model profile lacks the vision capability bit.
  Only when the bit is set does the builder emit parts: optional text part (line 181) plus one
  `image_url` part per attachment carrying a `data:image/jpeg;base64,…` URL (lines 186-196).
- `twins/TwinsSeed.kt:183-189` seeds **both** twins' model profiles with
  `capabilities = CAPABILITY_TEXT_ONLY or CAPABILITY_STREAMING` (= 5). `CAPABILITY_VISION`
  (= 2, `data/entity/Entities.kt:46-52`) is **not set** for either twin, so
  `hasVisionCapability()` is false for both.
- The update-install migration branch (`TwinsSeed.kt:190-200`) only re-points an existing
  model row's `providerId` (that's how Junie's lane moved without a storage clear); it never
  adds capabilities. Existing installs therefore keep the vision-less bitmask.
- Same gate in budgeting: `domain/ChatContextBudget.kt:42` charges image tokens only if
  `hasVisionCapability()`.

### 5. Rowan / Gemini specifics (verified + one inference)

- There is **no native Gemini converter in the chat path**. Rowan's provider is seeded with
  base URL `https://generativelanguage.googleapis.com/v1beta/openai`
  (`twins/TwinsSeed.kt:113-116`) — Gemini's OpenAI-compatible endpoint — so Rowan uses the
  **same** `OpenAICompatibleProvider` and the same `image_url` payload shape as Junie. (The
  only other converter in the app, `domain/AnthropicMessages.kt`, serves Anthropic-format
  providers; neither twin uses it.)
- **Photo-only turn, current build (verified from code):** the photo-only user message is
  filtered out of the turns (§3a), so the TwinsContext window ends with the previous
  *assistant* turn; the exactly-once guard then appends an **empty-text user stub**
  (`text = ""`). `budgetChatHistory` (`domain/ChatContextBudget.kt:26-30`) only filters out
  blank *assistant* messages, so the empty user stub survives and the request ends with an
  empty user message containing no image. The model receives no picture and no words — and
  answers accordingly (or answers the prior context), matching Ben's current "doesn't react"
  report for both twins.
- **The earlier HTTP 400 (inference):** "Requests ending with a model turn are not supported"
  is what Gemini's endpoint returns when the message list ends with an assistant/model
  message. In the current code that ending is prevented by the exactly-once guard (§3). The
  consistent explanation is that the earlier build — before the request-shape scope added the
  guard — sent the window as-is: photo-only turn filtered out, request ending on the previous
  assistant turn, Gemini 400. The guard fixed the 400 by appending an empty user stub; it did
  not (and was not scoped to) restore the image.

### 6. Why Junie "worked" on the NVIDIA build (inference, flagged)

Ben's report says Junie recognized an image on the previous (NVIDIA-door) build. Nothing in
the current code can send an image on **any** door: the twin path is text-only (§3) and the
provider gate is closed for her seeded profile (§4), and both defects are door-independent
(the NVIDIA and OpenRouter lanes share the provider class, the provider id set in
`TwinsSeed.THINKING_OFF_PROVIDER_IDS`, `twins/TwinsSeed.kt:66-76`, and the same model row).
Two possibilities, neither verifiable from this tree alone:

- The earlier recognition happened through a different surface/path than the twin character
  path traced here (e.g. a non-character conversation or a build whose seed/path differed).
- Or the "recognition" was conversational — the model responding plausibly to the text around
  the photo (the photo's accompanying message or Ben describing it), not to image bytes.

What is certain from the code: on the current build, and on any build with this seed +
character path, Junie's requests contain no image part regardless of provider. The door change
is not the cause; it merely coincided with the retest.

## Most likely drop points, ranked

1. **`ui/chat/ReplyTask.kt` — `executeCharacterReply` twin branch (lines 613-671), with
   `twins/TwinsContext.kt` (Turn type, lines 55-61).** The primary drop. Attachments are never
   read off the incoming history; turns, window and the appended current turn are all
   text-only, and photo-only turns are filtered out by `text.isNotBlank()` (line 625). Even a
   perfect provider would receive nothing.
2. **`twins/TwinsSeed.kt:183-189` + `domain/OpenAICompatibleProvider.kt:176`.** The
   independent second gate: both twins' model profiles lack `CAPABILITY_VISION`, so the
   provider discards any attachments a stub did carry; the install migration
   (`TwinsSeed.kt:190-200`) never upgrades the bitmask on existing installs.
3. **`ui/chat/ReplyTask.kt:102-105` (diversion) — the missing fallback.** Because character
   conversations bypass `ImageUnderstandingPipeline.prepareMessages`, the twins also have no
   describe-the-image-as-text route, and no `visionModelProfileId` is configured for them
   (`TwinsSeed.kt:201-225`). Not a drop in itself, but it removes the only other path by
   which an image could have reached the model in some form.

## What a fix would have to touch (files only)

- `android/app/src/main/java/com/xhyyxl/paperbutterfly/ui/chat/ReplyTask.kt`
- `android/app/src/main/java/com/xhyyxl/paperbutterfly/twins/TwinsContext.kt`
- `android/app/src/main/java/com/xhyyxl/paperbutterfly/twins/TwinsSeed.kt`
- `android/app/src/main/java/com/xhyyxl/paperbutterfly/domain/OpenAICompatibleProvider.kt`
  (only if the payload construction itself needs changes beyond the capability gate at line 176)
- `android/app/src/main/java/com/xhyyxl/paperbutterfly/domain/MessageEntityStub.kt`
  (only if attachment carriage on stubs is extended)
- Possibly, depending on the chosen route:
  `android/app/src/main/java/com/xhyyxl/paperbutterfly/domain/ImageUnderstandingPipeline.kt`
  and `android/app/src/main/java/com/xhyyxl/paperbutterfly/data/entity/Entities.kt`
  (capability bit definitions — read-only reference unless new flags are introduced).

No code was modified in this diagnosis.
