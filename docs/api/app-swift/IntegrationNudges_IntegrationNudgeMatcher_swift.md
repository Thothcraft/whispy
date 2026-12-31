# `IntegrationNudgeMatcher.swift`

<small>`IntegrationNudges/IntegrationNudgeMatcher.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/IntegrationNudges/IntegrationNudgeMatcher.swift)</small>

## enum `IntegrationNudgeMatcher`

Resolves "which integration is this window about?" from the frontmost app.

Pure and synchronous so the whole recognition surface — including every
false-positive risk in the browser-title heuristics — is unit-testable
without a window server.

## struct `Match : Equatable`

## struct `Window : Equatable`

The frontmost window, as much of it as the app can see.

`windowTitle` is nil when Screen Recording permission has not been granted.
That degrades browser-site recognition to nothing and leaves native-app
recognition working, which is the right failure direction: a missed nudge,
never a wrong one.
