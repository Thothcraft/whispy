# `routers.knowledge_graph`

<small>`routers/knowledge_graph.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/knowledge_graph.py)</small>

**`CANONICAL_GRAPH_MUTATION_CONFLICT`** = `'Canonical knowledge graph state is derived from canonical memories and cannot be deleted or rebuilt directly.'`

**`CANONICAL_GRAPH_STATE_UNVERIFIED`** = `'Knowledge graph state could not be verified right now, so it was left untouched. Please try again.'`

**`_CANONICAL_READ_FAILURE_REASONS`** = `frozenset((reason.value for reason in V3AccountGenerationFailureReason)) | {'malformed_memory_state_head', 'missing_curs`


## class `LegacyGraphMutation(str, Enum)`

Whether the legacy rebuild/delete path may run for this account.

- **`ALLOWED`** = `'allowed'`
- **`CONFLICT`** = `'conflict'`
- **`UNVERIFIED`** = `'unverified'`

## class `KnowledgeNode(BaseModel)`

- **`id`** = `str`
- **`label`** = `str`
- **`node_type`** = `str`
- **`aliases`** = `List[str]`
- **`memory_ids`** = `List[str]`

## class `KnowledgeEdge(BaseModel)`

- **`id`** = `str`
- **`source_id`** = `str`
- **`target_id`** = `str`
- **`label`** = `str`
- **`memory_ids`** = `List[str]`

## class `KnowledgeGraphResponse(BaseModel)`

- **`nodes`** = `List[Dict[str, Any]]`
- **`edges`** = `List[Dict[str, Any]]`
- **`truncated`** = `bool`
- **`node_count`** = `int`
- **`edge_count`** = `int`
- **`node_limit`** = `int | None`
- **`edge_limit`** = `int | None`

## class `CanonicalKnowledgeGraphResponse(BaseModel)`

- **`nodes`** = `List[Dict[str, Any]]`
- **`edges`** = `List[Dict[str, Any]]`
- **`has_more`** = `bool`
- **`next_cursor`** = `Optional[str]`
- **`catalog_nodes`** = `List[Dict[str, Any]]`

## class `RebuildResponse(BaseModel)`

- **`status`** = `str`
- **`nodes_count`** = `int`
- **`edges_count`** = `int`

## class `DeleteKnowledgeGraphResponse(BaseModel)`

- **`status`** = `str`

## class `ExtractKnowledgeGraphRequest(BaseModel)`

- **`text`** = `str`
- **`user_name`** = `Optional[str]`
- **`include_existing`** = `bool`

## class `ExtractKnowledgeGraphResponse(BaseModel)`

- **`nodes`** = `List[Dict[str, Any]]`
- **`edges`** = `List[Dict[str, Any]]`

## Functions

### `get_knowledge_graph(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/knowledge-graph', tags=['knowledge_graph'], response_model=KnowledgeGraphResponse)`

### `get_canonical_knowledge_graph(limit: int = Query(canonical_graph_service.DEFAULT_CANONICAL_GRAPH_PAGE_LIMIT, ge=1, le=canonical_graph_service.MAX_CANONICAL_GRAPH_PAGE_LIMIT), cursor: Optional[str] = Query(default=None), uid: str = Depends(with_rate_limit(auth.get_current_user_uid, 'knowledge_graph:canonical')))`

`@router.get('/v1/knowledge-graph/canonical', tags=['knowledge_graph'], response_model=CanonicalKnowledgeGraphResponse)`

### `rebuild_graph(background_tasks: BackgroundTasks, uid: str = Depends(with_rate_limit(auth.get_current_user_uid, 'knowledge_graph:rebuild')))`

`@router.post('/v1/knowledge-graph/rebuild', tags=['knowledge_graph'], response_model=RebuildResponse)`

### `async extract_knowledge_graph(body: ExtractKnowledgeGraphRequest, uid: str = Depends(with_rate_limit(auth.get_current_user_uid, 'knowledge_graph:extract')))`

`@router.post('/v1/knowledge-graph/extract', tags=['knowledge_graph'], response_model=ExtractKnowledgeGraphResponse)`

Return-only KG extraction through the managed knowledge_graph feature (OpenRouter Luna).

Does not write Firestore. Desktop onboarding/file-index should call this instead of
inventing nodes/edges via chat_agent, then persist locally via save_knowledge_graph.

``strict_parse`` is on at this HTTP boundary so a malformed model response fails
closed (502) instead of returning 200 with an empty graph, which a client cannot
tell apart from a genuine "no entities" answer.

### `delete_knowledge_graph(uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/knowledge-graph', tags=['knowledge_graph'], response_model=DeleteKnowledgeGraphResponse)`

## Internal functions

### `_knowledge_graph_llm_module() -> Any`

### `_run_rebuild_knowledge_graph(uid: str, memories: MemoryPayloads, user_name: str) -> Payload`

### `_legacy_graph_mutation_decision(uid: str) -> LegacyGraphMutation`

Decide, per account, whether the legacy graph may still be rebuilt or deleted.

This must stay a real per-account probe. Answering ``CONFLICT`` unconditionally
protects derived state that does not exist and denies every account the legacy
rebuild/delete their graph still needs.

The probe is deliberately tri-state. ``GET`` may fail open on any unavailable
canonical read because the worst case is a stale view; these routes destroy the
legacy store, so only a *positive* "there is no state head" answer may unlock
them. A read timeout, a corrupt head, or an unsupported schema is an unanswered
question, and answering it as "unestablished" would let a transient Firestore
blip delete the graph.

### `_require_legacy_graph_mutation(uid: str) -> None`

### `_legacy_knowledge_graph_response(uid: str) -> 'KnowledgeGraphResponse'`

Bounded read of the pre-canonical graph, used when canonical is unavailable.

### `_rebuild_graph_task(uid: str, user_name: str) -> None`
