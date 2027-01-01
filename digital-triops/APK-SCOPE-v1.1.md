# Digital Triops — Android APK Scope Paper

Version 1.0 — Scope settled by Ben, 1 January 2027

Status: APPROVED SCOPE. Paper defines the v1 Android application and its boundaries. It does not authorise implementation by itself; implementation begins only on Ben's instruction.

*Authored by Alex (ChatGPT), examined against Ben's rulings and delivered via Remmy, 2027-01-01. Filed verbatim.*

**Amendment v1.1 — Alex's review rulings, 2027-01-01 14:54 (relayed by Ben):** (1) §9 is replaced in full by the stronger gate text below, including its halt condition. (2) Casting (§3.5): Ben's user-facing ruling is settled — phone hosts, TV receives, presentation auto-landscapes — but the underlying mechanism (e.g. Presentation API vs Google Cast) is **unresolved** and is not decided by this paper. (3) Cloud revisions (§§3.4, 4): ordering is by revision identity, parent revision and device identity; divergent branches require explicit conflict handling; wall-clock timestamps are metadata, not the authority. (4) Shelf check by Alex: v29.2 is not on the Shelf (game files there run through v22); his §9 examination was blocked by missing source. The exact v29.2 source is held by Remmy, filed from Ben's upload of 2027-01-01 14:27 (`files/Digital_Triops_tanks_29_2.html`), so the gate check can be run locally when Ben calls for it.

## 1. Purpose

Digital Triops is a persistent, living pond presented as a full-screen landscape aquarium. The Android application will make that pond durable, portable and suitable for casting from a phone to a television.

The existing game remains the game. The APK provides the Android application environment and supporting services without replacing the simulation, recreating its interface, or introducing a second version of the pond.

The phone is the host device. It runs the game, owns the live pond and provides the keeper's controls. A television receives the phone's cast display.

The v1 objective is straightforward:

Open the app and find the same living pond, with its family and history intact, whether the keeper is using the phone or casting to a TV.

## 2. Governing decisions

The following decisions are settled and govern implementation.

The existing single-file HTML game is retained inside the Android application.

Android provides the application shell and device services; the game remains responsible for its simulation and presentation.

The application is offline-first. An account is not required to open or play.

Local storage is the immediate working save. Google sign-in enables cloud backup and cross-device restoration/synchronisation.

The complete pond and lineage must persist, not merely the current animal.

Android lifecycle interruptions must not cause the pond to lose meaningful time or state.

The phone is the host for television presentation.

Casting automatically changes the presentation to landscape. The keeper does not need to rotate the phone or find a setting.

There is no Android TV application in v1.

Ben's existing game, sound and population rulings remain in force. The APK must preserve them rather than reinterpret them.

## 3. The six pieces of v1

### 3.1 Splash screen and first entry

The application opens with a brief branded splash screen, then enters the existing pond.

The splash is an entry point, not a new game screen or an extended loading experience. It should be brief and should not delay access to the pond unnecessarily.

On first use, Google sign-in is offered as a way to enable cloud saving.

There must always be a clear Continue offline route. Declining sign-in must not block entry, reduce game functionality or repeatedly interrupt play.

Returning users should proceed to their existing pond without being forced through first-run setup again.

### 3.2 Native game shell

The APK hosts the existing single-file HTML game in an Android WebView.

The boundary is deliberately narrow:

Android shell responsibilities

- Launch and host the game.
- Provide the native application lifecycle.
- Provide local persistence and the cloud account/sync connection.
- Provide the phone's casting and display behaviour.
- Keep the presentation awake when appropriate.

Game responsibilities

- Simulate the pond and its inhabitants.
- Render the aquarium and its controls.
- Manage animal behaviour, feeding, breeding, growth and ecological changes.
- Manage population, genetics, learning, eggs and cyst bank.
- Produce the game's existing sounds and music.
- Maintain the game's internal world state.

The shell must not implement a second simulation, duplicate pond state or take over game logic.

The interface between the game and Android should be small and explicit. The game should be able to report and restore its persistent state through that interface without Android needing to understand the internal details of every creature, gene or ecological system.

The existing HTML remains the source of game behaviour. The APK is its host, not a rewrite.

### 3.3 Local persistence and recovery

The pond must remain usable without an internet connection or Google account.

