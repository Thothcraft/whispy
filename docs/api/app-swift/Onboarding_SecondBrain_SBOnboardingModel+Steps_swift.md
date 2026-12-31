# `SBOnboardingModel+Steps.swift`

<small>`Onboarding/SecondBrain/SBOnboardingModel+Steps.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/SecondBrain/SBOnboardingModel+Steps.swift)</small>

## extension `SBOnboardingModel`

### `requestPerm(_ key: String)`

Nothing is asked of macOS until the user clicks. The probes this has to do
first are cross-process, so the click dispatches onto the model's actor
rather than blocking the button.

### `performPermissionRequest(_ key: String)`

### `requestNotifications()`

Ask macOS for notification authorization through the same policy-driven
path Settings uses (`AppState.requestNotificationPermission()`), never
`UNUserNotificationCenter` directly. `notDetermined` raises the system
prompt; `denied` opens System Settings instead of re-asking a spent
prompt macOS will never show again.

### `requestFullDiskAccess()`

### `pollPermission(_ key: String)`

### `refreshPermCheck(_ key: String)`

Re-probe a single permission (each check writes the matching AppState flag).
Prefer `refreshPermCheckOffMain` anywhere the probe can repeat — the
Accessibility/FDA/Automation probes are cross-process and expensive.

### `precheckPerm(_ key: String)`

When a permission step appears, reflect a grant the user already has so it
shows ✓ instead of an Allow button they'd tap for nothing. Pre-existing
grants are folded in live rather than from a snapshot, so a reinstall
cannot leave a "Granted" row above a step that still wants an answer.

### `precheckPermOffMain(_ key: String)`

### `primeScreenCaptureConsentIfNeeded()`

Fire a single throwaway ScreenCaptureKit capture the first time Screen
Recording is confirmed granted during onboarding, so macOS surfaces the
"bypass the private window picker" consent here — while the user is already
granting screen access — instead of mid-question during the live screen demo
(the exact spot users hit it). See `ScreenCaptureService.primeCaptureConsent`.

### `isGranted(_ key: String)`

### `setPermOn(_ key: String)`

### `resetPermToAsk(_ key: String)`

Return a still-`.waiting` row to `.ask` so its Allow button reappears after
the poll times out without a grant (a later grant re-triggers the poll).

### `permState(_ key: String)`

### `answerMic()`

Skip on the mic step is a durable off for the automatic listening path: write
`.off` so launch/restore never tries to start (and prompt) again. Allowing
undoes an earlier skip so a user who goes Back and grants isn't left dark —
the capture step's explicit answer remains the final word either way.

### `answerSystemAudio()`

### `answerScreen()`

Skip on the screen step is a durable off for screen analysis — completion and
every later automatic restore read this as the user's standing intent instead
of force-enabling Rewind for someone who just declined it.

### `answerFiles()`

A granted Files step builds the local-file profile. A skipped step must
not enumerate Desktop/Documents/Downloads: touching those folders can
itself raise Files & Folders consent when Full Disk Access is absent.

### `startLocalFileScan()`

### `retryLocalFileScan()`

### `finishFilesStep()`

### `answerAccessibility()`

Skip on accessibility is a durable "not now": the sidebar must not pulse the
row as denied for a user who explicitly walked past it. macOS exposes no
denied/notDetermined distinction for AX, so the onboarding decision is the
only honest signal — an Allow clears it, a Skip sets it.

### `answerAutomation()`

### `answerNotifications()`

### `autoAdvanceIfCurrent(_ key: String)`

Advance past a permission step automatically once its grant lands — but only
when the user is still ON that step, so a late poll never skips a step they've
already moved past.

### `permissionKey(for step: Step)`

The permission key a step gates on, or nil for non-permission steps.

### `firstUnaskedStep(from target: Step)`

Starting at `target`, skip past any permission step whose cached permission
is already granted. The synchronous compatibility path is intentionally
limited to the state already available on the main actor; callers that
need a current TCC answer must use `firstUnaskedStepAwaitingCurrentProbes`.

## extension `SBOnboardingModel`

### `armShortcutSummon()`

Arm key detection exactly like the legacy OnboardingFloatingBarShortcutStepView:
suspend the live Ask-Omi Carbon hotkey (so pressing it doesn't steal focus or
get swallowed before our monitor sees it) and null the main menu (⌘O/⌘↩ are
NSMenu key equivalents that AppKit dispatches before local monitors). Both are
restored on leave. This is why the earlier attempt's monitor never fired.

### `prepareShortcutSelection(defaults: UserDefaults = .standard)`

Back keeps the current choice; a relaunch preserves saved chords before recommending a default.

### `disarmShortcutSummon()`

### `pickShortcut(_ shortcut: ShortcutSettings.KeyboardShortcut, isTalk: Bool)`

Pick + persist a shortcut. `isTalk` → push-to-talk chord (held, drives the
voice demo); otherwise the Ask-Omi open hotkey (tapped to open the window).

### `beginShortcutRecording(isTalk: Bool)`

### `recordShortcut(from event: NSEvent)`

### `answerShortcutTalk()`

## enum `RecordedChordDecision : Equatable`

What recording should do with the chord it just saw, as a value.

A value rather than a `guard` inside the monitor so the refusal is something a test can drive
and assert: the bug here was never *which* chords are refused, it was that the refusal produced
no observable effect at all.

## extension `SBOnboardingModel`

### `startScreenDemo()`

Wire the real floating bar + push-to-talk exactly like the legacy
OnboardingVoiceDemoView: isolate the demo conversation (onboardingFloating
draft + the `.onboarding()` journal surface via `isOnboarding`), force live
transcription, warm the bridge, and SHOW the notch so it stays visible while
the user holds their key and asks about the screen. Screen capture is
attached automatically for screen-aware questions; the answer streams into
the notch, which spins while Omi is thinking.

### `openThreeDoorsPage()`

Open the bundled three-doors page in the default browser. Only ever user-initiated, from the
step's "Open the doors" button, so the person reads the instructions before the page appears.

### `startScreenHistoryCaptureForDemo()`

Rewind normally starts from the home view, i.e. only after onboarding completes. The third
door asks about text that has scrolled off screen, which only screen history can answer, so
the demo needs capture running from the moment the doors open. Same gates as the home view:
the setting the user chose at the screen step, Screen Recording actually granted, keys loaded.

### `teardownVoiceDemo()`

### `answerScreenDemo()`

## extension `SBOnboardingModel`

### `connectorBrand(_ id: String)`

Brand mark for a connector row (agents + context), so every row shows its
real logo even when the app isn't installed (#10210). Brands without a
bundled logo (openclaw/hermes/files) fall back to the icon's default glyph.

### `refreshAgentStates()`

### `connectAgent(_ id: String)`

### `answerAgents()`

## extension `SBOnboardingModel`

### `refreshContextStates()`

### `connectContext(_ id: String)`

### `markContextImportConnected(_ connectorID: String)`

### `markPersistedContextConnectorConnected(_ connectorID: String)`

Receives the canonical persisted connector ID from the shared import
status store. Gmail's context-row ID differs from its Apps ID (`gmail`
vs `email`), so translate at this one authority boundary rather than
allowing a completed shared import to leave the onboarding row stale.

### `answerContext()`

## enum `ContextConnectionRoute : Equatable`

## struct `GoogleContextResolution : Equatable`
