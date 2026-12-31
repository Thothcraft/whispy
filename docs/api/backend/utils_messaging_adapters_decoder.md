# `utils.messaging.adapters.decoder`

<small>`utils/messaging/adapters/decoder.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/adapters/decoder.py)</small>

Locked FFmpeg wheel first, with an observable system fallback and startup probe.

**`UNAVAILABLE`** = `'Messaging audio decoder unavailable: sync locked backend dependencies or install FFmpeg.'`


## class `MediaDecoderUnavailable(RuntimeError)`

Installation failure, distinct from unreadable user audio.

## Functions

### `get_media_decoder() -> str`

`@lru_cache(maxsize=1)`

Validate once at channel startup; never download a binary at runtime.

## Internal functions

### `_probe(executable: str) -> None`

### `_wheel_decoder() -> tuple[str, bool]`

### `_fallback() -> None`
