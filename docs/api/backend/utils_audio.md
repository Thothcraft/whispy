# `utils.audio`

<small>`utils/audio.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/audio.py)</small>

**`MAX_RING_BUFFER_SAMPLE_RATE`** = `48000`


## class `ExtractedPCM(bytes)`

PCM bytes plus a count of samples restored at known full-span ends.

- **`restored_samples`** = `int`

### `__new__(cls, pcm: bytearray, restored_samples: int) -> 'ExtractedPCM'`

## class `AudioRingBuffer`

Circular buffer storing last N seconds of PCM16 mono audio.

Positions are tracked with a per-write span ledger: each buffered chunk
remembers the wall time of its first sample (``write_positioned``, the
audio-timeline v2 path) or its end-of-arrival approximation (``write``,
the legacy path), so ``get_time_range``/``extract`` never assume that a
long arrival gap means continuous audio.

### `__init__(self, duration_seconds: float, sample_rate: int)`

### `write(self, data: bytes, timestamp: float)`

Append audio data; ``timestamp`` is the chunk's arrival (its end).

### `write_positioned(self, data: bytes, start_ts: float)`

Append audio whose first sample is at ``start_ts`` (capture projection).

### `get_time_range(self) -> Optional[Tuple[float, float]]`

Return (start_ts, end_ts) of audio currently in buffer.

### `extract(self, start_ts: float, end_ts: float) -> Optional[bytes]`

Extract the audio overlapping ``[start_ts, end_ts)`` by walking the span ledger.

Bytes are copied span by span, so a wall-clock arrival gap inside the
window is skipped rather than misread as continuous audio: the byte
ring holds only the bytes actually written, never the silence of a
client stall, and a window crossing a stall must not translate the
whole wall delta into one byte offset.

### `proven_byte_ranges(self, start_ts: float, end_ts: float) -> list[tuple[int, int]]`

Physical PCM positions intersecting a window; timestamps cannot invent bytes.

Use the same sample alignment as extraction. Absolute append positions
survive ring wrap and distinguish new buffered PCM from segment replays.

**Internal methods**

### `_append_bytes(self, data: bytes) -> None`

### `_record_span(self, start_ts: float, n_bytes: int) -> None`

### `_byte_window(self, lo: float, hi: float, span_start: float, span_bytes: int) -> tuple[int, int, int]`
