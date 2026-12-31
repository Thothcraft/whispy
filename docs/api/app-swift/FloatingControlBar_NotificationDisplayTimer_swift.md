# `NotificationDisplayTimer.swift`

<small>`FloatingControlBar/NotificationDisplayTimer.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/NotificationDisplayTimer.swift)</small>

## struct `NotificationDisplayTimer : Equatable, Sendable`

Pause/resume remaining-time tracker for a presented card.

Hover pauses; leaving resumes from the leftover duration.
The manager sleeps ``remaining(at:)`` and dismisses only when this reports
expiry while unpaused.

### `remaining(at now: Date)`

### `isExpired(at now: Date)`
