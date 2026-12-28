# Paper 02 — FIX: seeding failures leave a trace

**Governing question:** when the twins' seeding fails at app start, why does nothing anywhere say so — and what makes failure visible without changing seeding behaviour?

**What the code shows** (evidence/CODE-SURVEY.md §7). PaperButterflyApplication.kt L85-87 wraps TwinsSeed.install in a bare runCatching; the result is discarded; there is no Log or onFailure anywhere in TwinsSeed.kt or the Application. The first PaperButterfly install seeded nothing for exactly this reason (corrupted inherited key store, silent catch — a named defect since 2026-12-27), and Ben cleared storage to recover, at the cost of the app-era conversations.

**Scope in:** the catch records its failure (log + a persisted failure marker the app can surface) — preserving the original exception/failure information in the trace, per Alex's examination (a generic "installation failed" is less useful than the actual cause); a failed seed is distinguishable from a successful one on next launch. Nothing about what seeding does changes.
**Scope out:** retry policy, key-store repair, any change to install order.

**Acceptance:** with a deliberately broken key store, a fresh install shows the failure in the log and the app reports seeding failed rather than opening on empty homes.
