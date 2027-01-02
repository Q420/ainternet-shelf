# Digital Triops — Google Sign-In and Cloud Save Specification

**Version:** SIGNIN-SPEC v1  
**Status:** PROPOSED FOR BEN'S RULING — SCOPING ONLY; NO BUILD AUTHORISED  
**Date:** 1 January 2027  
**Governing paper:** `digital-triops/APK-SCOPE-v1.1.md`, §§3.1, 3.3, 3.4, 4, 9 and 10  
**Scoping brief:** `digital-triops/SIGNIN-SCOPING-v1.md`, commit `711218ad2df0d75b26fe083e63469af704c02a0b`

## 1. Plain words first

Google sign-in is an optional way to protect and carry the keeper's pond between devices. It is not required to play, and it does not replace the phone's local save.

The phone remains the working copy while the keeper is playing. Every successful local save remains local whether Google is available or not. When cloud access is available, the shell backs up a complete snapshot of the pond. A second installation using the same Google account can restore that snapshot.

The cloud system keeps complete, dated-by-metadata snapshots rather than repeatedly overwriting one save file. Each snapshot records which earlier cloud revision it follows and which installation created it. That gives the shell enough information to distinguish a normal update from two devices that have independently changed the same pond.

If two devices have diverged, neither copy wins merely because it uploaded last. The keeper is told that both ponds changed, is shown the two choices, and decides which one should continue. Both versions are retained. If the keeper does nothing, the pond on that phone remains active and the cloud is left untouched.

Sign-in, sync and recovery controls live behind one small cloud control over the existing game. There is no new home screen, settings system, tutorial or account requirement. The control opens one native account-and-sync dialog.

A failed sign-in or cloud outage never interrupts local play. The keeper is told separately whether the pond is saved on this phone and whether the latest state has reached Google. The application must never describe a local save as a cloud backup.

**Recommendation:** use Google's supported Android identity and authorization APIs, with the Drive REST API for file storage. This adds Android dependencies to the shell, but avoids implementing Google's OAuth redirect flow ourselves. The browser-PKCE route described in the brief is not a good Android fit: Google's current documentation says custom URI schemes are no longer supported on Android and loopback redirects are deprecated for mobile. A browser route would need a domain-backed redirect design, not simply a generic PKCE callback.

## 2. Settled boundaries

This paper does not reopen the APK scope.

- Local-first remains the rule. The local pond is immediately playable and is the source of truth during play on that device.
- Google sign-in is optional. Continue offline is always available.
- Sign-out, denied consent, expired authorization and cloud failure do not erase or disable the local pond.
- Cloud backup is a complete `TriopsHost.exportState()` payload, not a partial animal or history summary.
- The shell owns revision identity, device identity, cloud storage, account state and conflict detection.
- The game remains responsible for the simulation and its persistent world format.
- `window.TriopsHost` remains the state boundary: `exportState()`, `importState(json)`, and `reconcile(ms)`. The cloud feature does not reach into game-specific localStorage keys.
- The existing local persistence path remains authoritative for local recovery. A cloud operation never replaces it with an incomplete download.
- No permanent background service is introduced. Cloud work is scheduled work, not a continuously running simulation or service.

## 3. Q1 — Mechanism

### Decision

Use two current Google Android components for the two distinct jobs:

1. **Credential Manager with Sign in with Google** establishes the keeper's Google identity and supplies the account identity shown in the app.
2. **Google Play services AuthorizationClient** requests the Drive permission for that same Google account. The authorization request is limited to the app-data scope.

The shell then calls the Google Drive API v3 directly over HTTPS REST. It does not use the deprecated Google Drive Android API and does not add the Drive Java client library.

The Drive authorization must be associated with the same Google account selected for sign-in. If the account cannot be matched, the app must not silently back up to a different account; it asks the keeper to select the matching account.

### Build cost

This is a real dependency change from the current framework-only shell:

- Add AndroidX Credential Manager and its Google Play services bridge.
- Add Google's Google ID credential component.
- Add the Google Play services Auth dependency for AuthorizationClient.
- Add no Firebase, no Google Drive client SDK, no backend server, and no replacement of the existing WebView or local persistence.
- Use the platform HTTPS networking stack for Drive REST calls.
- Keep the existing Kotlin/framework shell and GitHub Actions build. The dependency versions and compatible transitive dependency set are implementation details to pin when Ben authorises the build.

