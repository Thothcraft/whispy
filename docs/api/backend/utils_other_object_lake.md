# `utils.other.object_lake`

<small>`utils/other/object_lake.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/object_lake.py)</small>

Create-only, envelope-encrypted space content. Transcript codec storage.

All operations are synchronous; C2 owns executor dispatch, privacy fences and
pointer admission at the codec seam. Reads never return ciphertext on failure.

**`MAX_PLAINTEXT_BYTES`** = `{'transcript': 32 * 1024 * 1024}`

**`_MAX_SINGLE_REQUEST_BYTES`** = `8 * 1024 * 1024`

**`DATA_CLASSES`** = `tuple(MAX_PLAINTEXT_BYTES)`

**`_HEADER`** = `struct.Struct('>4sBI12s')`

**`_HEADER_V2`** = `struct.Struct('>4sBI12s40s')`

**`_PREFIX`** = `struct.Struct('>4sB')`

**`_FINALIZED_SESSION_STATUSES`** = `frozenset({200, 201})`

**`_TERMINAL_SESSION_STATUSES`** = `_FINALIZED_SESSION_STATUSES | {404, 410, 412, 499}`


## class `ObjectLakeError(Exception)`

Base error for lake IO and envelope validation.

## class `ObjectLakeNotConfigured(ObjectLakeError)`

No bucket configured or write admission is closed.

## class `LakeWriteFenced(ObjectLakeError)`

Durable owner deletion forbids a new lake write.

## class `LakeObjectAbsent(ObjectLakeError)`

The blob no longer exists (deleted).

## class `LakeFetchError(ObjectLakeError)`

Storage operation failed; the pointer must remain unresolved.

## class `LakePurgeIncomplete(LakeFetchError)`

Verified absence failed; retain documents and retry deletion.

## class `LakeWriteDeadlineExceeded(LakeFetchError)`

An expired put cannot publish a pointer; its intent remains discoverable.

## class `LakeObjectCorrupt(ObjectLakeError)`

Envelope, authentication or plaintext digest verification failed.

## class `LakeObjectConflict(ObjectLakeError)`

A create-only name already has incompatible metadata.

## class `ConsentStamp`

Decorators: `dataclass(frozen=True)`

- **`consent`** = `str`
- **`policy_version`** = `str`
- **`consented_at`** = `str`

### `__post_init__(self)`

## class `LakeObjectRef`

Decorators: `dataclass(frozen=True)`

- **`bucket`** = `str`
- **`key`** = `str`
- **`sha256`** = `str`
- **`bytes`** = `int`
- **`data_class`** = `str`
- **`dek_version`** = `int`

### `to_pointer_dict(self) -> dict`

### `from_pointer_dict(cls, pointer: dict) -> LakeObjectRef`

`@classmethod`

## class `_UploadSession` *(internal)*

Only transport seam for sensitive resumable capabilities; never expose errors/URLs.

### `create(blob: Any, payload: bytes, content_type: str, deadline: float) -> str`

`@staticmethod`

### `put_all(cls, client: Any, session: str, payload: bytes, deadline: float, *, blob: Any = None) -> None`

`@classmethod`

### `cancel(cls, client: Any, session: str) -> None`

`@classmethod`

### `status(cls, client: Any, session: str, size: int) -> int`

`@classmethod`

**Internal methods**

### `_request(client: Any, session: str, method: str, *, data = b'', headers = None, timeout: tuple[float, float] = (5, 5), blob: Any = None) -> int`

`@staticmethod`

## Functions

### `put_space_object(space_id: str, data_class: str, entity_id: str, plaintext: bytes, *, consent: ConsentStamp | None = None, content_type: str = 'application/octet-stream') -> LakeObjectRef`

### `assert_space_uploads_quiescent(space_id: str, *, firestore_client = None) -> None`

Cancel every pending upload and prove terminal status before final purge.

### `delete_entity_upload_candidates(space_id: str, entity_id: str, *, firestore_client = None) -> int`

Fence sessions, delete recorded objects, then compare-and-erase discovery.

### `get_space_object(ref: LakeObjectRef) -> bytes`

### `delete_space_object(ref: LakeObjectRef) -> bool`

### `delete_space_prefix(space_id: str, *, data_class = None, entity_id = None) -> int`

### `delete_space_entity(space_id: str, entity_id: str) -> int`

### `delete_space_upload_candidates(space_id: str, *, firestore_client = None) -> int`

Erase user-derived intents after the fenced owner prefix is verified absent.

Key-range discovery also covers abandoned intents with no object or pointer.
No bucket filter: a config change must not strand the owner's old intents.
The release pin matches delete_space_prefix; widen both on a release bump.

### `verify_space_object(ref: LakeObjectRef, *, deep: bool = False) -> bool`

## Internal functions

### `_segment(value: object) -> str`

### `_class(data_class: str) -> str`

### `_parse_ref(ref: LakeObjectRef) -> tuple[str, str, str, str, str]`

### `_lake_bucket()`

### `_bucket_for(ref: LakeObjectRef)`

### `_replay_object(blob, stamp, digest, data_class, deadline)`

### `_upload_candidate(bucket: str, key: str, session: str, size: int, client)`

`@contextmanager`

### `_record_upload_candidate(bucket: str, key: str, session: str | None, size: int) -> str`

Commit discovery before put, serialized against durable deletion fences.

Intents survive successful commits and ambiguous uploads for C3's janitor.
A fence read in this transaction prevents a crashed, delayed writer from
recreating an owner-derived intent after account wipe's final scan.

### `_settle_upload_candidate(bucket: str, key: str, attempt: str, *, delete_if_fenced: bool = False) -> bool`

Settle only this request; a concurrent upload of the same key stays live.

Returns True when a deletion fence purged the object during settlement.

### `_space_candidate_key_range(space_id: str) -> tuple[str, str]`

### `_candidate_pending(row: dict) -> dict`

### `_fence_upload_attempt(attempt: dict, client: Any = None) -> None`

### `_fence_candidate_attempts(row: dict) -> None`

### `_delete_candidate_object(row: dict) -> None`

Purge the recorded binding even after bucket config changes or is removed.

### `_assert_owner_write_allowed(space_id, entity_id, *, firestore_client = None, transaction = None)`

### `_remaining_put_seconds(deadline)`

### `_check_put_authority(space_id, entity_id, blob, *, created, deadline, attempt)`

### `_purge_prefix(prefix: str) -> int`
