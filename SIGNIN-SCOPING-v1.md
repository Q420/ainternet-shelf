# Digital Triops — Google Sign-In Scoping Brief (for Alex)

Status: SCOPING — no build authorised. Ben's instruction, 2027-01-01 21:14: "I'd like you and Alex to spec out the Google sign in."

## Where this sits

APK Scope Paper v1.1, §3.4 "Google cloud save and synchronisation" (with §4's save/sync contract and the v1.1 amendment). Pieces 3.1–3.3 are built in the shipping shell; 3.5 works by system casting; **3.4 is the open piece, and sign-in is its front door.** The paper settles the contract; it does not settle the mechanism. The mechanism is what this spec must produce.

## What the paper already settles (not up for re-design)

- Sign-in itself is not the storage system: "the application needs an actual save-upload, restore and synchronisation mechanism behind it."
- Local first. Cloud when available. The local pond is the source of truth while playing on that device.
- The account is optional for local play; declining must not block entry or reduce functionality (§3.1: sign-in offered at first use, a clear Continue offline route always).
- Signing out or failing to authenticate must not erase the local pond.
- Sync must not silently overwrite a newer save with an older one; conflicts are detected and resolved deliberately; previous cloud versions are retained for recovery.
- Ordering is by revision identity, parent revision and device identity; wall-clock timestamps are metadata, not the authority (v1.1 amendment). Revision identity is shell responsibility (the §9 gate, passed 2027-01-01).
- The cloud copy must preserve the same complete world as the local copy; a successful local save and a successful cloud backup are distinct states and must be reported as such.
- Status to the keeper is quiet and understandable, not constant interruption.

## The shell as it stands (facts the spec must fit)

- Framework-only Kotlin: NO AndroidX, NO Google Play Services libraries in the build today. Package com.skunk.digitaltriops, minSdk 29, targetSdk 34. Builds via GitHub Actions; signed with Ben's permanent key.
- The game talks to the shell through window.TriopsHost (schema 1): exportState(), importState(json), reconcile(ms). The shell already wraps local persistence around it.
- The shell's native UI surface is deliberately minimal (the game is the interface). There is no native settings screen today.

## Questions the spec must settle

Q1. MECHANISM. How does the keeper sign in, given a framework-only shell? Candidates: (a) add Google's libraries (Play Services Auth / Credential Manager) — a build dependency change; (b) OAuth 2.0 authorisation-code flow with PKCE through the system browser, tokens held in app-private storage, Google Drive reached over plain HTTPS REST — no Google libraries, fits the shell as built. Name one, and say what it costs the build.

Q2. STORAGE SHAPE. Drive appDataFolder (hidden, app-only) vs a keeper-visible Drive folder. How are retained previous versions laid out (one file per revision? a folder of revision files?), and what does the revision envelope contain — revision id, parent revision, device identity, wall-clock metadata — wrapped around the TriopsHost export by the shell?

Q3. SYNC BEHAVIOUR. When exactly does upload happen (on local save? on pause/close? periodic?)? When does a device check for a newer cloud revision (at open? before reconcile?)? What does restore look like on a fresh install signing in for the first time?

Q4. CONFLICTS. Two devices diverge (both played offline). The paper forbids silent overwrite and last-writer-wins. What does the keeper see, in what words, and what are their choices? Which world survives by default if they do nothing?

Q5. THE KEEPER'S SURFACE. First-entry offer (§3.1) aside, where does sign-in live after first run — and where do sign-out, account identity ("signed in as …"), and sync status live — in a shell with no native screens? Options include a shell-side long-press menu, a native dialog over the game, or a game-side panel the shell services. Name the surface and its exact entries.

Q6. FAILURE AND QUIET. Sign-in failure, expired token, cloud outage: what does the keeper see (the paper: quiet, understandable, never misreported as backed-up)? What is retried silently, and what is never retried without the keeper?

Q7. BEN'S HANDS. The OAuth client / Google Cloud project registration must be created under Ben's own Google account — that step is his (account creation in his name is never done for him). Specify exactly what he will be asked to create, with what settings (application type, scopes — Drive appData only?), so the ask is one sitting.

Q8. ACCEPTANCE. The real-device tests that prove §3.4: sign in, play, cloud holds the same complete world; reinstall/second device restores it whole; offline play then reconnect uploads without loss; a manufactured divergence surfaces the Q4 conflict path and loses nothing; sign-out leaves the local pond untouched.

## Deliverable

A spec paper (SIGNIN-SPEC v1) Ben can rule on: the mechanism named, the envelope and layout drawn, the keeper's surface and its words, the conflict path, Ben's one-sitting setup ask, and the acceptance tests. Plain words first, mechanism second — Ben directs, he does not code.
