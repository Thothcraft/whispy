# `database.desktop_update_channels`

<small>`database/desktop_update_channels.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/desktop_update_channels.py)</small>

**`CHANNELS_COLLECTION`** = `'desktop_update_channels'`

**`MANIFESTS_COLLECTION`** = `'desktop_release_manifests'`

**`VALID_CHANNELS`** = `frozenset({'stable', 'beta'})`

**`BETA_ADMISSION_COLLECTION`** = `'desktop_beta_admission'`

**`BETA_ADMISSION_DOCUMENT`** = `'control'`

**`_BETA_TAG_RE`** = `re.compile('^v(?P<version>[0-9]+\\.[0-9]+(?:\\.[0-9]+)?)\\+(?P<build>[1-9][0-9]*)-macos$')`

**`_BETA_ADMISSION_FIELDS`** = `frozenset({'schema_version', 'promotion_enabled', 'latest_reserved_tag', 'latest_reserved_build_number', 'control_genera`

**`_RELEASE_SHA_RE`** = `re.compile('^[0-9a-f]{40}$')`

**`_SERVING_BACKENDS_REQUIRED`** = `frozenset({'desktop_backend', 'api_backend', 'captured_at'})`

**`_DESKTOP_BACKEND_SERVING_REQUIRED`** = `frozenset({'health_url'})`

**`_DESKTOP_BACKEND_SERVING_ALLOWED`** = `frozenset({'release_sha', 'release_channel', 'chat_contract_version', 'health_url'})`

**`_API_BACKEND_SERVING_REQUIRED`** = `frozenset({'health_url'})`

**`_API_BACKEND_SERVING_ALLOWED`** = `frozenset({'release_sha', 'health_url'})`


## Functions

### `normalize_serving_backends(value: object) -> dict[str, Any]`

Canonicalize pointer provenance. Unknown keys fail closed; missing SHAs stay null.

### `reserve_beta_candidate(tag: str, *, firestore_client: Any = None) -> dict[str, Any]`

Reserve one higher immutable candidate without enabling its promotion.

### `set_beta_admission_enabled(enabled: bool, *, firestore_client: Any = None) -> dict[str, Any]`

### `capture_beta_admission(tag: str, *, firestore_client: Any = None) -> dict[str, Any]`

Capture the server-owned generation before untrusted, expensive GitHub reads.

### `normalize_release_manifest(data: dict[str, Any]) -> dict[str, Any]`

Use the one v1 executable contract for every persisted manifest.

### `register_release_manifest(data: dict[str, Any], *, firestore_client: Any = None) -> dict[str, Any]`

Create an immutable release manifest, allowing exact idempotent retries.

### `promote_channel(platform: str, channel: str, release_id: str, *, expected_generation: int | None = None, expected_current_release_id: str | None = None, operation: str = 'promote', serving_backends: dict[str, Any] | None = None, firestore_client: Any = None) -> dict[str, Any]`

Advance or explicitly repoint a channel pointer to a qualified manifest.

### `admit_qualified_beta_manifest(data: dict[str, Any], *, control_generation: int, firestore_client: Any = None) -> dict[str, Any]`

Commit the narrow server-owned Beta transaction after admission succeeds.

### `get_channel_release(platform: str, channel: str, *, firestore_client: Any = None) -> dict[str, Any] | None`

Resolve one explicit channel pointer to its immutable manifest.

### `get_release_manifest(release_id: str, *, firestore_client: Any = None) -> dict[str, Any] | None`

Read one retained immutable manifest without consulting release metadata.

## Internal functions

### `_generation(value: object) -> int`

### `_canonical_beta_tag(tag: object) -> tuple[str, tuple[int, int, int], int]`

### `_timestamp(value: object) -> datetime`

### `_utc_rfc3339(value: object) -> str`

### `_optional_release_sha(value: object) -> str | None`

### `_optional_text(value: object, field: str) -> str | None`

### `_required_text(value: object, field: str) -> str`

### `_validate_serving_object(value: object, *, required: frozenset[str], allowed: frozenset[str], label: str) -> dict[str, Any]`

### `_validate_beta_admission_control(data: object) -> dict[str, Any]`

Decode the sole Beta admission document exactly; unknown schemas fail closed.

### `_beta_admission_ref(client: Any) -> Any`

### `_control_now() -> datetime`

### `_reserve_beta_candidate_transaction(transaction: Any, control_ref: Any, tag: str) -> dict[str, Any]`

`@transactional`

### `_set_beta_admission_enabled_transaction(transaction: Any, control_ref: Any, enabled: bool) -> dict[str, Any]`

`@transactional`

### `_build_pointer(current: dict[str, Any], manifest: dict[str, Any], *, transition: str, platform: str, channel: str, release_id: str, expected_generation: int | None, expected_current_release_id: str | None = None, updated_at: datetime | None = None, serving_backends: dict[str, Any] | None = None) -> dict[str, Any]`

Build the next channel pointer under the named transition policy.

This is the only place a channel pointer is constructed. A repoint is an
explicit compare-and-swap to an existing qualified manifest.

### `_promote_channel_transaction(transaction: Any, pointer_ref: Any, manifest_ref: Any, *, transition: str, platform: str, channel: str, release_id: str, expected_generation: int | None, expected_current_release_id: str | None = None, serving_backends: dict[str, Any] | None = None) -> dict[str, Any]`

`@transactional`

### `_admit_qualified_beta_transaction(transaction: Any, control_ref: Any, pointer_ref: Any, manifest_ref: Any, manifest: dict[str, Any], control_generation: int) -> dict[str, Any]`

`@transactional`

Atomically retain one canonical manifest and advance only macOS Beta.
