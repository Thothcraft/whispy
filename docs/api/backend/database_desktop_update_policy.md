# `database.desktop_update_policy`

<small>`database/desktop_update_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/desktop_update_policy.py)</small>

**`DEFAULT_DESKTOP_DOWNLOAD_URL`** = `'https://api.omi.me/v2/desktop/download/latest?channel=stable'`

**`VALID_DESKTOP_UPDATE_SEVERITIES`** = `{'none', 'banner', 'required'}`


## Functions

### `default_desktop_update_policy() -> dict[str, Any]`

### `get_desktop_update_policy(current_build: Optional[int], platform: str = 'macos', *, firestore_client: Any = None) -> dict[str, Any]`

## Internal functions

### `_as_int(value: Any) -> Optional[int]`

### `_as_bool(value: Any, default: bool = False) -> bool`

### `_as_string(value: Any) -> Optional[str]`

### `_as_string_list(value: Any) -> list[str]`

### `_as_download_url(value: Any) -> Optional[str]`

### `_normalize_policy(data: dict[str, Any]) -> dict[str, Any]`

### `_applies_to_platform(policy: dict[str, Any], platform: str) -> bool`
