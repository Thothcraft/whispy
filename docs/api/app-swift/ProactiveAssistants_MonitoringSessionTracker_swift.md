# `MonitoringSessionTracker.swift`

<small>`ProactiveAssistants/MonitoringSessionTracker.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/MonitoringSessionTracker.swift)</small>

## struct `MonitoringSessionRecord : Codable, Equatable`

Durable snapshot of one monitoring session's timeline. Persisted as JSON
(see `MonitoringSessionStore`) so a crash or quit can be recovered at the
next launch instead of silently losing the whole session — see
`MonitoringSessionRecovery`.

## enum `MonitoringStopReason : String, CaseIterable, Sendable`

Closed set of reasons a monitoring session ended. Emitted verbatim as
`stop_reason` on `Monitoring Stopped`.

`.userToggle` is the default so every ordinary UI stop (sidebar toggle,
settings switch, floating-bar control) keeps compiling without a call-site
change. `.appQuit` and `.sessionLost` are never passed to
`stopMonitoring(reason:)` directly — they are produced only by the
recovery path (`MonitoringSessionRecovery`): `.appQuit` when
`applicationWillTerminate` managed to stamp `endedAt` before the process
died, `.sessionLost` when it did not (hard crash) and the last heartbeat is
all that is left.

## enum `MonitoringPauseSource : String, CaseIterable, Sendable`

What is currently holding monitoring paused.

Screen lock and system sleep are **independent, overlapping** interruption
sources: the standard password-after-sleep laptop path is lock -> sleep ->
wake -> unlock, and capture stays down across the whole of it. Tracking
them as a set (rather than one boolean, or a depth counter) is what makes
the paused interval close when the *last* source clears instead of the
first: `handleSystemWake` resumes unconditionally while the screen is still
locked, so a first-resume-wins model bills every second between wake and
unlock as active monitoring.

A duplicate pause from the same source is idempotent, and a resume from a
source that never paused is a no-op, so a spurious notification can neither
double-count an interval nor strand the session paused forever.

## enum `MonitoringDurationSource : String, CaseIterable, Sendable`

Closed set describing how trustworthy an emitted duration is.

`.wallClock` is the normal live-stop case. `.clockAnomaly` fires when the
system clock moved backwards mid-session (NTP correction, manual clock
change) and the raw end-minus-start would otherwise be negative — the
duration is clamped to 0 rather than emitting a negative number.
`.recoveredClean` / `.recoveredHeartbeat` are recovery-only, see
`MonitoringSessionRecovery`.

## struct `MonitoringSummary : Equatable`

A live monitoring session's outcome at the moment `stopMonitoring()`
finishes it. Durations are unrounded seconds — round to whole seconds only
when building an analytics payload (`MonitoringTelemetry`), never here.

## struct `MonitoringSessionTracker : Equatable`

Pure, deterministic tracker for one monitoring session's timeline. No
singletons, no timers, no PostHog — every method takes the current time as
an explicit `Date` so tests can drive it without depending on the wall
clock. `ProactiveAssistantsPlugin` owns exactly one instance across its
lifetime and calls `start` again for each new session.

### `quitStampedRecord(at date: Date)`

The record `applicationWillTerminate` should persist: this session, ended
now, with any open paused interval closed. Returns nil when there is no
live session to stamp, including one that already emitted a live stop.

Deliberately non-mutating and separate from `finish` — a quit stamp emits
no event (there is no synchronous PostHog flush at terminate time); the
event comes from `MonitoringSessionRecovery` at the next launch.

## enum `MonitoringSessionRecovery`

Recovers a persisted `MonitoringSessionRecord` found at next launch — the
session never got to emit a live `Monitoring Stopped`, either because the
app quit normally (`endedAt` was stamped synchronously by
`applicationWillTerminate`, but there is no synchronous PostHog flush at
terminate time) or because it crashed outright (`endedAt` is nil; the last
heartbeat is the only evidence it was ever alive).

Pure and deterministic like `MonitoringSessionTracker` — `now` is passed
in explicitly.

## struct `Outcome : Equatable`
