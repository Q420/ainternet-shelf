# Paper 11 — FIX: the CI emulator disk defect

**Governing question:** the emulator step fails on every run ("Not enough space to create userdata partition" — ~3.3 GB free, 7.4 GB needed) — what change makes the Room/chat-history verification step run?

**What the record shows.** The failure is in the GitHub-hosted runner's temp space at the point the emulator step runs (after the build has eaten its share). The release artifact is unaffected — the step runs after upload and blocks nothing, which is why builds ship; but the verification it exists to perform (Room upgrades + chat history on Android 14) never happens. Claude's audit named the two starting options: free runner space, or shrink the AVD. Ben's addition (2026-12-28 04:47): put the image there FIRST — create the AVD before the build consumes the space; the image is mostly empty and the wall is a creation-time check; an existing AVD is booted, not created.

**Scope in (all three moves, one workflow change):** (1) create/cache the AVD before the build steps, per Ben's ordering; (2) shrink the AVD's configured disk to what the verification actually needs; (3) delete preinstalled toolchains the build never uses, before the emulator step. The shrink is the guarantee; the ordering is Ben's and stands even so.
**Scope out:** the test content itself; runner changes beyond this workflow.

**Acceptance:** a CI run shows the emulator step green — the verification executes and reports, instead of failing on space.
