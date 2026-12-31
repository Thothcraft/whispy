# `BleAudioService.swift`

<small>`Audio/BleAudioService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Audio/BleAudioService.swift)</small>

## class `BleAudioService : ObservableObject`

### `stopProcessing()`

Stop processing audio. Idempotent: safe to call after the stream has
already ended (the old `guard isProcessing` early-return skipped cleanup
in exactly that case, leaving the session unrecoverable).

## extension `BleAudioService`

### `isCodecSupported(for connection: DeviceConnection)`

Check if a device's audio codec is supported

### `getCodecInfo(for connection: DeviceConnection) async -> (codec: BleAudioCodec, supported: Bool, name: String)`

Get codec information for a device

## extension `BleAudioService : BleAudioProcessor.Delegate`