The phone maintains a durable local save. Changes to the persistent world must be saved reliably, rather than depending on the application remaining open until a convenient manual save.

The save represents the pond as a continuing world, not just a snapshot of the currently visible triops.

It must preserve, as applicable to the existing game:

- Pond and environmental state.
- Current population and individual animals.
- Genetics, inherited traits and learning.
- Parentage and family relationships.
- Generations and historical records.
- Eggs and the cyst bank.
- Notable events and causes of death.
- Relevant ecological and seasonal history.
- The state required to continue the simulation coherently after reopening.

Existing saves must be treated as real user data. The application must not silently discard an established pond because it was created in an earlier game version or contains only one animal.

A failed or interrupted save must not be treated as a successful save. Recovery should favour preserving the last valid state over replacing it with incomplete data.

### 3.4 Google cloud save and synchronisation

Google sign-in enables cloud storage. Sign-in itself is not the storage system: the application needs an actual save-upload, restore and synchronisation mechanism behind it.

The contract is:

Local first. Cloud when available.

The local pond remains the immediate source of truth while the keeper is playing on that device.

Local changes are saved independently of network availability.

When signed in and online, the application uploads changes to the cloud.

When another device signs into the same account, it can restore the pond and continue.

Offline changes remain local until a connection is available.

A temporary cloud or sign-in failure must not prevent the keeper from playing locally.

Synchronisation must not silently overwrite a newer save with an older one.

Conflicts must be detected and resolved deliberately, preserving the newer valid world rather than blindly accepting whichever upload arrived last.

Previous cloud save versions must be retained so a damaged or unwanted update can be recovered.

The keeper should receive quiet, understandable status information when useful, not constant sync interruptions.

The cloud copy must preserve the same complete world as the local copy. A backup containing only the current animal, or only the most recent generation, does not satisfy the contract.

The application must distinguish a successful local save from a successful cloud backup. A cloud outage must never be represented as though the latest pond state has been backed up.

Account behaviour

Google sign-in is the v1 account route. The account associates the pond with the keeper so it can follow them between devices.

The account is optional for local play. Signing out or being unable to authenticate must not erase the local pond.

### 3.5 TV presentation and casting

The phone is the host. The TV receives the phone's cast display.

There is no separate Android TV build in v1.

The game is designed landscape-first. When the keeper casts the phone display, the presentation automatically adopts landscape on the TV.

The keeper must not need to:

- Rotate the phone manually.
- Find and activate a landscape setting.
- Navigate a special TV configuration menu.
- Start a second copy of the game on the television.

The phone remains the device running the pond and providing the keeper interface. The TV is the larger presentation surface.

The cast presentation should show the aquarium as the primary experience, retaining the established full-screen present mode. The existing control panel remains available through the game's established interaction model on the host device.

The application should keep the display awake during the intended TV presentation so the pond can remain visible.

Casting and display handling must not create a second pond, pause the host's simulation unnecessarily, or interfere with the game's sound.

The APK does not promise a particular casting protocol or TV compatibility beyond the supported phone casting path. The acceptance test is real-device casting from the phone.

### 3.6 Portable save and tank snapshot

Two small keeper-facing utilities complete v1.

Export and import

The keeper can export a portable pond save and restore it later.

This provides an account-independent route to move or preserve a pond. It is not a replacement for local persistence or cloud synchronisation.

The exported file must contain the persistent world needed to restore the pond, not merely a visual snapshot.

Import must not silently destroy an existing pond. The keeper must be able to understand that an import replaces or restores a save before that happens.

Snapshot to gallery

The keeper can capture the actual tank presentation as an image and save it to the device gallery.

This is a postcard of the living pond, not a separate gallery-management feature. It should capture the real displayed tank rather than a separately generated approximation.

## 4. Save and synchronisation contract

The save system is central to the product. The pond is intended to outlive individual animals and generations; losing its history would defeat the purpose of the application.

The following model governs the implementation.

