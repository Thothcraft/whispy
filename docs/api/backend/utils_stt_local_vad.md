# `utils.stt.local_vad`

<small>`utils/stt/local_vad.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/local_vad.py)</small>

Shared local-only Silero VAD; no cache, provider, or backend service imports.

**`_ASSETS_DIR`** = `os.path.join(os.path.dirname(__file__), 'assets')`

**`_MODEL_PATH`** = `os.path.join(_ASSETS_DIR, 'silero_vad.onnx')`

**`VAD_SAMPLE_RATE`** = `16000`

**`VAD_WINDOW_SAMPLES`** = `512`

**`VAD_CONTEXT_SAMPLES`** = `64`

**`_STATE_SHAPE`** = `(2, 1, 128)`


## class `VADAudioDecodeError(RuntimeError)`

Audio could not be decoded for a strict speech-eligibility decision.

## class `VADProcessingError(RuntimeError)`

The local VAD could not make a trustworthy speech decision.

## Functions

### `make_fresh_state() -> Tuple[np.ndarray[Any, Any], np.ndarray[Any, Any]]`

Return zeroed recurrent state + context for a new VAD stream.

Returns (state, context) where:
  state: float32 (2, 1, 128) — ONNX recurrent state
  context: float32 (1, 64) — tail of previous window

### `run_vad_window(audio_window: np.ndarray[Any, Any], state: np.ndarray[Any, Any], context: np.ndarray[Any, Any]) -> Tuple[float, np.ndarray[Any, Any], np.ndarray[Any, Any]]`

Run VAD on a single 512-sample window.

Args:
    audio_window: float32 array of shape (512,) — 16 kHz mono
    state: float32 array of shape (2, 1, 128) — recurrent state
    context: float32 array of shape (1, 64) — context from previous window

Returns:
    (speech_probability: float, new_state: np.ndarray, new_context: np.ndarray)

### `segments_from_16khz_samples(samples: np.ndarray[Any, Any], *, threshold: float = 0.5) -> List[Dict[str, Any]]`

Run Silero over 16 kHz mono samples and return speech segments.

### `offline_pcm_speech_segments(pcm: bytes) -> List[Dict[str, Any]]`

Strict, local-only VAD for canonical stored 16kHz mono PCM16.

Include the final partial window; VAD failure propagates to the caller.
No hosted request or cache.

## Internal functions

### `_get_ort_session() -> Any`

Lazy-init the shared ONNX InferenceSession (singleton, thread-safe).

ORT InferenceSession.run() is thread-safe for different input data.
Recurrent state is passed per-call, not stored on the session.
