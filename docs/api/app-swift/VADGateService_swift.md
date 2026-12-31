# `VADGateService.swift`

<small>`VADGateService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/VADGateService.swift)</small>

## class `SileroVADModel`

Wraps Silero VAD ONNX model for speech probability inference.
Input: 512 Float32 samples at 16kHz. Output: speech probability [0,1].

### `predict(_ samples: [Float])`

Run inference on 512 Float32 samples. Returns speech probability.

### `resetStates()`

## enum `GateState`

## struct `GateOutput`

## struct `BatchGateOutput`

## class `DgWallMapper`

Maps Deepgram audio-time timestamps to wall-clock-relative timestamps.
When silence is skipped, DG time compresses vs wall time. This mapper
tracks checkpoints at silence-to-speech transitions to remap.

### `onAudioSent(chunkDuration: Double, wallTime: Double)`

### `onSilenceSkipped()`

### `dgToWall(_ dgSec: Double)`

## class `VADGateService`

On-device VAD gate that skips silence to reduce Deepgram API usage.
Runs Silero VAD on each channel independently (deinterleaved from stereo).
Audio is gated when BOTH channels are silent.

### `processAudio(_ stereoData: Data)`

Process stereo Int16 audio through the VAD gate.
Returns audio to send (may be empty) and whether to finalize.

### `needsKeepalive()`

Check if a keepalive should be sent to prevent Deepgram timeout.

### `remapTimestamp(start: Double, end: Double) -> (Double, Double)`

Remap Deepgram timestamps to wall-clock-relative timestamps.

### `processAudioBatch(_ stereoData: Data)`

Process stereo Int16 audio through VAD, accumulating a buffer until silence.
Returns a completed buffer when hangover→silence transition occurs.

### `flushBatchBuffer()`

Flush remaining batch audio buffer (call when recording stops).
