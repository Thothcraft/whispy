# `utils.desktop_update_resolver`

<small>`utils/desktop_update_resolver.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/desktop_update_resolver.py)</small>

**`LIVE_TTL_SECONDS`** = `300`

**`LKG_TTL_SECONDS`** = `30 * 24 * 60 * 60`


## Functions

### `live_cache_key(platform: str, channel: str) -> str`

### `lkg_cache_key(platform: str, channel: str) -> str`

### `resolve_pointer_release(platform: str, channel: str) -> tuple[dict[str, Any] | None, str, str | None]`

Resolve live cache -> Firestore pointer -> validated LKG.

The caller owns the final legacy GitHub fallback because it is asynchronous.

## Internal functions

### `_fallback_reason(reason: str) -> str`

### `_timestamp_age_seconds(value: Any) -> float | None`

### `_validate_cached_release(value: Any, platform: str, channel: str) -> dict[str, Any] | None`

### `_record_success(platform: str, channel: str, source: str, release: dict[str, Any]) -> None`
