# `utils.other.raw_audio`

<small>`utils/other/raw_audio.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/raw_audio.py)</small>

Capture containers and provenance. No storage clients or import-time IO.

**`WAL_FORMAT`** = `'omi-wal-uint32le-opus-v1'`

**`UNKNOWN`** = `'unknown'`

**`MAX_PACK_BYTES`** = `16 * 1024 * 1024`


## class `CapturePack`

Decorators: `dataclass`

- **`codec`** = `str`
- **`sample_rate`** = `int`
- **`channels`** = `int`
- **`conversation_id`** = `str | None`
- **`start`** = `float | None`
- **`end`** = `float | None`
- **`sequence_count`** = `int`
- **`gap_count`** = `int`
- **`data`** = `bytearray`
- **`pcm_digest`** = `Any`
- **`pcm_proven`** = `bool`

### `boundary(self, conversation_id: str | None, timestamp: float, incoming: int) -> bool`

### `append(self, payload: bytes, conversation_id: str | None, timestamp: float, samples: int, decoded: bytes | None = None) -> None`

### `encoded(self, *, preserve_pcm: bool = False, compact_custody_pcm: bool = False) -> tuple[bytes, dict[str, Any]]`

## Functions

### `wal_packets(raw: bytes)`

### `provenance(raw: bytes, supplied: dict[str, Any]) -> dict[str, str]`

### `filename_provenance(path: str) -> dict[str, Any]`

### `packet_provenance(raw: bytes, metadata: dict[str, Any]) -> dict[str, Any]`

Read framing/header provenance without decoding or transforming intake.

### `decode_capture(raw: bytes, metadata: dict[str, str], output_rate: int = 16000) -> bytes`

### `decode_capture_frames(raw: bytes, metadata: dict[str, str], frames: list[dict], output_rate: int = 16000) -> bytes`

Decode exactly the frames the writer recorded, in capture order.

A pack without a declared frame schema can still carry a custody manifest
whose frames name each packet's byte range and sample count. Decoding the
container as one continuous stream would silently close the writer's gaps;
this walks the recorded frames instead, so every sample keeps its capture
position and a retained zero-sample frame contributes no audio.
