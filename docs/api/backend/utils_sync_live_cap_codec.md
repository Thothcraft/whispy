# `utils.sync.live_cap_codec`

<small>`utils/sync/live_cap_codec.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/live_cap_codec.py)</small>

Bounded speech Opus, decoded to ordinary PCM WAV for held recovery.

**`MAX_OBJECT_BYTES`** = `128 * 1024`


## Functions

### `encode(path: str, pcm: bytes, rate: int, *, max_bytes: int = MAX_OBJECT_BYTES) -> None`

### `decode(source: str, destination: str, rate: int, frames: int) -> None`

### `pcm_description(path: str) -> tuple[int, int, str]`

## Internal functions

### `_ffmpeg(args: list[str], *, pcm: bytes | None = None, timeout: float = 20) -> bytes`
