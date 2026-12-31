# `utils.memory.canonical_graph`

<small>`utils/memory/canonical_graph.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/canonical_graph.py)</small>

Bounded, revision-fenced reads for the canonical memory knowledge graph.

**`DEFAULT_CANONICAL_GRAPH_PAGE_LIMIT`** = `200`

**`MAX_CANONICAL_GRAPH_PAGE_LIMIT`** = `500`

**`CANONICAL_GRAPH_CURSOR_SOURCE`** = `'canonical_memory_graph'`

**`CANONICAL_GRAPH_CURSOR_READ_MODE`** = `'canonical_graph'`

**`CANONICAL_GRAPH_CURSOR_FILTER`** = `'canonical_graph_v2:updated_at_desc:memory_id_desc'`

**`CANONICAL_GRAPH_CURSOR_TTL_SECONDS`** = `600`

**`KNOWLEDGE_GRAPH_DOCUMENT_ORDER`** = `'__name__'`

**`CANONICAL_GRAPH_REVISION_READ_RETRIES`** = `2`


## class `CanonicalGraphCursorError(ValueError)`

Raised when a canonical graph cursor is invalid, stale, or unavailable.

### `__init__(self, reason: str)`

## class `CanonicalGraphReadUnavailable(RuntimeError)`

Raised when the canonical graph cannot establish its trusted read fence.

## class `CanonicalKnowledgeGraphPage`

Decorators: `dataclass(frozen=True)`

- **`nodes`** = `List[Dict[str, Any]]`
- **`edges`** = `List[Dict[str, Any]]`
- **`has_more`** = `bool`
- **`next_cursor`** = `Optional[str]`
- **`catalog_nodes`** = `List[Dict[str, Any]]`

## class `_CanonicalGraphCursorBoundary` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`item`** = `Dict[str, Any]`
- **`updated_at`** = `datetime`
- **`memory_id`** = `str`

## class `_CanonicalGraphRevision` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`account_generation`** = `int`
- **`commit_sequence`** = `int`
- **`head_commit_id`** = `str`

## class `CanonicalGraphState(str, Enum)`

Tri-state answer to "is canonical graph state established for this account?".

``UNESTABLISHED`` is a positive answer: the state-head document is genuinely
absent, so no derived state exists. ``INDETERMINATE`` means the question was
not answered — a timed-out read, a corrupt head, a schema the reader does not
understand. A caller deciding whether derived state exists must never
collapse ``INDETERMINATE`` into ``UNESTABLISHED``: on a destructive path that
turns a transient Firestore blip into permanent data loss.

- **`ESTABLISHED`** = `'established'`
- **`UNESTABLISHED`** = `'unestablished'`
- **`INDETERMINATE`** = `'indeterminate'`

## Functions

### `probe_canonical_graph_state(uid: str, *, db_client: Any = None) -> CanonicalGraphState`

One-document probe of the canonical revision fence.

``users/{uid}/memory_state/head`` is the fence every canonical graph read is
built on, and only the canonical apply transaction writes it. Its existence
— not whether a materialized page happens to carry assertions — is the
"canonical state is established" signal, so this reads the head directly
instead of paging the atlas. That also keeps the probe independent of
``MEMORY_V3_CURSOR_SECRET`` and of the atlas composite index.

### `get_canonical_knowledge_graph(uid: str, *, db_client: Any = None, limit: int = DEFAULT_CANONICAL_GRAPH_PAGE_LIMIT, cursor: Optional[str] = None) -> CanonicalKnowledgeGraphPage`

Return one bounded, revision-fenced page of the canonical memory graph.

## Internal functions

### `_typed_doc(doc: Any) -> Dict[str, Any]`

### `_enum_value(value: Any) -> Any`

### `_firestore_client(db_client: Any = None) -> Any`

### `_revision_from_trusted(trusted: V3TrustedAccountGenerationResult) -> Optional[_CanonicalGraphRevision]`

Build the revision fence from a trusted head read, or ``None`` if malformed.

### `_read_canonical_graph_revision(uid: str, *, db_client: Any) -> _CanonicalGraphRevision`

### `_canonical_graph_cursor_secret() -> bytes`

### `_canonical_graph_cursor_ttl_seconds() -> int`

### `_canonical_graph_cursor_context(uid: str, revision: _CanonicalGraphRevision, *, now_epoch_seconds: Optional[int] = None) -> V3CursorContext`

### `_canonical_graph_cursor_time(value: datetime) -> int`

### `_canonical_graph_time_from_cursor(value: Any) -> datetime`

### `_canonical_graph_decode_cursor(cursor: str, *, uid: str, revision: _CanonicalGraphRevision, secret: bytes) -> Tuple[datetime, str]`

### `_canonical_graph_encode_cursor(*, uid: str, revision: _CanonicalGraphRevision, updated_at: datetime, memory_id: str, secret: bytes) -> str`

### `_canonical_graph_item_order_key(item: Dict[str, Any]) -> Optional[Tuple[datetime, str]]`

### `_canonical_graph_query_item_is_eligible(uid: str, item: Dict[str, Any], *, account_generation: int) -> bool`

### `_canonical_graph_snapshot_item(uid: str, snapshot: Any, *, account_generation: int) -> Optional[Dict[str, Any]]`

### `_canonical_graph_cursor_boundary_from_snapshot(snapshot: Any) -> _CanonicalGraphCursorBoundary`

### `_build_canonical_graph_items_query(client: Any, uid: str, revision: _CanonicalGraphRevision, *, cursor_boundary: Optional[Tuple[datetime, str]])`

### `_canonical_memory_catalog_node(item: Dict[str, Any]) -> Optional[Dict[str, Any]]`

Represent every durable canonical memory without inventing a relationship.

The catalog is the one-to-one memory browser. Assertion-backed entities and
relationships remain exclusively in the fenced graph records below, so the
atlas never needs to infer a relationship merely to show a memory.

### `_read_canonical_graph_page_once(uid: str, *, db_client: Any, limit: int, cursor: Optional[str]) -> CanonicalKnowledgeGraphPage`
