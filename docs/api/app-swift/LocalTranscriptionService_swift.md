# `LocalTranscriptionService.swift`

<small>`LocalTranscriptionService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalTranscriptionService.swift)</small>

## class `LocalTranscriptionService : @unchecked Sendable`

On-device speech-to-text via FluidAudio (NVIDIA Parakeet TDT, CoreML on the Apple Neural Engine).

Drop-in alternative to the cloud `TranscriptionService` for the desktop mono path: it accepts the
*same* 16 kHz mono Int16 little-endian PCM the WebSocket path receives, accumulates it into fixed
windows, transcribes each window locally, and emits `TranscriptionService.BackendSegment` so the
existing UI / DB pipeline (`handleBackendSegments`) is unchanged.

Enabled via `OMI_LOCAL_STT=1` (or `defaults write <bundle> useLocalSTT -bool true`). No network,
no Deepgram. Model weights (~600 MB–1.25 GB) download from HuggingFace on first run and are cached.
The model follows the language (`STTLanguageCapability`): en → v2, ja → tdtJa, European → v3.

### `start(onSegments: @escaping SegmentsHandler, onModelLoadFailed: (@MainActor () -> Void)? = nil)`

Begin loading the model (async) and start the periodic flush loop.
`onModelLoadFailed` fires once if the model can't load, so the caller can fall back
to cloud transcription instead of recording into a void.

### `appendAudio(_ data: Data)`

Feed 16 kHz mono Int16 little-endian PCM — the same `Data` the WebSocket path sends.

### `setCapturePaused(_ paused: Bool, at now: Date)`

Record gate pauses without inserting silence or retiring the session's recognizer.

### `stop()`

Fire-and-forget stop. Prefer `await finish()` whenever the session lifecycle allows it —
`finish()` guarantees the final tail is persisted before the caller rotates/clears the
session. `stop()` only drains on a detached Task, so a caller that mutates session state
right after (e.g. the 4-hour restart path) can still race; it exists for teardown sites
that don't have an async context.

### `finish()`

Awaitable flush. Cancels the pump and transcribes ALL remaining audio, delivering the
final segments (synchronously on the main actor) before returning. Callers must `await`
this before clearing/rotating the session so the last words persist to the right
conversation instead of racing the async drain.

## struct `WindowTranscript : Sendable`

## Functions

### `request(_ request: SNRequest, didProduce result: SNResult)`
