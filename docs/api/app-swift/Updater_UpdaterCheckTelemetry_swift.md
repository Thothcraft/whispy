# `UpdaterCheckTelemetry.swift`

<small>`Updater/UpdaterCheckTelemetry.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Updater/UpdaterCheckTelemetry.swift)</small>

## enum `UpdateCheckTrigger : String, Equatable, Sendable`

The source of an individual Sparkle update check.

Sparkle does not include the source of a check in its delegate callbacks. The
view model records this before invoking Sparkle, while the delegate falls
back to `automatic` for checks started by Sparkle's own scheduler.

## enum `UpdateCheckResult : String, Equatable, Sendable`

## struct `UpdateCheckAttempt : Equatable, Sendable`

Identity and bounded release metadata for one Sparkle update-check attempt.

## struct `UpdateCheckTerminal : Equatable, Sendable`

## class `UpdateCheckAttemptTracker : @unchecked Sendable`

Serializes Sparkle callbacks into one terminal outcome per check attempt.

Sparkle can deliver a duplicate `didAbortWithError` after a no-update callback.
Starts are registered only from Sparkle's admitted `mayPerform` boundary, where
its driver is serialized. Atomically consuming the identity therefore rejects
duplicate terminals without confusing a merely requested check for a real one.

### `finishFailure(diagnostics: UpdateFailureDiagnostics)`

Finish a failed Sparkle callback while separating expected automatic
offline checks from genuine updater failures. Manual checks remain failed
so the user still receives actionable feedback.

### `lastCompletedWasExpectedAutomaticOffline(for diagnostics: UpdateFailureDiagnostics)`

Sparkle may deliver a duplicate abort after the first failure callback
consumed the active attempt. Preserve the original trigger classification
so an automatic offline check cannot be replayed as a user-visible error.

### `isDuplicateOfLastTerminal(_ diagnostics: UpdateFailureDiagnostics)`

True when this abort is Sparkle re-delivering a terminal the tracker has
already closed for the same check.

`Update Check Completed` is deduplicated by consuming the attempt identity,
but the legacy `Update Check Failed` event has no identity of its own and
fires straight from the delegate. Sparkle's driver delivers `didAbortWithError`
more than once for a single check, so one failed check is counted once per
callback: on builds 0.12.187–0.12.212 the legacy event outran the
authoritative `result = failed` terminal by 3x to 47x, which is what made
`Update Check Failed` look like the dominant macOS reliability signal in the
2026-08 churn cohort.

A nil `lastTerminal` means nothing has been closed yet, so an abort without
a registered attempt is still reported rather than silently dropped.

## enum `UpdaterCheckTelemetry`

Emits updater lifecycle events without modifying the shared analytics
managers. Keeping this adapter updater-specific lets the terminal event carry
an attempt identity while `Update Check Failed` remains backward compatible.
