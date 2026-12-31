# `utils.other.audio_packs`

<small>`utils/other/audio_packs.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/audio_packs.py)</small>

Forward-only canonical capture archive. No legacy prefix is ever scanned.

GCS generations are the compare-and-swap authority. Callers serialize pack and
conversation rewrite with the account destructive-operation gate. Account wipes
already own that gate and sweep all three owner prefixes, including torn writes.

**`RELEASE`** = `'20261015-v1'`

**`SOURCE_PREFIX`** = `f'canonical-capture-{RELEASE}/'`

**`PACK_PREFIX`** = `f'canonical-packs-{RELEASE}/'`

**`INDEX_PREFIX`** = `f'canonical-pack-index-{RELEASE}/'`

**`TARGET_BYTES`** = `256 * 1024 * 1024`

**`MAX_CAPTURE_BYTES`** = `32 * 1024 * 1024`


## class `CaptureDeleted(ValueError)`

## Functions

### `owner_prefix(prefix: str, uid: str) -> str`

### `verify_pack(data: bytes, manifest: dict[str, Any]) -> None`

### `delete_conversation(bucket: Any, uid: str, conversation_id: str) -> None`

Caller holds account operation gate. Rewrites only affected new packs.

An indivisible capture touching the requested range is erased in full.
CAS rewrite at the same key avoids orphaning a replacement after a crash.
Canonical buckets must have versioning and soft deletion disabled.

### `control_path(uid: str, kind: str, conversation_id: str) -> str`

### `conversation_chain(bucket: Any, uid: str, conversation_id: str) -> list[str]`

### `assert_capture_allowed(bucket: Any, uid: str, ranges: list[dict[str, Any]]) -> None`

### `link_conversations(bucket: Any, uid: str, sources: list[str], target: str) -> None`

Caller holds the account operation gate. Preserve bytes through manual merges.

### `pcm_capture_ranges(chunks: list[dict[str, Any]], conversation_id: str, sample_rate: int | None) -> list[dict[str, Any]]`

## Internal functions

### `_json(value: Any) -> bytes`

### `_sha(data: bytes) -> str`

### `_read(bucket: Any, entry: dict[str, Any]) -> bytes`

### `_tar(entries: list[dict[str, Any]], payloads: list[bytes]) -> bytes`

### `_delete_sources(bucket: Any, manifest: dict[str, Any]) -> None`

### `_finish(bucket: Any, index: Any, manifest: dict[str, Any]) -> None`

### `_validate_owner(manifest: dict[str, Any], uid: str) -> None`

### `_finish_rewrite(bucket: Any, index: Any, manifest: dict[str, Any], data: bytes | None = None) -> None`

### `_retarget_ranges(bucket: Any, uid: str, ranges: list[dict[str, Any]]) -> list[dict[str, Any]]`
