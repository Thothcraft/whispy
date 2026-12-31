# `utils.other.audio_outbox`

<small>`utils/other/audio_outbox.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/audio_outbox.py)</small>

Immutable media + generation-pinned manifest; local disk is never custody.

The media lives in raw-live, so existing playback discovery can recover it even
if the pusher disappears before projecting its legacy chunk/audio_files entry.
Manifests are content addressed and retained; no successful projection deletes
the original. A receipt exists only after BOTH immutable objects commit.

## class `AudioReceipt`

Decorators: `dataclass(frozen=True)`

- **`bucket`** = `str`
- **`path`** = `str`
- **`generation`** = `str`
- **`sha256`** = `str`
- **`manifest_path`** = `str`
- **`manifest_generation`** = `str`
- **`manifest_sha256`** = `str`
- **`pcm_sha256`** = `str | None`
- **`conversation_id`** = `str | None`
- **`start`** = `float`
- **`samples`** = `int`
- **`sample_rate`** = `int`

### `to_dict(self) -> dict[str, Any]`

## class `AudioProjection`

Accepted derivative window; the custody receipt always covers the original.

Decorators: `dataclass(frozen=True)`

- **`receipt`** = `AudioReceipt`
- **`start`** = `float`
- **`offset_samples`** = `int`
- **`samples`** = `int`
- **`frames`** = `tuple[dict, ...]`

### `__post_init__(self)`

### `conversation_id(self) -> str | None`

`@property`

### `sample_rate(self) -> int`

`@property`

## Functions

### `commit_capture(uid: str, raw: bytes, name: str, metadata: dict[str, Any], frames: list[dict], *, data_protection_level: str | None = None) -> AudioReceipt`

Return an audio-only receipt, never a transcript-commit certificate.

### `read_pcm(uid: str, receipt: AudioReceipt) -> bytes`

`@object_get_reader(Reader.RECEIPT_READBACK)`

Hydrate only the pinned generation and verify actual decoded PCM bytes.

### `commit_pcm_window(uid: str, pcm: bytes, conversation_id: str | None, start: float, sample_rate: int, source_root: str, first_sequence: int, frames: list[dict[str, Any]], *, data_protection_level: str | None = None, clock_source: str = 'server_projected', framed: bool = False) -> AudioReceipt`

Commit one immutable media+manifest pair for a window of PCM frames.

``frames`` are the caller's per-frame checkpoints (sequence, offsets,
digests), pinned verbatim into the manifest; ``first_sequence`` names the
window content-addressably like the single-frame path does.

### `commit_pcm(uid: str, pcm: bytes, conversation_id: str | None, timestamp: float, sample_rate: int, source_root: str, sequence: int, *, data_protection_level: str | None = None, clock_source: str = 'server_projected') -> AudioReceipt`

## Internal functions

### `_generation(blob) -> str`
