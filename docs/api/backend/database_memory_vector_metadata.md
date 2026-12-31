# `database.memory_vector_metadata`

<small>`database/memory_vector_metadata.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_vector_metadata.py)</small>

Canonical provider identity, vector metadata builders, and parsers (WS-G7).

**`MEMORY_VECTOR_SCHEMA_VERSION`** = `1`

**`CANONICAL_MEMORY_PROVIDER_ID_PREFIX`** = `'memproj'`


## class `ParsedVectorHit`

Decorators: `dataclass(frozen=True)`

- **`hit`** = `Optional[SearchVectorHit]`
- **`decision`** = `SearchDecision`
- **`reason`** = `str`

## class `ParsedMemoryVectorHit`

Decorators: `dataclass(frozen=True)`

- **`hit`** = `Optional[SearchVectorHit]`
- **`decision`** = `SearchDecision`
- **`reason`** = `str`

## Functions

### `canonical_memory_provider_id(uid: str, memory_id: str) -> str`

Return the sole external-provider identity for one user's canonical memory.

### `build_canonical_memory_vector_delete_filter(uid: str, memory_id: Optional[str] = None) -> Dict[str, Any]`

Fence vector cleanup to one user and optional canonical memory.

The filter intentionally does not require the current schema marker:
account/privacy cleanup must also remove legacy and partially migrated rows.

### `build_memory_vector_metadata(item: MemoryItem, *, projection_commit_id: str, vector_updated_at: datetime) -> Dict[str, Any]`

Neutral metadata for universal canonical vectors (``memory_layer``, ``memory_schema_version``).

### `strip_null_metadata_values(metadata: Dict[str, Any]) -> Dict[str, Any]`

Return Pinecone-safe metadata without null values.

### `build_default_memory_vector_filter(uid: str) -> Dict[str, Any]`

### `build_ledger_memory_vector_filter(uid: str, kinds: Collection[str] = LEDGER_SEARCH_KINDS) -> Dict[str, Any]`

Build a provider filter for open, versioned ledger rows only.

### `build_archive_memory_vector_filter(uid: str) -> Dict[str, Any]`

### `parse_memory_search_vector_hit(match: Dict[str, Any]) -> ParsedMemoryVectorHit`

### `parse_search_vector_hit(match: Dict[str, Any]) -> ParsedVectorHit`

## Internal functions

### `_shared_memory_vector_metadata_fields(item: MemoryItem, *, projection_commit_id: str, vector_updated_at: datetime) -> Dict[str, Any]`

### `_active_memory_vector_filter_clauses() -> list[Dict[str, Any]]`

### `_base_memory_vector_filter(uid: str, layer_filter: Dict[str, Any]) -> Dict[str, Any]`

### `_optional_match_id(match: Dict[str, Any]) -> Optional[str]`

### `_required_str(metadata: Dict[str, Any], key: str) -> str`

### `_optional_str(metadata: Dict[str, Any], key: str) -> Optional[str]`

### `_optional_int(metadata: Dict[str, Any], key: str) -> Optional[int]`

### `_parse_timestamp(value: str) -> datetime`
