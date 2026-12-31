# `SystemAudioCaptureService.swift`

<small>`SystemAudioCaptureService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/SystemAudioCaptureService.swift)</small>

## class `SystemAudioCaptureService : @unchecked Sendable`

### `teardown()`

### `startCapture(onAudioChunk: @escaping AudioChunkHandler, onAudioLevel: AudioLevelHandler? = nil)`

Start capturing system audio
- Parameters:
- onAudioChunk: Callback receiving 16-bit PCM audio data chunks at 16kHz mono
- onAudioLevel: Optional callback receiving normalized audio level (0.0 - 1.0)

### `stopCapture()`

Stop capturing system audio

## enum `SystemAudioCaptureError : LocalizedError`
