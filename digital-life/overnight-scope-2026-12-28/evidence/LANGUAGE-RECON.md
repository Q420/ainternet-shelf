# LANGUAGE RECON — what "English native" would have to touch

Read-only recon, 2026-12-28. Codebase: `~/workspace/pb-build/tree-adoption/PaperButterfly-main`, Android app under `android/` (package `com.xhyyxl.paperbutterfly`). No code was modified.

**Counting method (all counts verified by script, not eyeballed):** Python line scans over the source tree using a CJK regex (`[\u4e00-\u9fff\u3400-\u4dbf]`). A "CJK line" = a line containing ≥1 CJK character, counted once per line. String-literal counts use a regex over double-quoted literals. Category splits (UI / status / prompt / comment) are heuristic, based on line context (`Text(`, `throw/Failure(`, `notice/status`, comment prefixes) — treat category counts as ±10%, file and total counts as exact. Build output (`android/app/build/`) was excluded everywhere.

## Headline

The app has **no Android string-resource localization at all** and **defaults to Chinese in its own in-house localization system**. An English mode exists (the twins-era `AppLocalization`), and it covers most wrapped UI strings — but a large body of Chinese text was never wrapped: raw literals in domain/provider code (errors, notices, status strings) render in Chinese **regardless of the language setting**, because nothing on those paths consults the language selection. That is the mechanism behind Ben's report.

---

## 1. String resources — essentially nonexistent

