# `ProactiveAssistantsPlugin.swift`

<small>`ProactiveAssistants/ProactiveAssistantsPlugin.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/ProactiveAssistantsPlugin.swift)</small>

## enum `ProactiveCapturePolicy`

Pure gating policy for scheduled screen-capture ticks. Extracted so the
precondition is unit-testable: a scheduled capture may run only while
monitoring and neither recovering nor background-polling. This is the
contract stopMonitoring must restore — if it fails to clear the recovery /
background-polling flags, every subsequent tick is gated off even though
monitoring is nominally on.

## enum `ResumeMode : Equatable`

## class `ProactiveAssistantsPlugin : NSObject`

### `updateScreenCaptureHealthState(_ health: ScreenCaptureHealth)`

### `finishRewindFrameProcessing()`

### `stampMonitoringSessionAppQuit(at date: Date = Date())`

Cheap synchronous disk stamp for `applicationWillTerminate` — there is
no synchronous PostHog flush available at terminate time, so this and
`MonitoringSessionRecovery` are how a normal quit while monitoring gets
its `Monitoring Stopped` event (recovered at the next launch) instead of
silently losing the session.

### `systemIdleSeconds()`

Seconds since the last HID (keyboard/mouse) event. Used to pause capture
when the user is away from the machine without polling the screen.

Must query `kCGAnyInputEventType`, not `.null`: `.null` (raw 0) asks for time
since the last *null-type* event, which essentially never occurs, so the value
grows without bound and the 60s idle gate silently swallowed every capture tick
while the user was actively typing (measured live: `.null` reported 322s idle at
the same instant the any-input sentinel reported 0.00006s).

### `triggerGlow(colorMode: GlowColorMode = .focused)`

Trigger glow effect manually (for testing)

## extension `Notification .Name`
