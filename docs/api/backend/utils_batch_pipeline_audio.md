# `utils.batch_pipeline.audio`

<small>`utils/batch_pipeline/audio.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/audio.py)</small>

GPU-independent canonical WAV and authenticated capture-context envelope.

**`RATE`** = `16000`


## class `AudioUnit`

Decorators: `dataclass(frozen=True)`

- **`capture_at`** = `float`
- **`wav`** = `bytes`
- **`duration_seconds`** = `float`
- **`coverage_runs`** = `tuple[dict, ...]`
- **`stored_capture_at`** = `float | None`
- **`recovery_id`** = `str | None`
- **`source_reuse_key`** = `str | None`
- **`source_frames`** = `int | None`

## Functions

### `audio_unit(capture_at: float, pcm: bytes) -> AudioUnit`

### `with_context(wav: bytes, context: dict) -> bytes`

Freeze provenance inside the encrypted WAV, outside the PCM data chunk.

### `read_context(wav: bytes) -> dict`