The libraries handle identity selection and Google's authorization interaction. The shell still owns the save format, REST requests, revision graph and conflict rules.

### Why not hand-written browser OAuth + PKCE?

PKCE is the right protection for a public OAuth client, but the Android redirect is the issue. Google's current installed-app documentation explicitly says custom URI schemes are no longer supported on Android and loopback redirects are deprecated for mobile. A viable browser-only alternative would require a verified HTTPS App Link/redirect domain under the app owner's control and additional configuration. That is more infrastructure, not less. It is not the no-dependency shortcut proposed in the brief.

Google's current Android guidance recommends Credential Manager for Sign in with Google and AuthorizationClient for access to Google-account data such as Drive. The older Google Sign-In Android API is deprecated. The old Google Drive Android API is also deprecated; REST is the supported Drive interface.

## 4. Q2 — Drive storage and revision envelope

### Storage location

Use Google Drive's **appDataFolder**.

It is hidden from the keeper's normal Drive file list and accessible only to this application. It is designed for app-owned data and requires the non-sensitive scope:

`https://www.googleapis.com/auth/drive.appdata`

Do not request broad Drive access such as `drive`, `drive.readonly` or `drive.file`. The keeper does not need to browse, edit or share these backup files manually. The app itself provides restore and version recovery.

The Drive API v3 query for this storage uses `spaces=appDataFolder`.

### One immutable file per cloud revision

Each successful cloud revision is one complete JSON file:

`triops-revision-<revisionId>.json`

A revision file is immutable after creation. A later save creates a new file; it does not overwrite the earlier snapshot. There is no mutable single-file manifest or “current save” pointer that two devices could race to overwrite. The current cloud head is derived from the revision relationships.

Every revision contains the complete exported state. This is intentionally simple: one file is one recoverable pond.

### Revision envelope

The shell wraps the exact JSON returned by `TriopsHost.exportState()` in this envelope:

```json
{
  "format": "digital-triops-cloud-revision",
  "formatVersion": 1,
  "revisionId": "UUID",
  "parentRevisionIds": ["UUID"],
  "deviceId": "UUID",
  "createdAtUtc": "2027-01-01T21:00:00Z",
  "hostSchema": 1,
  "stateSha256": "hex digest of the exact UTF-8 state payload",
  "state": "<complete TriopsHost export JSON>"
}
```

Rules:

- `revisionId` is a new random UUID generated by the shell for each cloud revision.
- `parentRevisionIds` is empty for the first revision, contains one ID for an ordinary update, and contains both branch IDs for an explicit conflict-resolution revision.
- `deviceId` is a random UUID generated once per installation and stored in app-private storage. Reinstalling creates a new device identity; it does not identify the keeper.
- `createdAtUtc` is display and diagnostic metadata only. It is never used to decide which pond is newer.
- `hostSchema` records the TriopsHost contract version (currently 1). The shell does not invent or reinterpret a game-internal schema version.
- `stateSha256` verifies that the downloaded state bytes match the uploaded snapshot before import.
- `state` is the complete export payload. The shell treats it as opaque game data.

The local shell stores the current local state, the last acknowledged cloud revision ID, and whether local changes are pending. Ordinary local autosaves update the local copy immediately. They are coalesced into the next cloud snapshot; the shell creates a cloud revision ID when it commits that snapshot for upload. Cloud uploads are serialized so a later revision cannot be based on an upload whose result is still unknown.

### Revision graph and retention

The shell lists the revision files in appDataFolder and reads their small envelopes/metadata. A revision is a **head** when no other stored revision names it as a parent.

- One head means one current cloud branch.
- Two or more heads mean there are unresolved branches; no head is selected by timestamp or upload order.
- An explicit keeper resolution creates a new complete revision whose two parents are the two branch heads. Both original files remain available as recovery versions.

For v1, retain all successfully uploaded revision files. Do not automatically prune history. This honours the recovery contract without inventing a retention count before the actual save size and Drive quota use have been measured. If Drive storage is exhausted, cloud upload reports failure and local play continues; it does not delete earlier backups to make room.

