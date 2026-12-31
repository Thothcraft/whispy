# `CaptureStreamActivity.swift`

<small>`Audio/CaptureStreamActivity.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Audio/CaptureStreamActivity.swift)</small>

## class `CaptureStreamActivity : @unchecked Sendable`

Evidence that a capture driver is still delivering PCM, not merely that HAL
accepted its start. Each driver owns its own instance; a replacement cannot
inherit another driver's liveness. Silence is valid PCM for the system tap.

### `notePCM(byteCount: Int)`

### `reset()`
