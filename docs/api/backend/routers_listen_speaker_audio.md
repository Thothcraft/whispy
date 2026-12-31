# `routers.listen.speaker_audio`

<small>`routers/listen/speaker_audio.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/speaker_audio.py)</small>

Metadata interval pooling and bounded live embedding WAV encoding.

**`MAX_SPEAKER_EMBEDDING_AUDIO_SECONDS`** = `10.0`


## Functions

### `fresh_audio_ranges(pending: list[tuple[float, float]], incoming: list[tuple[float, float]], covered: list[tuple[float, float]], bounds: tuple[float, float]) -> list[tuple[float, float]]`

### `encode_query(pcm: bytes, sample_rate: int) -> bytes`

### `select_query_audio(ring: AudioRingBuffer, fresh: list[tuple[float, float]], *, prefer_recent: bool, sample_rate: int, capture_watermark: float | None = None, minimum_seconds: float = 0.5) -> tuple[bytes, list[tuple[float, float]]]`
