# `ChatProvider+QuerySurface.swift`

<small>`Providers/ChatProvider+QuerySurface.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Providers/ChatProvider+QuerySurface.swift)</small>

## extension `ChatProvider`

## enum `QuerySurfaceChoice : Equatable`

Which surface a query resolves to. Extracted as a pure decision (in its own
file so the already-oversized `ChatProvider.swift` doesn't grow) so the
onboarding-isolation precedence — the part that regressed — is unit-testable.