- The app module's own resources: `android/app/src/main/res/values/` (colors.xml, themes.xml, strings.xml) and `values-night/` (launch.xml). That is the entire locale surface.
- `values/strings.xml` contains exactly **1 string**: `app_name` = `纸蝴蝶` ("Paper Butterfly", Chinese).
- **There is no `values-en`, no `values-zh`, no other `values-<locale>` folder in app source.** (The dozens of `values-*` folders under `android/app/build/.../merged.dir/` are merged AndroidX/Material library resources, not the app's.)
- Consequence: effectively **0% of the app's UI text lives in resources**. All UI text is in Kotlin/Compose code (see §2–§3). There is no `values-en` to "complete" — the question is entirely about code strings and the JSON catalog in §3.

## 2. Hardcoded Chinese in Kotlin/Compose code

Totals (verified by scan): **148 `.kt` files** in `android/app/src`; **118 files contain ≥1 CJK line; 1,940 CJK lines total** — main source set **1,085**, unit tests 486, androidTest 369. Tests don't ship; the rest of this section is main only.

Main source set, 1,085 CJK lines by role (heuristic split):

| Category | Lines | Notes |
|---|---|---|
| String literals, other (status/error/data/matching) | 685 | The bulk; see raw-literal split below |
| Comments | 200 | Chinese code comments; invisible to users |
| String literals, likely UI `Text(`/label | 126 | |
| CJK outside literals (identifiers, punctuation e.g. `joinToString("、")`) | 48 | Mostly domain code |
| String literals, prompt/system text | 26 | Model-facing |
| **Distinct CJK string literals in main** | **823** | |

Worst main files (CJK lines): `ui/chat/ChatScreen.kt` 90 · `ui/chat/ReplyTask.kt` 89 · `ui/settings/SettingsScreen.kt` 60 · `domain/ChatTurnPlanner.kt` 45 · `ui/characters/CharacterChatsScreen.kt` 44 · `domain/ImageUnderstandingPipeline.kt` 43 · `domain/CreativeAgents.kt` 33 · `domain/ChatResponseDetails.kt` 30 · `domain/ChatWebImage.kt` 30 · `domain/OpenAICompatibleProvider.kt` 25 · `domain/ApiConfigManager.kt` 24 · `domain/WebResearch.kt` 24 · `ui/settings/ProviderEditScreen.kt` 23 · `ui/settings/SettingsViewModel.kt` 23 · `ui/chat/ChatViewModel.kt` 21.

By package area (main): `ui/` 553 CJK lines, `domain/` 468, `data/` 34, `updates/` 18, `openui/` 5, rest ≤3.

**The twins layer is clean:** `twins/` contains **zero** files with CJK. All Chinese is upstream app code.

### The split that matters: wrapped vs raw

- **Wrapped** — `appText("…")` calls (the localization entry point, §3): **441 call sites in 46 files** (regex found 464 calls whose first argument contains CJK). Of the distinct Chinese keys used without an explicit English argument (314), **311 are in the catalog** and **3 are missing** — those 3 render Chinese even in English mode. The 3 missing keys are, pointedly, task-status strings: `正在执行任务…` ("task running…"), `任务中断，点击继续` ("task interrupted, tap to continue"), `任务完成` ("task complete").
- **Raw** — **436 CJK string literals in 50 main files are never passed through `appText`** and therefore render in Chinese in every language mode. By role (heuristic): ~288 "other" (includes genuinely user-facing repository guard messages, e.g. `data/repository/ChatRepositories.kt` "请先停止这个角色的回复，再删除角色。"), **56 exception/error messages** (e.g. `domain/CreativeAgents.kt`, `domain/AnthropicMessages.kt`), **39 notice/status strings** (e.g. `domain/OpenAICompatibleProvider.kt:340` `正在准备工具…`, `domain/ChatWebImage.kt:160`), **26 direct UI strings**, **13 prompt/model-facing strings**. A further wrinkle: some display sites call `appText(activity.text)` with a *runtime* string whose value originated as a raw Chinese literal in domain code — localization then depends on that literal happening to match a catalog key exactly.

## 3. Locale / default-language machinery

There is exactly one language system, and it is in-house: `android/app/src/main/java/com/xhyyxl/paperbutterfly/localization/AppLocalization.kt`.

- `AppLanguage` enum: `CHINESE("zh-Hans")`, `ENGLISH("en")`. Two languages, no others.
- **Chinese is the default at every fallback point:** the selection flow initializes to `AppLanguage.CHINESE`; `fromTag()` falls back to `CHINESE` for any unknown/absent tag; on a fresh install (no SharedPreferences value under key `application.language` in prefs file `app-language`) the app starts in Chinese.
- The user-facing picker is in `ui/settings/SettingsScreen.kt` (~line 187, group `语言`): a dropdown over `AppLanguage.entries`, persisted via `AppLocalization.select()`.
- `AppLocalization.text(chinese, english?)`: Chinese is the **source/key language**. In English mode it returns the explicit `english` argument if given, else looks the Chinese string up in a JSON catalog, else **returns the Chinese unchanged**. Only **72** `appText` calls pass an explicit English argument; the other ~392 rely on the catalog.
- The catalog is `Packages/PaperButterflyCore/Sources/PaperButterflyCore/Resources/app-localization.json` (shared with the iOS Swift package), wired into Android assets by `android/app/build.gradle.kts:74` (`sourceSets.main.assets.srcDir(.../Resources)`). It holds **482 `strings` entries + 18 `prompts` entries**, keyed by the Chinese source text. 167 of the 482 string entries are not referenced by any literal `appText` key in Android main (iOS use, dynamic keys, or stale entries — not distinguished here).
- Prompts: `AppLocalization.prompt(key, chineseLambda)` — in English mode the text comes from the catalog's 18 `prompts` entries; in Chinese mode from inline Chinese lambdas in code.
- Per-turn override: a `ThreadLocal<AppLanguage>` (`inTurn`) lets a chat turn run in a chosen language; `ReplyTask.kt:517` and `data/entity/Entities.kt:91` are involved — note `Entities.systemPrompt` **defaults to the CHINESE variant** (`get() = systemPrompt(AppLanguage.CHINESE)`).
- **No platform locale machinery exists:** no AppCompat dependency, no `res/xml/locales_config.xml`, no `autoStoreLocales`, no locale config in `AndroidManifest.xml`, and the **device locale is never consulted** — a fresh install on an English phone still starts in Chinese. All `Locale.*` uses in code are `Locale.ROOT` for parsing/formatting, not UI. `openui/OpenUIRuntime.kt:44` picks an `-en` prompt variant when English is selected — partial English support exists on that path.

**What decides the language of "machinery" strings:** for wrapped strings, `AppLocalization.language` (persisted selection, default Chinese). For the raw literals of §2 (provider errors, search notices, activity/status text, exception messages), **nothing decides** — they are constants in Chinese and are emitted as-is in both modes. This is the direct cause of "Chinese status strings despite an English UI setting."

## 4. The Bocha dialog

"Bocha" = **博查 (Bocha AI), a Chinese web-search service** — `POST https://api.bocha.cn/v1/web-search`, implemented as `private object BochaSearch` in `domain/WebResearch.kt` (line 325). Its API key is a credential in the same encrypted store as the provider keys: `ApiKeyStore` (`security/ApiKeyStore.kt`), under the fixed credential id `WebResearchOptions.BOCHA_CREDENTIAL_ID = "00000000-0000-4000-8000-00000000b0ca"` (`domain/WebResearch.kt:37`). Settings has a Bocha section (`SettingsScreen.kt` ~229–259; `SettingsViewModel.kt`), and config import/export carries a `bocha` payload (`ui/settings/ApiConfigTransfer.kt`).

There is **no single "Bocha dialog" composable** in the code. What Ben sees recurring is a family of Bocha/search messages, all in Chinese, surfacing in chat and in the app's generic error dialog (`AlertDialog` titled `生成失败` — "generation failed" — at `ui/chat/ChatScreen.kt:701`, whose body is the raw error text):

- `ui/chat/ReplyTask.kt:778` — notice `图片搜索需要在设置中配置博查 Key。` ("image search needs a Bocha Key configured in Settings") returned whenever the image-search path runs with an empty Bocha key. **Raw literal — never localized.**
- `domain/CreativeAgents.kt:75` — `Failure("本轮需要先搜索参考图，请在设置中配置博查 API Key。")` thrown when a media turn needs reference-image search. Raw literal.
- `domain/WebResearch.kt:153, 362, 365, 368` — Bocha failure strings (`无法连接博查搜索。`, `博查未返回可用结果…`, etc.). Raw literals.
- `ui/settings/SettingsViewModel.kt:139, 152` — `无法读取博查 API Key。` / `无法保存博查 API Key。` on ApiKeyStore read/write failure (these two do go through `appText`).

**Why it recurs:** every chat turn that touches web or image search checks the store for the Bocha credential (`ui/chat/DirectTurnExecutor.kt:120`, `ui/chat/ReplyTask.kt:129, 384`, `openui/OpenUISurface.kt:200`). Ben's install has no Bocha key (it's an optional China-market search service), so any search-touching turn re-emits the Chinese notice — the notices are also fed into the turn as model evidence (`ReplyTask.kt:274`, `imageSearchNotice = …modelEvidence`) and shown in the activity/error surfaces. It is not a timer or a nag screen; it's the missing-credential path firing per attempt, in unlocalized Chinese, on the same `ApiKeyStore` family as the provider keys.

