# `database.memory_imports`

<small>`database/memory_imports.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_imports.py)</small>

**`MEMORY_IMPORT_BODY_STORAGE_MODE_ENV`** = `'MEMORY_IMPORT_BODY_STORAGE_MODE'`


## class `MemoryImportIngestResult`

Decorators: `dataclass(frozen=True)`

- **`response`** = `MemoryImportBatchResponse`

## Functions

### `ingest_memory_import_batch(uid: str, request: MemoryImportBatchRequest, *, db_client: Any, now: Optional[datetime] = None) -> MemoryImportIngestResult`

Persist import artifacts only; never create product memories or indexes.

## Internal functions

### `_firestore_increment(value: int) -> Any`

### `_normalized_source_type(source_type: str) -> str`

### `_stable_content_hash(item: MemoryImportBatchItem) -> str`

### `_body_storage_mode() -> str`

### `_safe_client_document_id(uid: str, value: str) -> str`

### `_artifact_id(uid: str, source_type: str, source_account_hash: Optional[str], item: MemoryImportBatchItem) -> str`

### `_run_id(uid: str, request: MemoryImportBatchRequest) -> str`