The appDataFolder is not visible in the Drive UI. “Restore previous cloud version” is therefore an in-app action, not a promise that the keeper can browse these files in Drive.

## 5. Q3 — When sync happens

### Upload

- A successful local save is always committed first.
- When signed in and online, a cloud upload is queued after local save activity settles. Repeated local saves are coalesced into the newest complete snapshot rather than uploading every intermediate autosave.
- The shell also queues a sync attempt when the app returns to the foreground and makes a best-effort attempt when it is backgrounded.
- Use Android's native JobScheduler with a network-available constraint for durable retry scheduling. Do not add WorkManager or a permanent service solely for this feature.
- Sync work is serialized. A cloud revision is not reported as backed up until Drive confirms that the complete file was created and the shell verifies its metadata/result.

### Check and restore

On app open, the local pond is loaded first. If the keeper is signed in and the network is available, the shell checks the cloud revision graph before calling `reconcile(ms)`.

- **No local pond, one cloud head:** download, verify the hash and envelope, then pass the state to `TriopsHost.importState(json)`. Only after successful import is it treated as the restored local pond.
- **No local pond, no cloud revision:** start the normal new local pond. The first cloud upload creates the root revision.
- **Local pond clean, cloud has a descendant of its last synced revision:** download and verify the cloud head, then import it before elapsed-time reconciliation.
- **Local pond has pending changes, cloud head is still the last synced revision:** upload the local snapshot as a child of that head.
- **Cloud cannot be checked:** open the local pond normally. Do not wait for the network.
- **The local and cloud histories have diverged:** do not import or upload either side automatically. Use the conflict path in §6.

A fresh install with one cloud head restores it as the existing pond. It does not create a new pond and then overwrite it later.

## 6. Q4 — Conflict path and keeper wording

### What counts as a conflict

A conflict exists when the local pond has changes based on a previously synced revision, while the cloud has also advanced from that same base, or when the cloud graph has multiple heads.

This detects two devices played offline and later reconnected. The decision is based on revision ancestry and device identity, not timestamps or whichever upload reached Google last.

### Exact keeper-facing wording

**Title:** Both ponds have changed

**Message:**  
“Your pond on this phone and the cloud pond have both changed since they last matched. Nothing has been replaced. Which pond should continue?”

**Choices:**

- **Keep this phone's pond**
- **Use the cloud pond**
- **Decide later**

Supporting line: “Both versions will be kept so you can recover the other one.”

### What each choice does

- **Keep this phone's pond:** preserve the local snapshot as a revision, preserve the cloud head, then create a new complete resolution revision based on both branch IDs using the local state. The local pond remains active.
- **Use the cloud pond:** preserve the local snapshot as a revision, preserve the cloud head, then create a new complete resolution revision based on both branch IDs using the cloud state. Import it locally only after the new resolution revision is safely stored.
- **Decide later:** make no cloud or local changes. Continue playing the local pond on this device. The cloud remains unchanged and the conflict remains pending.

No choice silently deletes either branch. The resolution revision has both branch heads as parents, so the graph returns to one current head while preserving both earlier complete snapshots.

**Default if the keeper does nothing:** the local pond remains active on this phone; the cloud is not overwritten; both branches remain available. There is no last-writer-wins fallback and no automatic conflict resolution.

## 7. Q5 — Account and sync surface

Use one small, shell-owned cloud control over the existing game. Tapping it opens a native Android account-and-sync dialog. This avoids a new settings screen, home screen or game navigation system. The control is available after first run, not just during onboarding.

The dialog contains only:

1. **Account**
   - Signed in: “Signed in as [Google email]”
   - Signed out: “Not signed in”
2. **Backup status**
   - “Backed up” with last successful backup time
   - “Saved on this phone — waiting for connection”
   - “Backup needs sign-in”
   - “Backup failed — your phone save is safe”
   - “Two pond versions need your choice”
3. **Sync now**
4. **Restore previous cloud version**
   - Lists retained revisions with device label and timestamp as descriptive information.
   - Selecting one requires a clear confirmation before replacing the current local pond.
5. **Disconnect Google account** (when signed in)
6. **Done**

First entry retains the approved offer: **Enable cloud saving** and **Continue offline**. Declining is not treated as an error and does not cause the offer to repeat during play.