## 5. Third-party SDKs / embedded components

- **No third-party SDK with its own UI was found.** Dependencies (`android/app/build.gradle.kts`) are Compose/Material3, Coil, Ktor, Room, jsoup, security-crypto — their bundled resources are Google/localized, not Chinese app UI. No analytics, ads, payment, or vendor chat SDKs.
- **The embedded component that does carry Chinese UI is in-repo, not third-party:** the GenerativeUI/OpenUI JavaScript runtime, compiled from `GenerativeUI/native/` into app assets at build time (`android/app/build.gradle.kts:33–41`). Scan: **11 files, 387 CJK lines** including tests and data. Runtime-relevant Chinese includes form-validation messages (`native/controls.mjs`: `此项为必填`, `请输入有效邮箱`…), state summaries (`native/runtime.mjs`: `已选中`/`未选中`), surface chrome (`native/surfaces/general.jsx`: `暂停`/`开始`/`重置`; `host.jsx`: `此内容暂时无法显示`; `map.jsx` load-failure notices), and the OpenUI system prompt (`native/prompt.mjs`, Chinese-first; an English variant is selected by `OpenUIRuntime.kt:44` in English mode). The remainder is content, not chrome: the xiangqi (Chinese chess) surface and `surfaces/upstream/coach/card-names-zh.json` (201 lines of Chinese card names) are Chinese *subject matter*.
- Bundled skills (`Packages/PaperButterflyCore/.../Skills`, also shipped as assets): 3 files, 23 CJK lines — negligible.

---

## Change surface for "English native" — sized, not designed

1. **Resource work — negligible.** Android resources hold exactly 1 app string (`app_name`). There is no `values-en` to build out because the app doesn't use resources for UI. The real "resource" is the shared JSON catalog: **482 string + 18 prompt entries**, currently keyed by Chinese source text and shared with iOS.
2. **Code-string extraction — the large surface.** ~**436 raw CJK literals across 50 main files** never pass through localization (≈56 error/exception, ≈39 notice/status, ≈26 direct UI, ≈13 prompt, ≈288 other incl. user-facing repository messages), plus **3 catalog-missing `appText` keys** (all task-status strings), plus dynamic-key call sites (`appText(activity.text)`) whose keys originate as raw literals upstream. The ~392 already-wrapped `appText` call sites and 823 distinct CJK literals in main bound the total translation/extraction universe.
3. **Locale default — small code surface, wide blast radius.** The default lives in `AppLocalization` (flow initializer, `fromTag` fallback, persisted-preference absence) plus `Entities.systemPrompt`'s Chinese default. No device-locale tie-in exists today. Flipping the default changes which side of every `appText`/catalog lookup is "source" vs "fallback" — the catalog is keyed by Chinese, so the default flip and the catalog's key language are coupled.
4. **Prompt/model-facing text — small but separate.** ~39 lines of Chinese system/prompt construction in code, 18 catalog prompt entries; partially language-switched already (Entities, ImageUnderstandingPipeline, OpenUIRuntime `-en` variant).
5. **Embedded JS runtime — small, separate stack.** The GenerativeUI/OpenUI runtime carries its own Chinese UI strings (est. ~70 runtime lines excluding tests/data: controls, runtime summaries, surface chrome) in `.mjs/.jsx`, outside the Kotlin localization system entirely; its prompt already has an English variant hook.
6. **Not in the surface:** the twins layer (0 CJK), comments (200 lines, cosmetic only), unit/android tests (855 CJK lines, don't ship), third-party SDKs (none with UI found).
