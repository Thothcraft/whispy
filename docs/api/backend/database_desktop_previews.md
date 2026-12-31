# `database.desktop_previews`

<small>`database/desktop_previews.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/desktop_previews.py)</small>

Immutable registry for externally installable desktop preview builds.

Preview records intentionally do not share the stable/beta manifest or channel
collections. A preview is identified by its safe branch-derived slug and the
exact source commit SHA that produced the immutable artifact.

**`PREVIEW_MANIFESTS_COLLECTION`** = `'desktop_preview_manifests'`

**`PREVIEW_POINTERS_COLLECTION`** = `'desktop_preview_pointers'`

**`PREVIEW_BUCKET_HOST`** = `'storage.googleapis.com'`

**`PREVIEW_BUCKET_NAME`** = `'omi_macos_updates'`

**`PREVIEW_SLUG_RE`** = `re.compile('^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?$')`

**`SHA40_RE`** = `re.compile('^[0-9a-f]{40}$', re.IGNORECASE)`

**`SHA256_RE`** = `re.compile('^[0-9a-f]{64}$', re.IGNORECASE)`

**`BUNDLE_ID_RE`** = `re.compile('^com\\.omi\\.preview\\.[a-z0-9-]{1,63}$')`

**`URL_SCHEME_RE`** = `re.compile('^omi-preview-[a-z0-9-]{1,63}$')`

**`MAX_NOTES_LENGTH`** = `2000`


## Functions

### `preview_identity(slug: str) -> str`

Derive the stable app identity that lets each preview branch coexist.

### `normalize_preview_manifest(data: dict[str, Any]) -> dict[str, Any]`

Validate and narrow a preview's immutable artifact metadata.

### `publish_preview(data: dict[str, Any], *, expected_generation: int | None = None, firestore_client: Any = None) -> dict[str, Any]`

Atomically register an immutable preview and advance only its slug pointer.

### `delist_preview(slug: str, *, expected_generation: int, firestore_client: Any = None) -> dict[str, Any]`

Atomically delist one mutable preview pointer, retaining immutable artifacts.

### `get_preview_manifest(slug: str, source_sha: str, *, firestore_client: Any = None) -> dict[str, Any] | None`

Resolve one immutable preview artifact by its slug and full source SHA.

### `get_current_preview(slug: str, *, firestore_client: Any = None) -> dict[str, Any] | None`

Resolve a slug's current pointer and its immutable preview artifact.

## Internal functions

### `_payload(value: object, message: str) -> dict[str, Any]`

### `_string(value: object, name: str) -> str`

### `_expected_generation(value: object) -> int`

### `_required_string(data: object, key: str, *, max_length: int = 512) -> str`

### `_optional_string(data: object, key: str, *, max_length: int = 512) -> str | None`

### `_slug(value: object) -> str`

### `_source_sha(value: object) -> str`

### `_sha256(value: object) -> str`

### `_timestamp(data: dict[str, Any], key: str) -> str`

### `_https_url(data: dict[str, Any], key: str, *, required: bool) -> str | None`

### `_preview_dmg_url(data: dict[str, Any], *, slug: str, source_sha: str) -> str`

### `_manifest_id(slug: str, source_sha: str) -> str`

### `_generation(value: object) -> int`

### `_build_preview_pointer(current: dict[str, Any], manifest: dict[str, Any], *, expected_generation: int | None, updated_at: datetime | None = None) -> dict[str, Any]`

### `_datetime(value: object) -> datetime`

### `_build_preview_delisting(current: dict[str, Any], *, slug: str, expected_generation: int) -> dict[str, Any]`

Validate a compare-and-delete request for one mutable preview pointer.

### `_publish_preview_transaction(transaction: Any, manifest_ref: Any, pointer_ref: Any, *, manifest: dict[str, Any], expected_generation: int | None) -> dict[str, Any]`

`@transactional`

### `_delist_preview_transaction(transaction: Any, pointer_ref: Any, *, slug: str, expected_generation: int) -> dict[str, Any]`

`@transactional`

### `_get_manifest(slug: str, source_sha: str, *, firestore_client: Any) -> dict[str, Any] | None`
