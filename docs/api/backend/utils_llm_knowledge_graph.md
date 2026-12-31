# `utils.llm.knowledge_graph`

<small>`utils/llm/knowledge_graph.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/knowledge_graph.py)</small>

**`_KG_REBUILD_SEM`** = `threading.BoundedSemaphore(4)`

**`MAX_PROMPT_EXISTING_NODES`** = `500`

**`MAX_EXTRACT_TEXT_CHARS`** = `100000`

**`EXTRACTION_PROMPT`** = `'Analyze the following memory like a human brain processing new information. Extract key entities and their relationship`


## class `ExtractedNode(BaseModel)`

- **`label`** = `str`
- **`node_type`** = `str`
- **`aliases`** = `List[str]`

## class `ExtractedEdge(BaseModel)`

- **`source_label`** = `str`
- **`target_label`** = `str`
- **`label`** = `str`

## class `KnowledgeGraphExtraction(BaseModel)`

- **`nodes`** = `List[ExtractedNode]`
- **`edges`** = `List[ExtractedEdge]`

## class `_StagedRebuild` *(internal)*

The rebuilt graph, held in memory until every extraction has finished.

A rebuild used to delete the stored graph first and then upsert row by row as
each memory's LLM round-trip came back — up to 500 memories at concurrency 4,
so a multi-minute span in which the account's only copy of its graph was a
partial one. `BackgroundTasks` runs that driver in the serving process with no
retry, so a deploy, restart or eviction mid-rebuild left the partial graph
behind permanently.

Every `get_knowledge_nodes` read that loop made saw only rows the same rebuild
had just written (the delete had emptied the collection), so this holds that
state instead. Resolution and merge semantics mirror `upsert_knowledge_node`
and `upsert_knowledge_edge`, which still perform the writes at commit time.

### `__init__(self) -> None`

### `nodes_snapshot(self) -> List[Dict[str, Any]]`

### `nodes(self) -> List[Dict[str, Any]]`

### `edges(self) -> List[Dict[str, Any]]`

### `apply(self, extraction: KnowledgeGraphExtraction, memory_id: str) -> None`

**Internal methods**

### `_apply_node(self, node_id: str, node: ExtractedNode, memory_id: str) -> None`

### `_apply_edge(self, source_id: str, target_id: str, label: str, memory_id: str) -> None`

## Functions

### `extract_kg_from_text(uid: str, text: str, *, user_name: str = 'User', existing_nodes: Optional[List[Dict[str, Any]]] = None, load_existing_from_db: bool = False, db_client: Any = None, strict_parse: bool = False, usage_memory_id: str = 'extract') -> Optional[KnowledgeGraphExtraction]`

Run SSOT KG extraction via the managed knowledge_graph feature without persisting.

Desktop onboarding and other local-cache writers should call this (or the
/v1/knowledge-graph/extract HTTP surface) instead of inventing nodes/edges
with chat_agent prompts.

### `client_node_id(uid: str, label: str) -> str`

Stable per-user id for an extracted entity.

Both desktop graphs upsert by id, so a random id per extraction made a second
discovery of the same entity a second node instead of a merge. Deriving the id from
the owner plus the normalized label makes repeat discoveries converge, and scoping it
to the uid keeps ids from being comparable across accounts.

### `extraction_to_client_graph(extraction: KnowledgeGraphExtraction, *, uid: str) -> Dict[str, List[Dict[str, Any]]]`

Assign stable local ids so desktop save tools can persist without inventing schema.

Ids are deterministic per (uid, normalized label), so two entries for the same entity
in one extraction merge into one node rather than emitting duplicate rows that share
an id — colliding ids would overwrite each other on upsert.

### `extract_knowledge_from_memory(uid: str, memory_content: str, memory_id: str, user_name: str = 'User', *, db_client: Any = None, strict_parse: bool = False) -> Optional[Dict[str, Any]]`

### `rebuild_knowledge_graph(uid: str, memories: List[Dict[str, Any]], user_name: str = 'User', *, db_client: Any = None) -> Dict[str, Any]`

## Internal functions

### `_node_recency(node: Dict[str, Any]) -> float`

### `_existing_nodes_prompt_json(existing_nodes: List[Dict[str, Any]]) -> str`

### `_normalized_label(label: str) -> str`

### `_persist_extraction(uid: str, extraction: KnowledgeGraphExtraction, memory_id: str, existing_nodes: List[Dict[str, Any]], *, db_client: Any = None) -> Dict[str, Any]`
