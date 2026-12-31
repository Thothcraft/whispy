# `utils.external_list_reads`

<small>`utils/external_list_reads.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/external_list_reads.py)</small>

Authorized external list caching, normalized queries, and bounded read seams.

**`TTL_SECONDS`** = `10`

**`VERSIONED_TTL_SECONDS`** = `900`

**`MAX_BODY_BYTES`** = `256 * 1024`

**`MAX_ENTRY_BYTES`** = `MAX_BODY_BYTES + 8192`

**`MAX_CACHE_POPULATIONS`** = `32`

**`MAX_CACHE_WAITERS`** = `8`

**`_HEADERS`** = `frozenset({'x-omi-list-cache', 'x-omi-effective-limit', 'x-omi-has-more', 'x-omi-next-offset', 'x-omi-next-cursor', 'x-n`

**`_QUERY_FIELDS`** = `{'/v1/dev/user/conversations': ('limit', 'offset', 'start_date', 'end_date', 'categories', 'include_transcript', 'folder`


## class `_Entry` *(internal)*

Decorators: `dataclass`

- **`uid`** = `str`
- **`key`** = `str`
- **`route`** = `str`
- **`expires_at`** = `float`
- **`started`** = `float`
- **`ttl`** = `int`
- **`version`** = `str | None`
- **`flight`** = `Future | None`

### `event(self, outcome: str) -> None`

### `eligible(self, response: Response) -> bool`

### `store(self, response: Response) -> None`

### `join(self, request: Request, response: Response | None) -> Response | None`

Batch simultaneous identical misses after every caller's auth gates.

Only sync route workers wait. A busy/unavailable leader falls back to
each request's original read within one second, without queueing more
populations or extending the original cache freshness interval.

### `complete(self, response: Response | None) -> None`

## class `ExternalListCacheRoute(APIRoute)`

Capture bytes only after FastAPI has applied response-model validation.

### `get_route_handler(self)`

## Functions

### `lever_enabled(name: str) -> bool`

Each lever ships on; only the literal value false disables it.

### `cached_list_response(request: Request | None, response: Response | None, *, uid: str, context: Any, query: dict[str, Any], max_documents: int | None = None) -> Response | None`

Call AFTER all auth/grant/rate/validation gates, with parsed effective query.

The route adapter stores the final response-model bytes. Authorization tokens
are hashed only in-memory as extra isolation for legacy keys lacking IDs.
No token, uid, app/key ID, or query text is stored in Redis key names.

### `cached_external_list(request: Request | None, response: Response | None, context: Any, parameters: dict[str, Any]) -> Response | None`

Select a fixed allowlist from handler locals; never serialize arbitrary locals.

### `developer_conversation_offset_budget(request: Request | None, response: Response | None, offset: int, context: Any = None) -> ListReadBudget | None`

### `validate_developer_action_items(action_items: list[Any], response_model: Any, uid: str, log: Any) -> list[Any]`

Preserve per-row validation and locked-item filtering before cache serialization.

### `clamp_list_page(offset: int, limit: int, maximum: int) -> tuple[int, int]`

## Internal functions

### `_redis() -> Any`

### `_fail_open(mode: str) -> None`

### `_queue_population(entry: _Entry, response: Response) -> None`
