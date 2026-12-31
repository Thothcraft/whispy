# `utils.memory.developer_memory_adapter`

<small>`utils/memory/developer_memory_adapter.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/developer_memory_adapter.py)</small>

Canonical developer memory adapter module (WS-G8a).

Neutral ``developer_memory_adapter`` is the source of truth. Canonical developer memory adapter.

## class `DeveloperMemorySearchResult`

Decorators: `dataclass(frozen=True)`

- **`memories`** = `list[MemoryPayload]`
- **`read_decision`** = `MemoryReadDecision`
- **`fallback_reason`** = `Optional[str]`

### `should_use_legacy_fallback(self) -> bool`

`@property`

## Functions

### `search_memory_default_developer_memories(*, uid: str, query: str = '', limit: int, offset: int, db_client: Any, rollout_capabilities: Optional[MemoryRolloutCapabilities] = None, app_has_default_memory_grant: bool = True, rollout_decision: Optional[DefaultReadRolloutDecision] = None, now: Optional[datetime] = None, categories: Optional[list[str]] = None) -> DeveloperMemorySearchResult`

Return explicit read-decision semantics for the developer list caller.

Missing, malformed, or explicitly denied consumer grants fail closed.
Firestore `memory_items` are touched only after USE_MEMORY.

### `search_memory_default_developer_memories_vector(*, uid: str, query: str, limit: int, db_client: Any, rollout_capabilities: Optional[MemoryRolloutCapabilities] = None, app_has_default_memory_grant: bool = True, rollout_decision: Optional[DefaultReadRolloutDecision] = None, vector_query: Optional[Callable[..., Any]] = None, required_projection_commit_id: Optional[str] = None, now: Optional[datetime] = None) -> DeveloperMemorySearchResult`

Return explicit read-decision semantics for the developer vector caller.

Missing, malformed, or explicitly denied consumer grants fail closed before
vector lookup or `users/{uid}/memory_items` reads. Archive is deliberately
default-disabled here; explicit Archive routes remain separately gated.

## Internal functions

### `_developer_result(result: DefaultReadSearchResult) -> DeveloperMemorySearchResult`

### `_developer_category(item: MemoryPayload) -> str`

### `_format_developer_memory(item: MemoryPayload, policy: MemoryAccessPolicy) -> MemoryPayload`

### `_attach_developer_vector_score(memory: MemoryPayload, item: MemoryPayload, scores_by_memory_id: dict[str, float]) -> MemoryPayload`
