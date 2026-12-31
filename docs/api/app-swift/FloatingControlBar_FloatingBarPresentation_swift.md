# `FloatingBarPresentation.swift`

<small>`FloatingControlBar/FloatingBarPresentation.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/FloatingBarPresentation.swift)</small>

## extension `FloatingControlBarWindow`

### `routePrimaryTextInputToMainAppAfterAgentExit()`

## enum `FloatingBarPreferenceMutation : Equatable`

Whether a presentation request is allowed to change the user's durable
Floating Bar preference. Onboarding may borrow the real bar for a demo, but
must leave that preference exactly as it found it.

## extension `FloatingControlBarWindow`

### `beginNotchRetraction(then completion: @escaping () -> Void)`

Starts the token-fenced retraction after presentation eligibility has
been established. Keeping this boundary independent of `isVisible`
lets lifecycle tests exercise stale deadlines on headless CI runners.

### `restoreNotchRevealProgressIfWindowStillVisible()`

### `scheduleNotchRevealCompletion(generation: Int, after duration: TimeInterval)`

### `cancelInFlightNotchReveal()`

## extension `FloatingControlBarManager`

Shared reveal implementation for persistent settings, temporary snoozes,
and direct Push-to-Talk presentation.

### `showForLaunch()`

Applies the saved launch preference without overriding a temporary
notification snooze. Push-to-Talk and Settings call `show()` instead.

### `showForOnboardingDemo()`

Shows the real Floating Bar for an onboarding voice demo without changing
the user's saved bar setting.

### `hideForOnboardingDemo()`

Retracts an onboarding voice demo without changing the user's saved bar
setting, then restores the durable bar if it is still enabled.

### `restoreDurableBarAfterOnboardingDemo()`

After a demo `orderOut`, put the user's saved bar back. Disabled and
snoozed bars stay hidden; the preference is never written.

### `retract(preferenceMutation: FloatingBarPreferenceMutation)`

## extension `Notification .Name`
