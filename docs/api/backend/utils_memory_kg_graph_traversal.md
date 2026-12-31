# `utils.memory.kg_graph_traversal`

<small>`utils/memory/kg_graph_traversal.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/kg_graph_traversal.py)</small>

Bounded read-only knowledge-graph traversal for universal memory (WS-N).

The KG is stored in Firestore (``users/{uid}/knowledge_nodes`` +
``knowledge_edges``) via ``database.knowledge_graph`` — there is no live Neo4j
backend in this repo. Traversal is bounded by hop, fan-out, and triple caps.

**`MAX_TRAVERSAL_HOPS`** = `int(os.environ.get('KG_TRAVERSAL_MAX_HOPS', '2'))`

**`MAX_EDGES_PER_NODE`** = `int(os.environ.get('KG_TRAVERSAL_MAX_EDGES_PER_NODE', '25'))`

**`MAX_TRIPLES`** = `int(os.environ.get('KG_TRAVERSAL_MAX_TRIPLES', '60'))`


## class `GraphTriple`

Decorators: `dataclass(frozen=True)`

- **`source_id`** = `str`
- **`source_label`** = `str`
- **`relation`** = `str`
- **`target_id`** = `str`
- **`target_label`** = `str`
- **`memory_ids`** = `Tuple[str, ...]`
- **`hop_distance`** = `int`

## class `TraversalResult`

Decorators: `dataclass`

- **`entity_query`** = `str`
- **`requested_hops`** = `int`
- **`effective_hops`** = `int`
- **`hops_capped`** = `bool`
- **`seed_node_ids`** = `List[str]`
- **`triples`** = `List[GraphTriple]`
- **`nodes`** = `List[GraphNode]`
- **`memory_citations`** = `List[MemoryCitation]`
- **`skipped_reason`** = `Optional[str]`

## Functions

### `user_allows_kg_traversal(uid: str, *, db_client: Any = None) -> bool`

Traversal is available to every valid authenticated account.

### `traverse_knowledge_graph(uid: str, entity_query: str, *, hops: int = 1, db_client: Any = None, graph: Optional[Dict[str, Any]] = None) -> TraversalResult`

Read-only BFS neighborhood expansion capped at ``MAX_TRAVERSAL_HOPS``.

### `format_traversal_result(result: TraversalResult) -> str`

## Internal functions

### `_empty_str_list() -> List[str]`

### `_empty_triple_list() -> List[GraphTriple]`

### `_empty_node_list() -> List[GraphNode]`

### `_empty_citation_list() -> List[MemoryCitation]`

### `_graph_memory_items(uid: str, memory_ids: Iterable[str], *, db_client: Any) -> List[MemoryItem]`

### `_long_term_memory_ids(uid: str, memory_ids: Iterable[str], *, db_client: Any) -> Set[str]`

### `_normalize_hops(requested: int) -> Tuple[int, bool]`

### `_resolve_seed_node_ids(nodes: List[GraphNode], entity_query: str) -> List[str]`

### `_build_adjacency(edges: List[GraphEdge]) -> Dict[str, List[GraphEdge]]`

### `_edge_triple(edge: GraphEdge, nodes_by_id: Dict[str, GraphNode], hop_distance: int, allowed_memory_ids: Set[str]) -> Optional[GraphTriple]`
