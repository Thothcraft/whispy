# `StreamingPCMPlayer.swift`

<small>`FloatingControlBar/StreamingPCMPlayer.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/StreamingPCMPlayer.swift)</small>

## class `StreamingPCMPlaybackQueue <Buffer: AnyObject>`

Tracks buffers that AVAudioPlayerNode owns but has not reported as played yet.

`AVAudioPlayerNode.stop()` discards every scheduled buffer. Route/sample-rate
changes force us to stop and rebuild the node graph, so the app must own a
mirror of the scheduled tail and replay it after recovery. Keep this small
state machine separate from AVFoundation calls so route-change behavior is
testable without real audio hardware.

### `appendScheduled(_ buffer: Buffer)`

### `markPlayed(_ buffer: Buffer, generation completionGeneration: Int)`

### `buffersToReplayAfterConfigurationChange()`

### `clearForExplicitStop()`

## struct `Completion : Equatable, Sendable`

The result of accepting one physical buffer completion.

A completion is emitted only when the callback belongs to the queue's
current generation. The remaining count is intentionally bounded to
queue metadata; it contains no audio content and is useful for liveness
diagnostics and deciding whether this completion drained the tail.

## struct `StreamingPCMPlaybackProgress : Equatable, Sendable`

Progress emitted after one queued PCM buffer has physically played.

`playbackEpoch` identifies the scheduled buffer and is monotonic within a
live queue generation; earlier epochs are valid progress while a later
buffer remains queued. Consumers should fence the lifecycle with
`queueGeneration` and their active output lease, then use `isIdle` only for
the final callback. `queueGeneration` changes on configuration replay and
explicit stop, fencing callbacks from an old turn or replacement.

## enum `StreamingPCMRenderCapacity`

Keeps non-I/O audio units ready for the largest render slice macOS may ask
them to process after an output-route or sample-rate change.

CoreAudio can retain a route-specific `maximumFramesToRender` when an
`AVAudioEngine` graph is rebuilt. A later 512-frame render against a stale
480-frame ceiling fails with `kAudioUnitErr_TooManyFramesToProcess`; the
player remains nominally running, but no `.dataPlayedBack` callback arrives.
Apple documents 4096 frames as the safe capacity for non-I/O units. This
must be applied while render resources are deallocated.

## class `DeferredConfigurationRecovery : @unchecked Sendable`

### `schedule(action: @escaping () -> Void)`

### `cancel()`

## class `StreamingPCMPlayer : @unchecked Sendable`

Plays streamed mono PCM16 audio incrementally (OpenAI Realtime / Gemini Live
output is 24 kHz). Feed chunks with `enqueue(_:)`; they play back-to-back in
arrival order. Used by `RealtimeHubController` to play the realtime model's
spoken response as it streams in.

Ported from the `feature/gpt-realtime` worktree's `LiveVoiceSession` audio
path (path adapted to the `desktop/macos/…` layout).

### `enableManualRenderingForTesting()`

XCTest has no live CoreAudio I/O cycle. The opt-in localhost timing
harness uses AVAudioEngine's supported offline mode so it can exercise
decode, scheduling, and player start without changing production output.

### `enqueue(_ data: Data)`

### `stop()`
