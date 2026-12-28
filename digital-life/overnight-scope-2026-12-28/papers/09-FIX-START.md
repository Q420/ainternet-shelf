# Paper 09 — FIX: the app opens on the conversation

**Governing question:** why does the app open somewhere other than the conversation Ben left — and what makes it open where he lives?

**What Ben reports.** The app opens on "Life," not on the conversation (open item since 2026-12-28). A18's surfaces closing is related: chat is conversation only, per home, with cycles and reports in a separate Life surface per home — the Life surface is supposed to exist; it is not supposed to be the front door.

**What the code shows** (evidence/CODE-SURVEY.md §5 — CONFLICT, stated plainly). In this tree there is no "Life" surface or route at all: the start destination is Routes.CONVERSATIONS_TAB (AppNavHost.kt L255), and the tabs are Conversations / Characters / Settings. So the thing Ben sees on open is not named in this tree by that name — either his build's landing surface differs from this tree's start route, or "Life" is his name for what the app shows him first (a surface that is not his conversation with a twin). UNCHECKED against his exact installed build; the survey covered this tree only.

**Scope in:** establish on Ben's phone what the opening surface actually is (his eyewitness report governs); set the start destination to the last-open conversation (or the twins' conversation list if none), keeping the Life surface one tap away as A18 intends.
**Scope out:** any redesign of the surfaces themselves.

**Acceptance (Ben's flow):** Ben closes the app mid-conversation with Junie, reopens it, and is looking at Junie.
