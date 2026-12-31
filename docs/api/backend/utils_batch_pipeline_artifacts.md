# `utils.batch_pipeline.artifacts`

<small>`utils/batch_pipeline/artifacts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/artifacts.py)</small>

Generation-pinned, owner-bound encrypted batch artifacts. No import-time IO.

Both standard and enhanced users get application encryption for temporary batch
artifacts. E2EE/unknown protection never enters the cloud worker. The required
policy callback checks current consent/deletion/migration and privacy generation;
callers must not substitute cached profile data for that transactional check.

**`AUDIO_LIMIT`** = `7200 * 32000 + 4096`

**`RESULT_LIMIT`** = `8 * 1024 * 1024`

**`MAGIC`** = `b'OMIBP1'`

**`UPLOAD_RETRY`** = `DEFAULT_RETRY.with_deadline(UPLOAD_RETRY_SECONDS)`


## class `ProtectionContext`

Decorators: `dataclass(frozen=True)`

- **`level`** = `str`
- **`generation`** = `int`

### `__post_init__(self) -> None`

## class `ArtifactStore`

### `__init__(self, client: Any, *, bucket: str, namespace: str, authorize: Callable[[WorkItem], ProtectionContext], key_for_owner: Callable[[str], bytes], register_artifact: Callable[[WorkItem, str, str, ProtectionContext], None], shadow_result: Callable | None = None, authorize_read: Callable | None = None) -> None`

### `owner_prefix(self, owner_id: str) -> str`

### `missing_audio_evidence(self, item: WorkItem, *, now: float) -> dict | None`

Metadata GET only, pinned to the admitted immutable generation.

Permission/timeouts/generation mismatch propagate as unknown. Never
downloads, decrypts, lists, deletes, or registers an object.

### `persist_voice_evidence(self, item: WorkItem, payload: dict) -> str`

### `verify_voice_retention(self) -> None`

Metadata-only check, before extraction and again before upload.

### `discard_voice_evidence(self, item: WorkItem, uri: str) -> None`

### `load_voice_evidence(self, item: WorkItem, uri: str, *, expires_at: float) -> dict`

### `stage_audio(self, item: WorkItem, wav: bytes) -> str`

Admission calls this before enqueue; audio AAD excludes its own URI.

### `stage_record_plan(self, item: WorkItem, plan: dict) -> str`

Small encrypted continuation, attached to the record coordinator.

Uses the normal owner/privacy-fenced staging outbox. It contains only
immutable source slices and is never sent to a compute worker.

### `load_record_plan(self, item: WorkItem, uri: str) -> dict`

### `fetch_audio(self, item: WorkItem, *, read_budget = None, confirm_retained_digest = False) -> bytes`

### `persist_result(self, item: WorkItem, payload: dict[str, Any]) -> str`

### `persist_recovery_result(self, item: WorkItem, payload: dict[str, Any], token: str) -> str`

### `find_recovery_result(self, item: WorkItem, token: str) -> str | None`

### `load_result(self, item: WorkItem, uri: str, *, read_budget = None) -> dict[str, Any]`

**Internal methods**

### `_aad(self, item: WorkItem, kind: str, context: ProtectionContext) -> bytes`

### `_authorize(self, item: WorkItem, read_budget = None)`

### `_unchanged(self, item: WorkItem, context: ProtectionContext, *, read_budget = None) -> None`

### `_seal(self, item: WorkItem, kind: str, context: ProtectionContext, body: bytes) -> bytes`

### `_write(self, item: WorkItem, kind: str, body: bytes, limit: int, *, result_key: str | None = None) -> str`

### `_reference(self, item: WorkItem, uri: str, kind: str) -> tuple[str, int]`

### `_read(self, item: WorkItem, uri: str, kind: str, limit: int, *, read_budget = None) -> bytes`
