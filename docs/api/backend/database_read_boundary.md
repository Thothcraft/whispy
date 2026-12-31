# `database.read_boundary`

<small>`database/read_boundary.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/read_boundary.py)</small>

Shared Firestore snapshot-to-model read boundary.

Malformed or legacy Firestore documents are untrusted input. Presentation
readers can use the fail-open entry points below to preserve the rest of a
response, while idempotency and canonical-state readers use the strict entry
point so corruption cannot create a duplicate side effect.

**`T`** = `TypeVar('T', covariant=True)`


## class `MalformedDocError(RuntimeError)`

A strict Firestore reader encountered a structurally invalid document.

### `__init__(self, *, document_path: str, error_types: tuple[str, ...], error_fields: tuple[str, ...])`

## Functions

### `record_fallback(**kwargs: Any) -> None`

Import telemetry only when a fail-open reader actually drops a document.

Strict-only stores are imported by lightweight router tests that intentionally
stub FastAPI. Their deferred first use preserves that import isolation.

### `parse_payload_strict(model: ModelParser[T], payload: Mapping[str, Any], *, document_path: str) -> T`

Parse a Firestore-derived payload without bypassing the shared boundary.

Transaction helpers sometimes need to validate a candidate mapping after a
snapshot has been read and before it is written back. Keep those mappings on
the same credential-safe error path as direct snapshot reads.

### `parse_snapshot_or_none(model: ModelParser[T], snapshot: Any, *, payload_from_snapshot: SnapshotPayload | None = None, document_id_field: str | None = None) -> T | None`

Parse one presentation snapshot, returning ``None`` for malformed data.

### `parse_snapshots(model: ModelParser[T], snapshots: Iterable[Any], *, payload_from_snapshot: SnapshotPayload | None = None, document_id_field: str | None = None) -> list[T]`

Parse materialized presentation snapshots, dropping malformed entries.

### `iter_parsed_snapshots(model: ModelParser[T], snapshot_iter: Iterable[Any], *, payload_from_snapshot: SnapshotPayload | None = None, document_id_field: str | None = None) -> Iterator[T]`

Lazily parse presentation snapshots, dropping malformed entries.

### `parse_snapshot_strict(model: ModelParser[T], snapshot: Any, *, payload_from_snapshot: SnapshotPayload | None = None, document_id_field: str | None = None) -> T`

Parse a correctness-critical snapshot or raise a typed corruption error.

## Internal functions

### `_snapshot_path(snapshot: Any) -> str`

### `_error_types(error: ValidationError | TypeError) -> tuple[str, ...]`

### `_error_fields(error: ValidationError | TypeError) -> tuple[str, ...]`

Return only structural field paths, never rejected input values.

### `_default_payload(snapshot: Any) -> Mapping[str, Any]`

### `_payload_for(snapshot: Any, *, payload_from_snapshot: SnapshotPayload | None, document_id_field: str | None) -> Mapping[str, Any]`

### `_parse(model: ModelParser[T], payload: Mapping[str, Any]) -> T`

### `_parse_strict(model: ModelParser[T], snapshot: Any, *, payload_from_snapshot: SnapshotPayload | None, document_id_field: str | None) -> T`

### `_record_drop() -> None`