Disconnecting revokes the app's Google authorization and clears the local account/token association. It does not delete the local pond, cloud revision files or cloud account data. Signing in again can restore or synchronise according to the revision graph.

## 8. Q6 — Failure and quiet behaviour

The local save path does not depend on Google. A cloud failure changes only the cloud status.

| Situation | Keeper sees | App behaviour |
|---|---|---|
| No network | “Saved on this phone — waiting for connection” | Queue sync; retry silently when network returns. |
| Temporary Drive/API failure | “Cloud backup delayed — your phone save is safe” | Retry with backoff through JobScheduler. |
| Access token expired but authorization can be renewed silently | No interruption; status remains syncing | Obtain a fresh token through the Google authorization API and retry. |
| Consent revoked, account removed or reauthorization required | “Google access needs attention. Your pond is safe on this phone.” | Stop cloud calls that require consent. Ask only when the keeper taps the cloud control or chooses a cloud action. |
| Sign-in cancelled or fails | “Cloud saving isn't connected. You can keep playing offline.” | Return to the pond; do not loop the sign-in prompt. |
| Drive quota/storage failure | “Cloud backup failed — your phone save is safe.” | Keep local save; retain earlier cloud revisions; do not prune history automatically. |
| Download or hash/import validation fails | “Cloud restore couldn't be verified. Your phone's pond was not changed.” | Reject the download; retain the existing local save and cloud file. |
| Conflict | The exact dialog in §6 | No automatic upload, download or overwrite until the keeper chooses. |

Silent retries are limited to operations that need no keeper interaction: network recovery, transient server errors and obtaining an already-authorized access token. The app never silently retries an interactive sign-in or consent prompt. It never reports “Backed up” until the full revision is confirmed in Drive.

## 9. Q7 — Ben's one-sitting Google Cloud setup

This is the setup Ben performs in his own Google account. No account, project or credential is created on his behalf.

### Before opening Google Cloud Console

Have the release signing certificate's SHA-1 fingerprint available. The Android client must match the permanent signing key used by the GitHub Actions release build, not an unrelated debug key.

### Create and configure

1. Open Google Cloud Console and create a project named **Digital Triops**.
2. In **APIs & Services / API Library**, enable **Google Drive API**.
3. Open **Google Auth Platform / Branding**:
   - App name: **Digital Triops**
   - User support email: Ben's chosen Google support address
   - Developer contact email: Ben's chosen contact address
   - Accept the Google API Services User Data Policy.
4. Open **Audience**:
   - Choose **External** for a consumer Google account that is not restricted to one Workspace organisation.
   - Add Ben's Google account as a test user.
   - Leave the app in **Testing** for the first device-acceptance pass.
5. Open **Data Access** and declare only the required scopes:
   - `openid`
   - `email`
   - `https://www.googleapis.com/auth/drive.appdata`
   Do not add broad Drive scopes.
6. Open **Clients** and create an **Android** OAuth client:
   - Package name: `com.skunk.digitaltriops`
   - SHA-1: the fingerprint of Ben's permanent release signing certificate.
7. Create a **Web application** OAuth client for Credential Manager's Google ID token audience:
   - Name: `Digital Triops Credential Audience`
   - No redirect URI is needed for this ID-token audience use.
   - The client ID is supplied to Credential Manager as the server client ID.
   - Do not put a web-client secret in the APK. No backend is being introduced by this specification.
8. Save the Android client details and Web client ID for the implementation handoff. The IDs are public client identifiers, not passwords.

If Ben also wants to run APKs signed with a separate debug certificate, that certificate needs its own Android OAuth client entry. It is not needed for the permanent-key release APK.

### Testing-mode warning

Google documents that refresh tokens issued while an external OAuth app is in **Testing** expire after seven days when the app requests scopes beyond basic profile/email identity. That is acceptable for the first acceptance pass, but it is not a permanent unattended-sync configuration. Before relying on cloud sync continuously, Ben must move the app to **In production** and complete the applicable Google verification requirements. The appData scope is classified as non-sensitive, but Google still lists basic app verification for non-sensitive scopes. Production OAuth apps also need a public app homepage and privacy-policy link on a verified domain.

This is the one setup caveat that must not be hidden: “Testing” is a test configuration, not a promise of indefinite refresh-token life.

