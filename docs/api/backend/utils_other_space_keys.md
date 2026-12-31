# `utils.other.space_keys`

<small>`utils/other/space_keys.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/space_keys.py)</small>

Per-space envelope keys. No clients, credentials or IO are initialized on import.

Wrapped keys live at space_keys/{space_id}, outside the user subtree. Account
wipe must destroy the wrapped keys LAST, retaining the deletion tombstone (C4). A fresh document read precedes cache
use so another worker's destroy cannot leave a cached key usable for a day.

## class `SpaceKeyDestroyed(Exception)`

The space or requested key version no longer exists or is disabled.

## class `SpaceKeyUnavailable(Exception)`

The key service is unavailable; retry without degrading encryption.

## class `SpaceKeyVersion`

Decorators: `dataclass(frozen=True)`

- **`version`** = `int`
- **`wrapped_b64`** = `str`
- **`wrapped_at`** = `str`
- **`state`** = `str`

## class `SpaceKey`

Decorators: `dataclass(frozen=True)`

- **`space_id`** = `str`
- **`versions`** = `tuple[SpaceKeyVersion, ...]`
- **`active_version`** = `int`
- **`kms_key`** = `str`

## class `FakeKMS`

Offline AES-GCM wrapper with an unmistakable, authenticated fake marker.

- **`PREFIX`** = `b'FAKEKMS1'`

### `encrypt(self, *, request)`

### `decrypt(self, *, request)`

**Internal methods**

### `_key(self) -> bytes`

## class `_KMSResult` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`plaintext`** = `bytes`
- **`ciphertext`** = `bytes`

## Functions

### `space_key_firestore_client(firestore_client = None)`

### `get_space_keys(space_id: str, *, firestore_client = None) -> SpaceKey | None`

### `get_or_create_space_key(space_id: str, *, firestore_client = None) -> SpaceKey`

### `rotate_space_key(space_id: str, *, firestore_client = None) -> SpaceKey`

### `unwrap_space_dek(space_id: str, version: int, *, firestore_client = None) -> bytes`

### `active_space_dek(space_id: str) -> tuple[SpaceKey, bytes]`

One fresh key authority read for a put; the caller rechecks after upload.

### `destroy_space_keys(space_id: str, *, firestore_client = None) -> int`

### `clear_space_key_cache() -> None`

## Internal functions

### `_kms()`

### `_space_id(space_id: str) -> str`

### `_key_errors()`

`@contextmanager`

### `_destroyed_tombstone(data: dict, space_id: str) -> bool`

### `_decode(data: dict, space_id: str) -> SpaceKey`

### `_wrapped_version(version: int) -> dict`

### `_key_cache() -> TTLCache`

### `_unwrap_keys(client, keys: SpaceKey, version: int) -> bytes`

### `_evict_space(space_id: str) -> None`
