# `BleAudioProcessor.swift`

<small>`Audio/BleAudioProcessor.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Audio/BleAudioProcessor.swift)</small>

## class `BleAudioProcessor`

Processes audio data from BLE devices
Handles frame reassembly, codec decoding, and integration with transcription
Ported from: omi/app/lib/utils/audio/wav_bytes.dart (WavBytesUtil)

### `updateCodec(_ newCodec: BleAudioCodec)`

Update the codec (e.g., after reading from device)

### `processAudioData(_ data: Data)`

Process raw audio bytes from BLE device
Call this with each BLE notification data
- Parameter data: Raw audio data from BLE characteristic

### `processFrame(_ frame: Data)`

Process a complete audio frame (already extracted from BLE packets)
Use this for devices that pre-extract frames (Fieldy, Limitless)

### `processFrames(_ frames: [Data])`

Process multiple frames at once

### `reset()`

Reset processor state (call when starting new recording session)

### `getStatistics() -> (frames: Int, bytes: Int, lostPackets: Int)`

Get processing statistics

## struct `AudioFrame`

Audio frame with metadata

## protocol `Delegate : AnyObject`

Delegate for receiving decoded audio

### `bleAudioProcessor(_ processor: BleAudioProcessor, didDecodeSamples samples: [Int16])`

Called when PCM audio samples are ready

## extension `BleAudioProcessor`

## extension `BleAudioProcessor`