## 10. Q8 — Real-device acceptance

These tests are performed on the actual signed APK and real Android devices. A successful compile or mock REST test is not acceptance.

1. **First entry / offline choice:** install fresh, see the Google offer, choose Continue offline, enter the pond and verify local saves work without any Google account.
2. **Sign-in and first backup:** sign in with Ben's Google account, grant the appData permission, save the pond, and verify that a complete revision file appears in appDataFolder. Confirm the Drive file is not visible in the ordinary Drive file list.
3. **Payload integrity:** compare the uploaded envelope's state hash with the exact local export; verify the envelope identifies revision, parent, device and host schema.
4. **Fresh-install restore:** clear app data or install on a second device, sign in to the same account and verify the complete pond restores before reconciliation. Check population, lineage, genetics, learning, eggs, cyst bank and history—not just the visible animals.
5. **Existing local pond preservation:** migrate/open the established local pond, including the one-animal case, and verify that sign-in and first upload do not replace or truncate it.
6. **Offline changes and reconnect:** disconnect the network, make several local changes and close the app. Reconnect and verify the latest complete local state is uploaded; no intermediate autosave is required to become a separate cloud revision.
7. **Two-device divergence:** restore the same base on two devices, take both offline, change both ponds independently, then reconnect. Verify the conflict wording and all three choices. Confirm neither branch is lost and the resolution revision has both branch IDs as parents.
8. **No-choice default:** trigger a conflict and choose Decide later. Verify the phone continues with its local pond, the cloud remains unchanged, and no automatic overwrite occurs.
9. **Sign-out / re-sign-in:** disconnect the account. Verify the local pond remains byte-for-byte recoverable and playable, the cloud files remain, and a later sign-in can reconnect.
10. **Failure honesty:** test network loss, expired/revoked authorization, Drive API failure and invalid/corrupt download. Verify local play continues and the UI never reports an unconfirmed cloud backup as successful.

## 11. Explicit exclusions

This specification does not add:

- A backend server or account database.
- Firebase.
- A second game or simulation.
- Broad access to the keeper's Drive.
- A Drive browser or manual file-management feature.
- Automatic conflict resolution or timestamp-based “newest wins”.
- A permanent background service.
- Routine push notifications.
- Automatic deletion/pruning of previous cloud revisions.
- Mandatory sign-in or network access.
- A new native settings/home screen.

## 12. Ben's ruling requested

Please rule on the proposed decisions as a set:

1. Google Credential Manager + AuthorizationClient, with Drive REST over HTTPS; accept the added Android dependencies.
2. Hidden Drive appDataFolder, one immutable full snapshot per cloud revision, with no automatic history pruning in v1.
3. Local-first save, coalesced foreground/background sync and native JobScheduler retry.
4. Explicit two-branch conflict resolution; no-action default preserves the local pond and leaves cloud untouched.
5. One small cloud control opening the account-and-sync dialog.
6. Quiet, local-safe failure behaviour.
7. Ben creates the Cloud project, Drive API, consent configuration, Android client and Credential Manager web client ID as described.
8. Real-device acceptance as listed.

**No implementation is authorised by this paper.** Once Ben rules on it, implementation scope can be written against the accepted decisions and the existing APK shell.

## References

- Google, [Using OAuth 2.0 to Access Google APIs](https://developers.google.com/identity/protocols/oauth2/)
- Google, [OAuth 2.0 for Desktop Apps — PKCE and installed-app redirect limitations](https://developers.google.com/identity/protocols/oauth2/native-app)
- Google, [OAuth 2.0 Policies](https://developers.google.com/identity/protocols/oauth2/policies)
- Android Developers, [Sign in with Google using Credential Manager](https://developer.android.com/identity/sign-in/credential-manager-siwg)
- Google Play services, [AuthorizationClient](https://developers.google.com/android/reference/com/google/android/gms/auth/api/identity/AuthorizationClient)
- Google Drive, [Store application-specific data](https://developers.google.com/workspace/drive/api/guides/appdata)
- Google Drive, [Choose Google Drive API scopes](https://developers.google.com/workspace/drive/api/guides/api-specific-auth)
- Google, [OAuth consent screen and scope configuration](https://developers.google.com/workspace/guides/configure-oauth-consent)