```
                 ┌──────────────────────┐
                 │      Android APK     │
                 │                      │
                 │  WebView + services  │
                 └──────────┬───────────┘
                            │
                 ┌──────────▼───────────┐
                 │    Existing HTML     │
                 │                      │
                 │ Simulation, ecology, │
                 │ population, sound    │
                 └──────────┬───────────┘
                            │
                 ┌──────────▼───────────┐
                 │    Pond save state   │
                 │                      │
                 │ Complete persistent  │
                 │ world and lineage    │
                 └──────────┬───────────┘
                            │
                 ┌──────────▼───────────┐
                 │    Local save        │
                 │   Phone storage      │
                 └──────────┬───────────┘
                            │
                   When signed in
                    and online
                            │
                 ┌──────────▼───────────┐
                 │    Cloud backup      │
                 │                      │
                 │ Restore and sync     │
                 │ across devices       │
                 └──────────────────────┘
```

The diagram describes responsibility and data flow, not a requirement for a particular cloud vendor implementation beyond the settled Google sign-in route.

Required save behaviour

- The game changes its world state.
- The application persists the resulting state locally.
- If signed in and connected, the application schedules or performs cloud synchronisation.
- The cloud copy is updated only when the new state is valid and its relationship to the existing cloud version is understood.
- Another device can restore the complete world.
- The restored world continues from its saved state, including its pond, population and lineage.

The implementation must establish a reliable way to identify save versions and determine which state is newer. It must not assume that upload arrival order is equivalent to world chronology.

A save should be treated as a coherent unit. Partial uploads, interrupted writes and incompatible data must not silently become the new authoritative cloud save.

Migration and compatibility

The existing game already has local persistence. The APK must account for that established data rather than assuming every installation starts with an empty pond.

A migrated one-animal pond is a particularly important test case. The application must preserve it and allow the existing game to continue from it. It must not pass only on a freshly created pond.

The save contract applies to the actual current game format, including any changes made in v29.2. That format must be inspected before implementation.

## 5. Android lifecycle and elapsed-time reconciliation

Android may suspend the WebView, pause the application, reclaim its process or terminate it while the keeper is away.

The application must not assume that JavaScript continues running indefinitely in the background.

The pond's continuity therefore cannot depend on a continuously executing animation loop.

Required behaviour

- Before suspension or backgrounding, persistent state and the necessary timing information must be saved.
- On return, the game must restore the last valid state.
- It must reconcile elapsed time using saved timestamps and the game's existing simulation rules.
- The pond should continue coherently without requiring the keeper to leave the application open.
- Automatic mode must remain meaningful across interruptions.
- The application must not invent elapsed simulation time when the relevant timestamps or state are unavailable.
- The reconciliation must not duplicate events, repeatedly apply the same elapsed interval or corrupt population and lineage state.

This is a resume-and-reconcile requirement, not a requirement to run a permanent Android background service.

A permanent service is not part of v1 scope. The application should use the existing game and its saved state to restore continuity when Android returns control.

The TV presentation has an additional requirement: while the keeper intends to leave the pond displayed, the application should keep the host display awake. This does not remove Android's normal lifecycle constraints, and it does not make a background service necessary.

## 6. First-run and returning-user experience

### First run

The intended first-run sequence is:

- The branded splash appears briefly.
- The application offers Google sign-in for cloud saving.
- The keeper can sign in or choose Continue offline.
- The existing game opens.

There is no mandatory account creation, lengthy onboarding sequence or new game setup wizard.

If the keeper chooses offline, the pond is immediately available and local saving works.

If Google sign-in fails or the network is unavailable, the keeper can continue offline.

### Returning user

A returning user should see the existing pond, not be treated as a new player.

If signed in, the application checks the available cloud state and restores or synchronises according to the save contract.

If offline, it opens the local pond.

If the application has a valid local save but cannot reach the cloud, it must not block entry or replace the local save with an incomplete cloud response.

### No additional first-run features

The following are not part of v1:

- Mandatory sign-in.
- A tutorial or guided tour.
- A home-screen widget.
- A notification setup flow.
- A separate TV setup wizard.
- A second pond or a second game mode introduced by the APK.

## 7. Existing game rulings that the APK must preserve

The APK is not an opportunity to redefine Digital Triops. The current game remains the product being hosted.

The following established decisions are part of the application acceptance boundary.

### 7.1 One persistent pond

There is one continuous pond, not six separate tanks.

The six stages are animal-development milestones. The visible tank remains a fixed frame while the environment inside it evolves and accumulates changes.

The pond outlives individual animals. Each generation inherits a world changed by previous generations.

### 7.2 Population and breeding

The game is a living family pond, not a two-animal demonstration.

