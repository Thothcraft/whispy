# `utils.observability.external_lists`

<small>`utils/observability/external_lists.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/external_lists.py)</small>

Count four list GETs and staged promote POSTs, including dependency/validation rejections.

**`EXTERNAL_LIST_HTTP_TOTAL`** = `Counter('omi_external_list_http_requests_total', 'External list GETs and staged promote POSTs including auth, rate-limit`

**`EXTERNAL_LIST_CACHE_TOTAL`** = `Counter('omi_external_list_cache_total', 'External list response cache activity', ['route', 'outcome'])`

**`EXTERNAL_LIST_READS`** = `Histogram('omi_external_list_firestore_reads_per_request', 'SDK billed-equivalent Firestore reads per external list/prom`

**`ACTION_ITEMS_READ_COMPONENTS`** = `Histogram('omi_dev_action_items_firestore_reads_by_component', 'SDK billed-equivalent reads per Developer action-item re`

**`ACTION_ITEMS_PAGE_PARAMETERS`** = `Histogram('omi_dev_action_items_page_parameter', 'Effective Developer action-item pagination; offsets above 25000 record`

**`ACTION_ITEMS_PAGE_ROWS`** = `Counter('omi_dev_action_items_page_rows_total', 'Developer action-item rows filtered or discarded at fixed list stages; `

**`ACTION_ITEMS_REQUEST_SHAPES`** = `Counter('omi_dev_action_items_request_shapes_total', 'Fixed filter/completion shapes and response cache outcomes for Dev`

**`ROUTES`** = `frozenset({'/v1/dev/user/conversations', '/v1/dev/user/memories', '/v1/dev/user/action-items', '/v1/mcp/memories'})`

**`STAGED_PROMOTE_ROUTE`** = `'/v1/staged-tasks/promote'`


## class `ExternalListMetricsMiddleware`

### `__init__(self, app: Any)`

### `async __call__(self, scope: Any, receive: Any, send: Any) -> None`

## Functions

### `action_items_details_enabled() -> bool`

### `observe_action_items_page(limit: int, offset: int) -> None`

### `observe_action_items_rows(stage: str, amount: int = 1) -> None`

### `observe_action_items_shape(conversation: bool, dated: bool, completed: bool | None, hit: bool) -> None`

## Internal functions

### `_outcome(status: int, truncated: bool) -> str`
