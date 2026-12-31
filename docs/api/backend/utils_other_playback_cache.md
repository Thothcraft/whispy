# `utils.other.playback_cache`

<small>`utils/other/playback_cache.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/playback_cache.py)</small>

Immutable derived audio writes. GCS preconditions arbitrate cross-worker races.

## Functions

### `cached_manifest(blob: Any) -> tuple[int, list[dict[str, Any]]] | None`

### `write_once(blob: Any, data: bytes, *, spans: list[dict[str, Any]] | None = None) -> bool`

## Internal functions

### `_valid_spans(spans: Any) -> bool`

### `_discard_pair(blob: Any, generation: Any, manifest: Any) -> None`
