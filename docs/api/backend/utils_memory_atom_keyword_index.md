# `utils.memory.atom_keyword_index`

<small>`utils/memory/atom_keyword_index.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/atom_keyword_index.py)</small>

Typesense keyword index for universal long-term memory atoms (WS-M).

Indexing and search run only for ``layer=long_term``, ``status=active``,
``processing_state=processed`` items.
Users on ``e2ee`` data protection are skipped (same posture as conversation Typesense).

**`ATOM_KEYWORD_COLLECTION_ENV`** = `'MEMORY_TYPESENSE_COLLECTION'`

**`MEMORIES_COLLECTION`** = `'canonical_memory_atoms'`

**`TYPESENSE_PROJECTION_READINESS_REQUIRED_ENV`** = `'MEMORY_TYPESENSE_READINESS_REQUIRED'`

**`TYPESENSE_PROJECTION_READINESS_COLLECTION_ENV`** = `'MEMORY_TYPESENSE_READINESS_COLLECTION'`

**`TYPESENSE_PROJECTION_READINESS_SOURCE_SHA_ENV`** = `'MEMORY_TYPESENSE_READINESS_SOURCE_SHA'`

**`TYPESENSE_PROJECTION_READINESS_COLLECTION`** = `'memory_typesense_readiness'`

**`TYPESENSE_PROJECTION_READINESS_DOCUMENT_ID`** = `'memory_projection_readiness'`

**`TYPESENSE_PROJECTION_READINESS_SCHEMA_VERSION`** = `'omi.memory.typesense.readiness.v1'`

**`_DEFAULT_CATEGORY`** = `'interesting'`

**`_REQUIRED_SCHEMA_FIELDS`** = `{'memory_id', 'userId', 'content', 'category', 'layer', 'status', 'schema_version', 'entity_terms', 'predicate', 'create`

**`_LEDGER_FIELD_DEFINITIONS`** = `{'ledger_index_version': {'name': 'ledger_index_version', 'type': 'int32', 'facet': True, 'optional': True}, 'ledger_sch`

**`_LEDGER_SCHEMA_FIELDS`** = `set(_LEDGER_FIELD_DEFINITIONS)`


## class `AtomKeywordRebuildReport`

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`skipped_reason`** = `Optional[str]`
- **`failure_reason`** = `Optional[str]`
- **`indexed_count`** = `int`
- **`expected_count`** = `int`
- **`verified`** = `bool`

## class `TypesenseProjectionNotReady(RuntimeError)`

The explicitly gated QA Typesense projection has no trusted readiness epoch.

## Functions

### `memories_collection_name() -> str`

### `require_typesense_projection_ready(uid: str) -> None`

Require a live projection readiness epoch before current-ledger search.

The QA Typesense service uses an ephemeral data directory.  A restarted
instance can be healthy while its collection is empty, so the backend
consumes a marker written after a complete Firestore rebuild and producer
proof, immediately before the real consumer proof that exercises this
gate.  A successful qualification still requires the final consumer
receipt; a process death in that short interval can leave a rebuild-ready
marker without a qualified receipt, so operators must keep QA execution
idle while running the proof and retry after an interrupted run.  The
marker lives in Typesense itself; therefore
a fresh instance fails closed until the rehydration proof writes a new
epoch.  Normal services leave the gate unset and retain existing behavior.

### `is_indexable_long_term_atom(item: MemoryItem) -> bool`

Return True when the atom belongs in the durable keyword index.

### `user_allows_atom_keyword_index(uid: str, *, db_client: Any = None) -> bool`

Return whether the universal account may use the keyword projection.

Indexing remains opt-out for E2EE accounts, matching the conversation
Typesense policy.  There is no UID entitlement/cohort branch.

### `build_atom_keyword_document(item: MemoryItem) -> Dict[str, Any]`

Build a Typesense document for one indexable long-term atom.

### `merge_memory_search_ids(keyword_ids: List[str], vector_ids: List[str]) -> List[str]`

Merge keyword and vector memory ids, keyword hits first, deduplicated.

### `ensure_memories_collection() -> None`

Create the canonical atom Typesense collection when missing (idempotent).

### `ensure_ledger_keyword_schema() -> None`

Adopt the ledger index fields on a pre-ledger collection; fail closed otherwise.

``ensure_memories_collection`` includes the ledger fields only when it
creates the collection, so a collection created before those fields
existed could never pass this check: every ledger keyword search failed
closed, permanently (observed hourly in dev since 2026-08-30). The fields
are all optional and additive, so adopting them is a bounded idempotent
alter. A concurrent adopter can win the race; the post-alter re-read is
the authority, and a collection still missing fields after the attempt
keeps failing closed.

### `upsert_atom_keyword_doc(item: MemoryItem, *, db_client: Any = None) -> bool`

Upsert one long-term atom when indexable; no-op otherwise.

### `delete_atom_keyword_doc(uid: str, memory_id: str, *, db_client: Any = None) -> bool`

Remove one keyword doc and report whether the desired absence was confirmed.

### `purge_user_atom_keyword_index(uid: str, *, db_client: Any = None, force: bool = False, raise_on_failure: bool = False) -> int`

Delete all keyword docs for a canonical user. Returns deleted count when available.

### `sync_atom_keyword_index_for_item(item: MemoryItem, *, db_client: Any = None) -> bool`

Index or purge one atom based on its current authoritative state.

### `keyword_search_memory_ids(uid: str, query: str, *, limit: int = 5, start_date: Optional[int] = None, end_date: Optional[int] = None, db_client: Any = None) -> List[str]`

Typesense keyword search returning memory ids for hybrid retrieval.

Fail-open: any search error returns [] so callers can fall back to vector-only results.

### `keyword_search_ledger_memory_ids(uid: str, query: str, *, kinds: Collection[str] = LEDGER_SEARCH_KINDS, limit: int = 5, db_client: Any = None) -> List[str]`

Search only open ledger rows through the versioned keyword projection.

Older generic atom collections may not have the ledger fields.  Returning
no keyword candidates in that state is intentional: an unlabelled
provider document must never be promoted to canonical ledger evidence.

### `rebuild_atom_keyword_index(uid: str, *, db_client: Any = None) -> AtomKeywordRebuildReport`

Rebuild the keyword index for one user from the canonical store (idempotent).

### `typesense_configured() -> bool`

Return True when Typesense env vars are present.

## Internal functions

### `_payload_or_empty(value: object) -> Payload`

### `_payload_list(value: object) -> List[Payload]`

### `_typesense_filter_literal(value: str) -> str`

### `_provider_identity_delete_filter(uid: str, memory_id: str) -> str`

### `_typesense_client() -> Any`

### `_typesense_projection_readiness_required() -> bool`

### `_created_at_epoch(item: MemoryItem) -> int`

### `_entity_terms_for_item(item: MemoryItem) -> str`

Flatten any structured hints on the item into searchable tokens.

### `_predicate_for_item(item: MemoryItem) -> str`

### `_schema_field_names(schema: Payload) -> set[str]`
