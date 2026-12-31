# `utils.mcp_server.handlers.other`

<small>`utils/mcp_server/handlers/other.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/handlers/other.py)</small>

Remaining read-side tool handlers: X posts, goals, chat, people, screen, daily summaries.

**`_SCREEN_ACTIVITY_GROUP_BY`** = `frozenset({'none', 'app', 'hour', 'day'})`


## class `_ScreenActivityBucket(TypedDict)` *(internal)*

- **`count`** = `int`
- **`estimated_observation_seconds`** = `int`
- **`first_seen`** = `Any`
- **`last_seen`** = `Any`
- **`titles`** = `Counter[str]`

## Functions

### `search_x_posts(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `get_x_posts(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `get_goals(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `get_chat_messages(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `get_people(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `rename_person(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None, *, expected_chat_state: dict | None = None) -> Dict[str, Any]`

Correct a recognised person's display name, retaining the prior one as an alias.

### `dismiss_person(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

Soft-dismiss a false-positive person: preserved in storage and in exports.

### `get_screen_activity(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `screen_activity_core(uid: str, *, start: Optional[datetime], end: Optional[datetime], app: Optional[str], summary: bool, group_by: str, limit: int, cursor_token: Optional[str] = None, cursor_kind: str, timezone_name: str = 'UTC', timestamp_format: Optional[str] = None, use_iso_offset: bool = False) -> Dict[str, Any]`

Shared screen-activity read for the MCP tool and the REST endpoint.

``cursor_kind`` binds the keyset cursor to the calling surface. Callers
validate/parse their own inputs (dates arrive as datetimes; REST always
passes ``group_by="none"``).

### `get_daily_summaries(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `process_recent_conversations(uid, arguments, auth_context = None)`

## Internal functions

### `_required_person_id(arguments: Dict[str, Any]) -> str`

### `_screen_activity_timestamp(value: Any) -> Optional[datetime]`

Parse the stored 'YYYY-MM-DD HH:MM:SS.mmm' timestamp for bucketing.

### `_screen_activity_bucket_key(row: Dict[str, Any], group_by: str, *, iso_offset: bool = False) -> str`

### `_screen_activity_bucket_label(key: str, group_by: str) -> Dict[str, Any]`

### `_screen_activity_buckets(rows: List[Dict[str, Any]], group_by: str, seed_row: Optional[Dict[str, Any]] = None, *, iso_offset: bool = False) -> List[Dict[str, Any]]`

Group one page of rows into count/duration/top-title buckets.

``estimated_observation_seconds`` sums the gaps between CONSECUTIVE rows
that share the same bucket AND app, capped at
``MCP_SCREEN_ACTIVITY_OBSERVATION_GAP_SECONDS`` per gap: it is the span
covered by observed captures, never a measure of actual usage duration.
``seed_row`` (the previous page's last row, carried by the cursor) lets
the gap that bridges a page boundary still count.
