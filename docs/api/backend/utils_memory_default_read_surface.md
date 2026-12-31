# `utils.memory.default_read_surface`

<small>`utils/memory/default_read_surface.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/default_read_surface.py)</small>

Shared default-read rollout list/search skeleton for product surface adapters.

**`T`** = `TypeVar('T')`


## class `DefaultReadSearchResult`

Shared read-decision envelope for default-memory surface adapters.

Decorators: `dataclass(frozen=True)`

- **`items`** = `list[Any]`
- **`read_decision`** = `MemoryReadDecision`
- **`fallback_reason`** = `Optional[str]`

### `should_use_legacy_fallback(self) -> bool`

`@property`

## Functions

### `parse_default_read_datetime(value: Any) -> datetime`

### `parse_optional_default_read_datetime(value: Any) -> Optional[datetime]`

### `rollout_decision_from_legacy_args(*, uid: str, consumer: str, rollout_decision: Optional[DefaultReadRolloutDecision], rollout_capabilities: Optional[MemoryRolloutCapabilities], app_has_default_memory_grant: bool) -> DefaultReadRolloutDecision`

### `deny_default_read_search(decision: DefaultReadRolloutDecision) -> DefaultReadSearchResult`

### `fetch_default_read_list(*, uid: str, query: str, limit: int, offset: int, db_client: Any, decision: DefaultReadRolloutDecision, consumer: MemoryConsumer, now: Optional[datetime] = None, item_filter: Optional[Callable[[Any], bool]] = None, item_formatter: Callable[[MemoryPayload, MemoryAccessPolicy], Any], max_limit: int = 500, view: str = 'released', as_of: Optional[datetime] = None) -> DefaultReadSearchResult`

### `fetch_default_read_vector(*, uid: str, query: str, limit: int, db_client: Any, decision: DefaultReadRolloutDecision, consumer: MemoryConsumer, vector_query: Optional[Callable[..., Any]] = None, required_projection_commit_id: Optional[str] = None, item_formatter: Callable[[MemoryPayload, MemoryAccessPolicy], Any], now: Optional[datetime] = None, score_attacher: Optional[Callable[[Any, MemoryPayload, dict[str, float]], Any]] = None) -> DefaultReadSearchResult`
