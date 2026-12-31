# `utils.batch_pipeline.voice_centroids`

<small>`utils/batch_pipeline/voice_centroids.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/voice_centroids.py)</small>

Bounded Omi-v2 evidence; no names, transcript, audio or IO in its schema.

**`SCHEMA`** = `1`

**`SPACE`** = `'wespeaker-resnet34:v2'`

**`DIMENSION`** = `256`

**`MAX_LABELS`** = `32`

**`MAX_BYTES`** = `64 * 1024`

**`CAPTURE_TTL`** = `24 * 3600`

**`FINALIZED_TTL`** = `3600`

**`MAX_CLIP_SECONDS`** = `15`

**`RATE`** = `16000`


## Functions

### `deadline(capture_at: float, finalized_at: float | None = None) -> float`

### `encode(payload: dict) -> bytes`

### `decode(body: bytes) -> dict`

### `extract(wav: bytes, turns: list, capture_at: float, extractor, *, execution_deadline: float = float('inf'), exclude_labels: set[str] | None = None, measured_windows: dict | None = None) -> dict`

One <=15s clip per local label, exclusively attributed PCM only.

Merge each label's intervals before subtracting every other label. This
prevents overlapping/duplicate turns from multiplying measured evidence.
