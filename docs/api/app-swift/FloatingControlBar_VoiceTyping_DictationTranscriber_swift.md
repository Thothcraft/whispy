# `DictationTranscriber.swift`

<small>`FloatingControlBar/VoiceTyping/DictationTranscriber.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoiceTyping/DictationTranscriber.swift)</small>

## struct `DictationTranscriber : Sendable`

Turns a finished turn's audio into its best available transcript.

Accuracy first, then availability: the backend's pre-recorded recognizer
(`/v2/voice-message/transcribe`, `velma-2` first) hears the whole utterance
with the on-screen vocabulary as context, and it is what a dictation is
transcribed with whenever it can be reached. The on-device Parakeet model —
already loaded for language identification — is the fallback, and with no
network it is the only recognizer there is. A turn never ends with nothing
while either can still answer.

The recognizers are injected so the order can be exercised without a
network or a model.

### `outcome(for audio: Data)`

Detailed result for owners that must distinguish an ordinary empty
decode from a recognizer that exceeded its liveness contract.

## enum `Source : String, Equatable, Sendable`

## struct `Result : Equatable, Sendable`

## enum `UnavailableReason : String, Equatable, Sendable`

## enum `Outcome : Equatable, Sendable`
