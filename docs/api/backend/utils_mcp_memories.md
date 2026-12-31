# `utils.mcp_memories`

<small>`utils/mcp_memories.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_memories.py)</small>

**`ACTIVITY_TAGS`** = `{'activity', 'focus', 'screen', 'screen_activity', 'rewind', 'distraction', 'distracted'}`

**`ACTIVITY_PREFIXES`** = `('focused on ', 'distracted on ', 'viewing ')`

**`MCP_MEMORY_DEFAULT_MEMORY_READ_SURFACE`** = `'mcp_default_memory_read'`

**`MCP_MEMORY_DEFAULT_MEMORY_WRITE_SURFACE`** = `'mcp_default_memory_write'`

**`MCP_MEMORY_READ_DENIED_FALLBACK_REASON`** = `'memory_read_denied'`


## class `McpVerifiedAuth`

Server-verified MCP identity/scope payload for future memory memory reads.

Existing MCP API-key dependencies return only uid and remain unchanged. This
helper type is deliberately fake-injectable so REST/OAuth/SSE call sites can
adopt it only after they can supply stable app/key identity and verified
scopes from persisted MCP key scopes or OAuth token introspection.

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`app_id`** = `Optional[str]`
- **`key_id`** = `Optional[str]`
- **`scopes`** = `tuple[str, ...]`

## class `McpMemorySearchResult`

Decorators: `dataclass(frozen=True)`

- **`memories`** = `List[Dict[str, Any]]`
- **`read_decision`** = `MemoryReadDecision`
- **`fallback_reason`** = `Optional[str]`

### `should_use_legacy_fallback(self) -> bool`

`@property`

## class `McpMemoryListResult`

Decorators: `dataclass(frozen=True)`

- **`memories`** = `List[Dict[str, Any]]`
- **`read_decision`** = `MemoryReadDecision`
- **`fallback_reason`** = `Optional[str]`

### `should_use_legacy_fallback(self) -> bool`

`@property`

## Functions

### `build_mcp_default_memory_read_context(auth: McpVerifiedAuth) -> ProductAuthorizationContext`

Build the MCP memory default-memory authorization context.

This function does not grant access by itself. Missing app/key identity or a
missing `memories.read` scope is carried into the shared app/key/scope
authorization seam, which fails closed with deterministic reasons. Archive is
never enabled by this default-read context.

### `build_mcp_default_memory_write_context(auth: McpVerifiedAuth) -> ProductAuthorizationContext`

Build the MCP memory write authorization context.

Mirrors the read context but carries a distinct surface for observability so
write mutations can be attributed separately. Missing app/key identity or a
missing `memories.write` scope is carried into the shared app/key/scope grant
seam, which fails closed with deterministic reasons.

### `mcp_legacy_read_authorized(result: 'McpMemorySearchResult | McpMemoryListResult') -> bool`

Historical storage is never a second MCP product authority.

### `mcp_denied_read_payload(result: 'McpMemorySearchResult | McpMemoryListResult') -> Optional[Dict[str, Any]]`

Client-visible payload for a refused MCP memory read, or None to serve an empty result.

Callers reach this only after `mcp_legacy_read_authorized` has refused the legacy
surface. Every such state is an authorization or indeterminate-rollout condition the
caller cannot see or act on, so it must be reported rather than rendered as an empty
account — an empty success is indistinguishable from "you have no memories", which is
the reading most likely to make a user believe their data was deleted. The payload
mirrors the existing grant-denial shape so both refusals read the same to a client.

Returning the whole payload rather than a bare reason keeps both the classification and
the wire shape here, so each surface adds only its own raise.

### `build_mcp_default_memory_rollout_observability(decision: Any) -> Dict[str, Any]`

### `parse_mcp_datetime(value: Optional[str], field_name: str) -> Optional[datetime]`

### `parse_sync_timestamp(value: Optional[str], field_name: str) -> Optional[datetime]`

Parse ``updated_since``-style ISO 8601 input that MUST carry a timezone.

A naive timestamp would silently adopt the server's local zone and shift
the incremental feed window, so it is rejected rather than coerced. A
present-but-empty value is likewise rejected — treating it as absent would
silently turn a sync request into an unfiltered one.

### `parse_mcp_int(value: Any, field_name: str, *, default: int, minimum: int, maximum: int) -> int`

### `parse_optional_mcp_bool(value: Any, field_name: str) -> Optional[bool]`

### `parse_mcp_bool(value: Any, field_name: str, *, default: bool) -> bool`

### `memory_timestamp(value: Any) -> Optional[float]`

### `is_activity_memory(memory: Dict[str, Any]) -> bool`

### `is_sensitive_memory(memory: Dict[str, Any]) -> bool`

### `filter_and_sort_memories(memories: List[Dict[str, Any]], *, reviewed: Optional[bool] = None, manually_added: Optional[bool] = None, include_activity: bool = False, include_sensitive: bool = True, updated_after: Optional[datetime] = None, sort: str = 'scoring_desc', categories: Optional[List[str]] = None) -> List[Dict[str, Any]]`

### `search_default_mcp_memories(*, uid: str, query: str, limit: int, db_client: Any, rollout_capabilities: Optional[Any], app_has_default_memory_grant: bool = True, now: Optional[datetime] = None) -> Optional[List[Dict[str, Any]]]`

Search default-visible memory product memory for the MCP memory-search caller.

This is an explicit caller adapter for `/v1/mcp/memories/search`: callers must
pass memory read rollout capabilities and the MCP default-memory grant before it
touches Firestore. Archive capability is always false here; Archive remains
available only through the separate explicit product Archive search seam.

Returns `None` when the caller should keep using the legacy MCP memory path.

### `list_default_mcp_memories(*, uid: str, limit: int, offset: int, db_client: Any, rollout_decision: Optional[Any] = None, rollout_capabilities: Optional[Any] = None, app_has_default_memory_grant: bool = True, categories: Optional[List[str]] = None, reviewed: Optional[bool] = None, manually_added: Optional[bool] = None, now: Optional[datetime] = None) -> McpMemoryListResult`

List universal MCP memories while retaining the old result envelope.

### `search_default_mcp_memories_vector(*, uid: str, query: str, limit: int, db_client: Any, rollout_capabilities: Optional[Any] = None, app_has_default_memory_grant: bool = True, rollout_decision: Optional[Any] = None, vector_query: Optional[Callable[..., Any]] = None, required_projection_commit_id: Optional[str] = None, now: Optional[datetime] = None) -> McpMemorySearchResult`
