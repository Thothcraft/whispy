# `AppState+SystemActions.swift`

<small>`AppState/AppState+SystemActions.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/AppState+SystemActions.swift)</small>

## extension `AppState`

### `requestMicrophonePermission()`

### `checkMicrophonePermission()`

Check microphone permission status

### `isMicrophonePermissionDenied()`

Check if microphone permission was explicitly denied

### `isScreenRecordingPermissionDenied()`

Check if screen recording permission is denied (onboarding complete, capture
intent on, permission missing). A skip during onboarding turns the intent off,
so "onboarded but never asked" no longer pulses as denied.

### `resetMicrophonePermissionViaTerminal(shouldRestart: Bool = false)`

Reset microphone permission via Terminal (Option 2: Visible to user)
If shouldRestart is true, the app will restart after the terminal command

### `recordSystemAudioCaptureOutcome(_ status: SystemAudioPermissionStatus)`

### `primeSystemAudioPermission()`

Prime the same Core Audio tap used by real capture and reconcile its
observed outcome into the shared permission state.

### `checkSystemAudioPermission()`

Check system audio support and retain the last observed tap result.

Core Audio process taps (macOS 14.4+) do not provide a preflight API. Unlike
Screen Recording, the truthful product state comes from a real tap outcome.
An idle refresh cannot produce newer evidence, so it must not erase the
successful prime performed during onboarding. A later real tap failure
replaces this state through `recordSystemAudioCaptureOutcome`.

### `triggerSystemAudioPermission()`

Trigger system audio permission by actually testing capture
This verifies system audio works by briefly starting and stopping capture

### `prepareTranscriptionRestartAfterSettingsChange()`

Stop the active session and wait until its microphone IOProc is physically gone.
Settings uses this boundary before reopening capture with changed preferences.

## extension `Notification .Name`

## enum `SystemCommandOutcome : Equatable`

Structured outcome of a system / privileged shell-out (`tccutil`,
`lsregister`, `sqlite3` on `TCC.db`, `xattr`, …).

These call sites previously used `try? process.run()`, which dropped *both*
launch failures and non-zero exits silently — a failed provenance strip broke
future Sparkle updates, and a failed `tccutil`/`sqlite3` reset looked
identical to success (BL-022). Making the outcome explicit lets callers log it
with context and, where a UI surface exists, reflect it — without ever
crashing.

### `logResult(_ label: String)`

Emit a single structured log line. Success is `log`; any failure is
`logError` so it surfaces in error triage instead of vanishing. Use for
commands that are expected to succeed (permission resets, provenance strip);
for best-effort tools whose non-zero exit is benign, log `summary` directly.

## enum `SystemCommand`

Runs system/privileged shell-outs and returns a structured outcome instead of
throwing or silently swallowing. stderr is captured (bounded + sanitized) so
failures are diagnosable; stdout is discarded. Blocking — call off the main
thread for slow tools.

## Functions

### `sanitizedCommandOutput(_ raw: String, maxLength: Int = 200)`

Collapse captured command output to a single, control-char-free, length-
bounded snippet safe to log. The privileged system tools used here don't emit
user secrets, so this bounds noise rather than scrubbing PII.
