# `AudioMixer.swift`

<small>`AudioMixer.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AudioMixer.swift)</small>

## class `AudioMixer : @unchecked Sendable`

Mixes microphone and system audio into a single stream for transcription.

Two output modes:
- `.mono`: mic and system are summed (with clip protection) into a single
16kHz mono Int16 stream. Use when the backend is configured for `channels=1`.
- `.stereo`: mic on left, system on right, interleaved. Use when the backend
accepts multichannel audio with per-channel speaker mapping.

### `start(onChunk: @escaping AudioChunkHandler)`

Start the mixer
- Parameter onChunk: Callback receiving mono (summed) or stereo (interleaved)
16-bit PCM at 16kHz depending on `outputMode`.

### `stop()`

Stop the mixer and flush remaining audio

### `setMicAudio(_ data: Data)`

Add microphone audio (16kHz mono Int16 PCM)

### `setSystemAudio(_ data: Data)`

Add system audio (16kHz mono Int16 PCM)

## enum `OutputMode`
