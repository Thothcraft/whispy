# `STTSessionState.swift`

<small>`AppState/STTSessionState.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/STTSessionState.swift)</small>

## struct `STTSessionState : Equatable`

Pure policy + transition state for cloud ↔ on-device STT fallback.
All resolution rules live here so AppState only orchestrates I/O.

### `canBeginLocalToCloudFallback(isTranscribing: Bool)`

## enum `ResolvedMode : Equatable`

## enum `FallbackDirection : Equatable`
