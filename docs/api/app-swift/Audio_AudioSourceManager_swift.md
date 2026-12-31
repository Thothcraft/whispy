# `AudioSourceManager.swift`

<small>`Audio/AudioSourceManager.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Audio/AudioSourceManager.swift)</small>

## enum `AudioSource : String, CaseIterable`

Available audio input sources for transcription

## extension `ConversationSource`

## class `AudioSourceManager : ObservableObject`

### `startStreaming(onAudio: @escaping (Data) -> Void)`

Start streaming audio from the selected source
- Parameter onAudio: Callback receiving stereo PCM audio data (16kHz, 16-bit, 2 channels)

### `stopStreaming()`

Stop streaming audio

### `switchSource(to source: AudioSource)`

Switch to a different audio source
- Parameter source: The new audio source

## enum `AudioSourceError : LocalizedError`
