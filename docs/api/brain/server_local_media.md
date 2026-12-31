# `server.local_media`

<small>`server/local_media.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/local_media.py)</small>

CPU-only speech processing for the local Brain.

## Functions

### `speech_model()`

`@lru_cache(maxsize=1)`

### `transcribe_segments(audio: bytes, *, maximum_seconds: int | None = None)`

### `synthesize(text: str, *, voice: str = 'en') -> bytes`

### `synthesize_mp3(text: str) -> bytes`

### `read_screen_text(image: bytes) -> str`
