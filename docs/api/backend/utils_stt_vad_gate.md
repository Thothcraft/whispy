# `utils.stt.vad_gate`

<small>`utils/stt/vad_gate.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/vad_gate.py)</small>

VAD Streaming Gate — Issue #4644

Server-side VAD gate that skips sending silence to the STT provider,
using KeepAlive to maintain the connection and Finalize to flush
pending transcripts on speech→silence transitions.

Modes (VAD_GATE_MODE env var):
  off    — disabled, all audio forwarded (default)
  shadow — VAD runs and logs decisions, but all audio still forwarded
  active — VAD gates audio: silence skipped, KeepAlive sent instead

**`VAD_GATE_MODE`** = `os.getenv('VAD_GATE_MODE', 'off')`

**`VAD_GATE_PRE_ROLL_MS`** = `300`

**`VAD_GATE_HANGOVER_MS`** = `4000`

**`VAD_GATE_SPEECH_THRESHOLD`** = `0.65`

**`VAD_GATE_FINALIZE_SILENCE_MS`** = `300`

**`VAD_GATE_KEEPALIVE_SEC`** = `5`


## class `GateState(str, Enum)`

- **`SILENCE`** = `'silence'`
- **`SPEECH`** = `'speech'`
- **`HANGOVER`** = `'hangover'`

## class `GateOutput`

Output from processing one audio chunk through the gate.

Decorators: `dataclass`

- **`audio_to_send`** = `bytes`
- **`should_finalize`** = `bool`
- **`state`** = `GateState`
- **`is_speech`** = `bool`
- **`send_spans`** = `Tuple[Tuple[int, int], ...]`

## class `WallTimeMapper`

Maps STT provider audio-time timestamps to wall-clock-relative timestamps.

Provider timestamps are continuous (only counting audio actually sent).
When we skip silence via KeepAlive, provider time compresses vs wall time.
This mapper tracks checkpoints at each silence→speech transition to
convert provider timestamps back to wall-clock-relative timestamps.

- **`_MAX_CHECKPOINTS`** = `500`

### `__init__(self)`

### `on_audio_sent(self, chunk_duration_sec: float, chunk_wall_rel_sec: float) -> None`

Called when audio is actually sent to DG.

### `on_silence_skipped(self) -> None`

Called when silence is skipped (not sent to DG).

### `dg_to_wall_rel(self, dg_sec: float) -> float`

Convert DG audio-time to wall-clock-relative time.

## class `VADStreamingGate`

Per-session VAD gate that decides whether to send audio to the STT provider.

Uses ONNX Silero-VAD model's speech probability (not start/end events)
for robust per-chunk speech detection. Buffers VAD input samples to handle
chunk sizes smaller than the VAD window (e.g. 16ms at 16kHz = 256 samples).

The ONNX InferenceSession is shared process-wide (thread-safe).
Per-connection recurrent state (h/c) and context are stored on this instance.

Args:
    sample_rate: Input audio sample rate (Hz)
    channels: Number of audio channels
    mode: 'shadow' or 'active'
    uid: User ID for logging
    session_id: Session ID for logging
    speech_threshold: Probability that *starts* speech. Default VAD_GATE_SPEECH_THRESHOLD.
    continue_threshold: Probability that *keeps* speech once started. Defaults to
        speech_threshold (no hysteresis). Clamped so it cannot exceed the start threshold.
    hangover_ms: Silence tail after the last speech frame. Default VAD_GATE_HANGOVER_MS.

### `__init__(self, sample_rate: int = 16000, channels: int = 1, mode: str = 'active', uid: str = '', session_id: str = '', *, speech_threshold: Optional[float] = None, continue_threshold: Optional[float] = None, hangover_ms: Optional[int] = None)`

### `activate(self) -> None`

Switch from shadow to active mode (used after speech profile completes).

Advances the WallTimeMapper cursor to account for all audio sent during
shadow mode. Without this, the mapper would think provider cursor is at 0
and over-shift all timestamps after the first gated silence gap.

### `needs_keepalive(self, wall_time: float) -> bool`

Check if a keepalive should be sent to prevent STT provider timeout.

### `decision_params(self) -> Tuple[float, float, float]`

(start threshold, continue threshold, hangover ms) for the edge shadow.

### `process_audio(self, pcm_data: bytes, wall_time: float, score_pcm: Optional[bytes] = None, start_sample: Optional[int] = None) -> GateOutput`

Process an audio chunk through the VAD gate.

Args:
    pcm_data: Raw PCM16 audio bytes forwarded on admit (pre-roll / send)
    wall_time: Wall-clock timestamp of this chunk
    score_pcm: Optional same-length copy for Silero only. Windowed ingest
        AGC passes a level-corrected copy here so the stored buffer stays
        original-level. Ignored when missing or a different length.
    start_sample: Optional capture position of pcm_data's first sample
        (audio-timeline v2). Enables GateOutput.send_spans.

Returns:
    GateOutput with audio to send and control signals

### `classify_capture_speech(self, start_sample: int, end_sample: int) -> str`

Classify a mapped window against retained raw VAD decisions.

### `consume_speech_ms_delta(self) -> int`

Consume and reset the speech_ms delta since last call.

Used by the usage recording loop to periodically flush speech_ms
to Redis/Firestore for fair-use tracking (#5746).
Thread-safe: called from the same asyncio task that feeds audio.

### `get_metrics(self) -> Dict[str, Any]`

Return gate metrics for logging/monitoring.

### `to_json_log(self) -> Dict[str, Any]`

Return JSON-safe metrics with derived quality/cost fields.

### `remap_segments(self, segments: List[Dict[str, Any]]) -> None`

Remap STT provider timestamps to wall-clock-relative if gate is active.

### `record_keepalive(self, wall_time: float) -> None`

Record a keepalive send using the gate public API.

**Internal methods**

### `_convert_for_vad(self, pcm_data: bytes) -> np.ndarray[Any, Any]`

Convert audio to float32 at 16kHz mono for VAD.

### `_report_to_edge(self, report: Callable[[], None]) -> None`

Run an edge-shadow report; a failure detaches the tap, never the gate.

### `_decision_threshold(self) -> float`

Start threshold in SILENCE; continue threshold once speech is established.

### `_run_vad(self, pcm_data: bytes) -> bool`

Run ONNX Silero VAD on audio chunk. Returns True if speech detected.

Uses the shared ONNX InferenceSession with per-connection recurrent
state (h/c stored on this instance). No model pool needed — ONNX
sessions are stateless and thread-safe for different input data.

Buffers samples across chunks to handle cases where chunk size < window size.

### `_record_prometheus_audio(self) -> None`

Record newly finalized sent/skipped audio without double-counting pre-roll.

### `_spans_of(pieces: Sequence[Tuple[bytes, Optional[int]]]) -> Tuple[Tuple[int, int], ...]`

`@staticmethod`

Capture spans of consecutive pre-roll pieces, or () without positions.

### `_update_state(self, pcm_data: bytes, is_speech: bool, wall_time: float, start_sample: Optional[int] = None) -> GateOutput`

State machine transition logic.

``start_sample`` is the capture position of pcm_data's first sample on
v2 sessions; the returned GateOutput.send_spans then describes exactly
which capture samples the forwarded audio covers, pre-roll included.

## class `GatedSTTSocket(STTSocket)`

Wraps an STTSocket with built-in VAD gate.

When gate is active:
  - send() runs VAD internally, only forwards speech audio to the STT provider
  - Automatically calls finalize() on speech→silence transitions
  - finish() flushes pending transcript before closing
When gate is None or mode='shadow':
  - Acts as transparent pass-through

This keeps all VAD logic out of transcribe.py.

### `__init__(self, stt_connection: STTSocket, gate: Optional['VADStreamingGate'] = None, passthrough_audio: bool = False, send_tracker: Any = None)`

### `is_connection_dead(self) -> bool`

`@property`

### `death_reason(self) -> Optional[str]`

`@property`

### `async wait_send_capacity(self, limit: int | None = None, timeout: float | None = None) -> bool`

### `typed_death_reason(self) -> Optional[str]`

`@property`

Proxy the wrapped socket's typed rejection (None when untyped).

### `send(self, data: bytes, wall_time: Optional[float] = None, start_sample: Optional[int] = None) -> bool`

Send audio through VAD gate and report whether it was accepted.

### `idle_close_enabled(self) -> bool`

`@property`

### `async complete_send(self) -> bool`

### `commit_send(self) -> None`

### `send_admitted_audio(self, data: bytes, spans: Any) -> bool`

### `take_unsent_packet(self) -> Any`

### `take_unsent_audio(self) -> bytes`

### `finalize(self) -> None`

Flush pending transcript.

### `finish(self) -> None`

Close STT connection. Flushes first if gate is active.

### `remap_segments(self, segments: List[Dict[str, Any]]) -> None`

Remap STT provider timestamps from audio-time to wall-clock-relative time.

### `get_metrics(self) -> Optional[Dict[str, Any]]`

Return gate metrics, or None if no gate.

### `is_gated(self) -> bool`

`@property`

**Internal methods**

### `_counted(self, audio: bytes) -> bytes`

Count frames that are not whole 16-bit samples, as the provider receives them.

The gate re-chunks, so a count taken before it does not describe what a provider
gets. Deepgram accepts a misaligned frame silently; Velma rejects it and closes the
session, so the live Deepgram path is where that risk is measurable.

## Functions

### `is_gate_enabled() -> bool`
