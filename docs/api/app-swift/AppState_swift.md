# `AppState.swift`

<small>`AppState.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState.swift)</small>

## enum `SystemAudioPermissionStatus : String`

## struct `SegmentTranslation : Identifiable`

Translation from backend (e.g., Japanese speech translated to English)

## struct `SpeakerSegment : Identifiable`

Speaker segment for diarized transcription

## enum `FinishConversationResult`

Result of finalizing a conversation

## enum `DesktopConversationMatchPolicy`

## struct `FinishedRecordingEnvelope : Equatable, Sendable`

## protocol `DesktopAlertPresenting : AnyObject`

### `present(title: String, message: String, completion: (@MainActor () -> Void)?)`

### `pauseQueueUntilAppActive()`

Stop draining the alert queue until Omi is the active app again.

Completions that hand the foreground to another app (System Settings)
must call this *before* that hand-off. `NSWorkspace.open` can return
while Omi is still active, so inferring a pause from the current shell
window would drain the next alert and hide it behind Settings.

## extension `DesktopAlertPresenting`

### `present(title: String, message: String)`

### `pauseQueueUntilAppActive()`

## class `AppState : ObservableObject`

### `publishMeetingCaptureActivity()`

A relaunch mid-meeting splits the call into two conversations; the updater defers on this.

### `resetOwnerScopedContent()`

Clear account-owned conversation UI state on an in-place account switch.
The .userDidSignOut handler in DesktopHomeView covers full sign-out (and
additionally resets onboarding and stops transcription); an in-place
switch posts only .runtimeOwnerDidChange, so without this the previous
account's folders, filters, counts, and people kept rendering.

### `initializeBluetoothIfNeeded()`

Initialize Bluetooth manager and subscribe to state changes
Call this only when the user reaches the Bluetooth onboarding step

## extension `Notification .Name`
