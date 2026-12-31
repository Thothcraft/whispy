# `RewindCitationFocusState.swift`

<small>`Rewind/UI/RewindCitationFocusState.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/UI/RewindCitationFocusState.swift)</small>

## class `RewindCitationFocusState`

### `request(_ screenshotID: Int64)`

### `consumeRequest()`

Consume the request only when the complete owner lease is still current. The returned lease
must be passed through every asynchronous read and into the timeline admission boundary.

### `consume()`

## struct `Request : Equatable, Sendable`

The one-shot request carries the complete authorization snapshot rather than only a user id
and generation. A same-uid sign-out/sign-in must not be able to reuse a row id while an async
destination lookup is suspended.

## extension `Notification .Name`

## enum `RewindCitationUnavailablePresentationPolicy`