The population should grow through breeding and overlapping generations. The established target is generally five to seven animals in Manual mode and, where conditions support it, seven to twelve in Automatic mode.

These are population expectations, not hard caps or forced-culling rules. The population should change naturally.

The tank chooses its own egg. The keeper is not required to select an egg from a manual selection flow.

The existing game rulings on mating, selfing, segregation, learning inheritance, cyst bank and parentage remain in force.

The Codex must preserve the history of individual generations, including their genes, abilities, notable events, environmental context and cause of death. It is not acceptable to retain only a short recent history or a summary of the current family.

### 7.3 Creature development and ecological continuity

Growth, moulting, learning and inheritance remain game responsibilities.

The established size direction is a small hatchling of approximately 15 mm, growing to a maximum of approximately 88 mm. The application must not reintroduce the older much larger size model.

The existing animal movement, articulated body, swimming, steering, feeding, growth, abilities and ecological systems must continue to operate as part of the embedded game.

The animal should respond to its environment, and the pond should visibly evolve over time and across generations.

### 7.4 Keeper actions and Automatic mode

The established keeper actions remain available through the game's interface:

- Feed.
- Bubbles.
- Habitat.
- Water.
- Protect.

The game must retain the distinction between manual keeper intervention and Automatic mode.

Automatic mode manages the pond and population according to the settled game rules. It is not an APK-level background simulation that duplicates the HTML game.

Automatic mode does not require the keeper to select the next egg. The tank chooses its own egg.

The APK must preserve the existing Automatic behaviour and its elapsed-time implications when reconciling the game after suspension.

### 7.5 Existing present mode

The game already has a full-screen present mode.

The tank fills the display. Controls are accessed through the dropdown panel rather than permanently crowding or shrinking the aquarium.

The established panel behaviour includes:

- A dedicated Close control.
- A panel height capped at approximately 74% of the viewport.
- A scrollable panel.
- Dismissal by tapping the exposed tank.
- A six-second inactivity dismissal.
- Closed-panel controls being inert.
- Danger warnings remaining visible above the panel for their entire warning period.
- Full-screen state following actual fullscreen success or failure.

The APK should host this behaviour, not replace it with a new navigation system.

### 7.6 Sound and music

Ben's existing sound decisions are authoritative.

The game owns its audio. The Android shell must not duplicate it, replace it, stream substitute audio or interfere with its playback.

The established sound direction is a living pond, not an alarm system.

Ben's real underwater ambience recording is the steady, quiet background bed.

The bed is independent of feeding and danger events.

Event accents have their own sounds.

The supplied hatch recording plays at hatching only.

That hatch recording must not be reused for moulting.

The moulting sound remains a separate game decision.

The background bubbles were reduced in the v22 balance ruling.

Existing game music and sound balance must be preserved.

The shell must not add its own sound effects or a second ambience layer.

The established audio behaviour, including browser/device audio activation requirements, remains within the game. The shell should not falsely report that sound is playing when the underlying audio context is suspended or unavailable.

The 3 a.m. ambience question remains Ben's ruling. The APK must not invent a new night-time sound policy.

## 8. Explicit exclusions from v1

To keep the application focused, the following are outside the settled scope:

- A separate Android TV application.
- A second simulation or parallel pond model in native Android code.
- A redesign or replacement of the HTML game.
- A home-screen widget.
- Push notifications for routine pond care or events.
- A gallery-management system.
- A permanent Android background service.
- Mandatory Google sign-in.
- A mandatory internet connection.
- A new audio engine or replacement sound library.
- A new game mode, tutorial or additional keeper workflow.

These exclusions are deliberate. They are not unfinished requirements.

## 9. Named pre-implementation gate: v29.2 persistence and lifecycle contract

Before any Android implementation begins, inspect the exact v29.2 source and establish whether the game provides the interfaces required by this paper.

The check must verify:

* A clean, explicit state export/import boundary, independent of internal localStorage keys.
* A versioned save envelope containing the game/save schema version and save metadata.
* Complete preservation of the persistent pond, population, lineage, genetics, learning, parentage, eggs, cyst bank and historical records.
* Safe restoration of existing saves, including migrated one-animal ponds.
* A reliable way to identify save revisions and detect divergent device histories.
* An explicit elapsed-time reconciliation entry point capable of handling arbitrary suspension intervals according to the game's existing simulation rules.
* Whether Automatic mode can continue coherently through suspension and process death without replaying ordinary animation ticks or losing elapsed time.

