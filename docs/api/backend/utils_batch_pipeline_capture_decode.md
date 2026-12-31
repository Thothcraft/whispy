# `utils.batch_pipeline.capture_decode`

<small>`utils/batch_pipeline/capture_decode.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/capture_decode.py)</small>

CPU-only strict WAL decoding and bounded capture-clock packing.

**`UNIT_FRAMES`** = `3600 * RATE`

**`MAX_JOIN_GAP_FRAMES`** = `30 * RATE`

**`DETERMINISTIC_DECODE_MESSAGES`** = `frozenset({'truncated sync audio frame', 'invalid sync audio frame', 'empty sync audio', 'unsupported sync PCM format', `

**`AUDIO_DECODE_FAILED_DETAIL`** = `'Audio decode failed'`


## Functions

### `is_deterministic_decode_failure(error: BaseException) -> bool`

Only a closed set of uploaded-bytes faults; never a config or IO failure.

### `decode_units(paths: list[str], *, max_seconds: float = 3600, coverage_context: dict | None = None, received_at: float | None = None) -> Generator[AudioUnit, None, None]`

## Internal functions

### `_frame_count(path: str) -> int`

### `_canonical(path: str) -> bytes`
