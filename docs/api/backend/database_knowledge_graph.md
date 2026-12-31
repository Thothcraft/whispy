# `database.knowledge_graph`

<small>`database/knowledge_graph.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/knowledge_graph.py)</small>

**`MAX_KNOWLEDGE_GRAPH_NODES`** = `500`

**`MAX_KNOWLEDGE_GRAPH_EDGES`** = `1000`

**`MAX_KNOWLEDGE_GRAPH_ASSERTIONS`** = `500`

**`MAX_KNOWLEDGE_GRAPH_CITATION_FENCES`** = `500`

**`MEMORY_GRAPH_ASSERTION_BATCH_SIZE`** = `100`

**`KNOWLEDGE_GRAPH_DOCUMENT_ORDER`** = `'__name__'`


## class `KnowledgeNodeDoc(TypedDict)`

- **`id`** = `str`
- **`label`** = `str`
- **`node_type`** = `str`
- **`aliases`** = `List[str]`
- **`aliases_lower`** = `List[str]`
- **`label_lower`** = `str`
- **`memory_ids`** = `List[str]`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`

## class `KnowledgeEdgeDoc(TypedDict)`

- **`id`** = `str`
- **`source_id`** = `str`
- **`target_id`** = `str`
- **`label`** = `str`
- **`relationship`** = `str`
- **`memory_ids`** = `List[str]`
- **`created_at`** = `datetime`

## class `KnowledgeNode`

### `__init__(self, id: str, label: str, node_type: str = 'concept', aliases: Optional[List[str]] = None, memory_ids: Optional[List[str]] = None, created_at: Optional[datetime] = None, updated_at: Optional[datetime] = None) -> None`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(data: Dict[str, Any]) -> 'KnowledgeNode'`

`@staticmethod`

## class `KnowledgeEdge`

### `__init__(self, id: str, source_id: str, target_id: str, label: str, memory_ids: Optional[List[str]] = None, created_at: Optional[datetime] = None) -> None`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(data: Dict[str, Any]) -> 'KnowledgeEdge'`

`@staticmethod`

## Functions

### `delete_memory_graph_assertion(uid: str, memory_id: str, *, db_client: Any = None) -> None`

Delete one derived assertion after its authoritative memory is fenced.

### `get_knowledge_nodes(uid: str, *, db_client: Any = None, limit: int = MAX_KNOWLEDGE_GRAPH_NODES) -> List[Dict[str, Any]]`

### `get_knowledge_node(uid: str, node_id: str, *, db_client: Any = None) -> Optional[Dict[str, Any]]`

### `upsert_knowledge_node(uid: str, node_data: Dict[str, Any], *, db_client: Any = None) -> Dict[str, Any]`

### `find_node_by_label_or_alias(uid: str, label: str, *, db_client: Any = None) -> Optional[Dict[str, Any]]`

### `get_knowledge_edges(uid: str, *, db_client: Any = None, limit: int = MAX_KNOWLEDGE_GRAPH_EDGES) -> List[Dict[str, Any]]`

### `upsert_knowledge_edge(uid: str, edge_data: Dict[str, Any], *, db_client: Any = None) -> Dict[str, Any]`

### `assertion_matches_active_item(uid: str, assertion: MemoryGraphAssertion, item: Dict[str, Any]) -> bool`

### `load_fenced_assertions_for_memory_items(uid: str, memory_ids: Iterable[str], *, account_generation: int, db_client: Any = None) -> List[MemoryGraphAssertion]`

Load assertions fenced to active memory items for explicit memory IDs.

Callers provide memory_ids in the order they want results; only IDs that pass
account_generation and active-item fencing are returned, in that same order.

### `get_active_memory_graph_assertions(uid: str, *, db_client: Any = None) -> List[MemoryGraphAssertion]`

Load only assertions fenced to their current active Long-term memory item.

### `has_stored_memory_graph_assertions(uid: str, *, db_client: Any = None) -> bool`

Return whether any assertion document exists using a one-document probe.

### `merge_knowledge_graph_records(legacy_graph: Dict[str, Any], assertions: Iterable[MemoryGraphAssertion], *, authoritative_memory_ids: Optional[Iterable[str]] = None) -> Dict[str, List[Dict[str, Any]]]`

Merge legacy shared graph projections with authoritative per-memory assertions.

### `get_knowledge_graph(uid: str, *, db_client: Any = None) -> Dict[str, Any]`

Return a bounded graph snapshot for GET /v1/knowledge-graph.

Full-collection streams of nodes+edges previously unbounded-read large accounts
into the 30s GET timeout. Caps keep the response bounded; `truncated` signals
that denser graphs need a follow-up pagination/summarization API.

### `delete_knowledge_graph(uid: str, *, db_client: Any = None) -> None`

### `prune_memory_citations_from_kg(uid: str, memory_ids: List[str], *, db_client: Any = None) -> int`

`@read_origin('task:kg_citation_prune')`

Remove memory_ids from KG nodes/edges; delete entities with no remaining citations.

## Internal functions

### `_firestore_client(db_client: Any = None) -> Any`

### `_typed_doc(doc: Any) -> Dict[str, Any]`

### `_enum_value(value: Any) -> Any`

### `_string_values(value: Any) -> List[str]`

### `_memory_item_matches_account_generation(item: Dict[str, Any], account_generation: int) -> bool`

### `_parse_assertion_snapshot(uid: str, snapshot: Any) -> Optional[MemoryGraphAssertion]`

### `_chunked_get_all(client: Any, refs: List[Any], *, batch_size: int) -> Iterable[Any]`

### `_load_assertions_by_memory_ids(uid: str, memory_ids: List[str], *, db_client: Any) -> Dict[str, MemoryGraphAssertion]`

### `_load_memory_items_by_ids(uid: str, memory_ids: List[str], *, db_client: Any) -> Dict[str, Dict[str, Any]]`

### `_load_active_memory_graph_assertions(uid: str, *, db_client: Any = None, scan_limit: int) -> Tuple[List[MemoryGraphAssertion], bool]`

Load fenced assertions with a required bounded Firestore scan.

### `_authoritative_legacy_citation_ids(uid: str, *, legacy_nodes: Iterable[Dict[str, Any]], legacy_edges: Iterable[Dict[str, Any]], db_client: Any) -> Tuple[set[str], bool]`

Fence legacy citations that already belong to canonical item state.

Projection cleanup is asynchronous. A tombstoned canonical item therefore
has to suppress its old shared-graph citation at read time, before the
retryable prune succeeds. Legacy-only users avoid the citation probes
entirely because they have no canonical apply-control document.

### `_node_terms(node: Dict[str, Any]) -> List[str]`

### `_merge_node(existing: Optional[Dict[str, Any]], incoming: Dict[str, Any]) -> Dict[str, Any]`

### `_edge_key(edge: Dict[str, Any]) -> Optional[Tuple[str, str, str]]`

### `_deterministic_edge_id(source_id: str, target_id: str, label: str) -> str`

### `_merge_edge(existing: Optional[Dict[str, Any]], incoming: Dict[str, Any], *, canonical: bool) -> Dict[str, Any]`

### `_citation_nodes(nodes_ref: Any, memory_ids: List[str]) -> List[Any]`

Use Firestore's writer-maintained reverse index, including historical rows.

Native array indexes cover every successful write and are backfilled by
Firestore before READY. Never infer coverage from an empty side collection.
Materialize all queries before mutations, so fallback cannot repeat writes.