**Halt condition:** If the explicit state boundary is missing, or the game has no viable elapsed-time reconciliation path, Android implementation must stop. Return the findings to Ben and request a separately scoped and approved game-side patch before writing Android code.

The Android layer must not reach into game-specific localStorage keys, duplicate game state, or independently reconstruct simulation behaviour to work around a missing interface.

If the required interfaces already exist, document their actual names, inputs, outputs and behaviour, then proceed against those verified contracts.

This check is a gate, not permission to redesign the game or silently expand the APK scope.

## 10. Acceptance criteria

The v1 APK is accepted when the following behaviour is demonstrated on real devices.

Entry and offline use

- The app displays its brief branded splash and opens the existing pond.
- Google sign-in is offered but not required.
- Continue offline works.
- The keeper can play and save locally without a network connection.

Existing pond preservation

- An existing v29.2 pond can be opened without losing its history.
- A migrated one-animal save remains valid.
- The existing game continues to manage breeding, population, eggs, cyst bank and lineage.
- The complete persistent world survives application closure and reopening.

Cloud save

- A signed-in keeper can back up the pond.
- A second device can restore the same pond using the same Google account.
- Offline changes are retained and synchronised when connectivity returns.
- An older save cannot silently overwrite a newer valid save.
- Previous cloud versions remain available for recovery.
- Cloud failure does not prevent local play.

Lifecycle

- Suspending or terminating the app does not depend on JavaScript having continued to run.
- On return, the game restores and reconciles elapsed time coherently.
- Automatic mode continues to make meaningful progress according to the game's existing rules.
- Reconciliation does not duplicate elapsed intervals or events.

Television

- The phone hosts the live pond.
- Casting sends the phone's presentation to the TV.
- The TV presentation automatically adopts landscape.
- No manual phone rotation or settings navigation is required.
- The phone remains usable as the host and keeper interface.
- The tank remains the primary full-screen presentation.
- The application can keep the host display awake for the intended TV presentation.

Portable save and snapshot

- A complete pond can be exported and restored.
- Import does not silently destroy an existing pond.
- The actual tank presentation can be captured to the device gallery.

Game and sound integrity

- The embedded game retains its existing simulation, ecology, population, genetics and lineage behaviour.
- Existing present-mode interactions remain intact.
- The sound system remains the game's own system.
- Ben's recordings, event assignments and balance decisions are preserved.
- The APK introduces no duplicate audio or competing simulation.

## 11. Implementation boundary

The intended architecture is a thin Android application around the existing HTML game.

The implementation should be limited to the services required by the six-piece scope:

- Application launch and splash.
- WebView hosting.
- Reliable local persistence.
- Google sign-in and cloud save/synchronisation.
- Lifecycle save and reconciliation integration.
- Casting-compatible landscape presentation and keep-awake behaviour.
- Save export/import.
- Tank snapshot to gallery.

The Android layer should not absorb responsibilities already handled by the game.

The existing game should remain the single owner of the live pond. The persistence interface should carry the complete game state, not a parallel native interpretation of it.

Implementation should proceed against this paper, with the v29.2 save contract verification completed first. Acceptance is based on observed behaviour on the phone and television, not merely on code inspection or a successful build.

## 12. Final scope ruling

Digital Triops v1 is a phone-hosted, offline-first Android application with optional Google cloud persistence and automatic landscape casting to a television.

It consists of six pieces:

- Splash screen and first entry.
- Native Android shell hosting the existing game.
- Local persistence and recovery.
- Google cloud save and cross-device synchronisation.
- TV presentation, automatic landscape casting and keep-awake behaviour.
- Portable pond export/import and tank snapshot.

The existing game remains the living pond. Its population, ecological evolution, breeding, family history, sound and established interaction rules are preserved.

The phone owns the live experience. The TV receives its presentation. The cloud protects and carries the pond between devices. Local storage keeps it alive when the network is absent.

The product is one pond, continuing across animals, generations, devices and viewing surfaces.

Scope status: SETTLED — Ben approved.

Implementation status: NOT YET AUTHORISED.

Mandatory pre-implementation gate (§9, as amended): verify v29.2's persistence and lifecycle contract — explicit state boundary and elapsed-time reconciliation — before any Android implementation. Halt condition applies.
