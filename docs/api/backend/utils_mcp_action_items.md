# `utils.mcp_action_items`

<small>`utils/mcp_action_items.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_action_items.py)</small>

Shared write/search orchestration for the MCP action-items surface.

Both the REST endpoints (``routers/mcp.py``) and the MCP tools
(``routers/mcp_sse.py``) drive action-item create/complete/update/delete/search
through these helpers, so the two transports cannot drift in behavior
(idempotency, vector indexing, paywall handling). Past drift between the SSE and
REST MCP paths is exactly what required follow-up alignment fixes, so the write
path is centralized here from the start. Lives in ``utils`` so neither router
imports the other (routers must never import from other routers).

**`MAX_DESCRIPTION_CHARS`** = `2000`

**`MAX_SEARCH_LIMIT`** = `50`


## class `ActionItemError(Exception)`

Base class for action-item write failures the routers map to transport codes.

## class `ActionItemNotFound(ActionItemError)`

No action item with that id exists for this user.

## class `ActionItemLocked(ActionItemError)`

The item is behind the paywall (``is_locked``); a paid plan is required to mutate it.

## Functions

### `content_idempotency_key(uid: str, description: str) -> str`

Stable key from (uid, normalized description).

A retried create with the same description collapses onto the original item
instead of producing a duplicate — important for MCP, where a model client
may resend a tool call after a transport hiccup. Length-prefixed so a uid
containing ``:`` cannot collide with a different (uid, description) pair.

### `parse_due_at(value: object) -> Optional[datetime]`

Accept an ISO 8601 datetime, a yyyy-mm-dd date, a datetime, or None.

REST passes a parsed ``datetime``; MCP tools pass a JSON string. Both routes
funnel through here so the accepted formats stay identical.

### `create_action_item(uid: str, description: Optional[str], due_at: Union[str, datetime, None] = None, completed: bool = False) -> Dict[str, Any]`

Create a task and return its cleaned MCP shape. Content-idempotent on
(uid, normalized description) while the matching task is still open.

### `set_completed(uid: str, action_item_id: str, completed: bool = True) -> Dict[str, Any]`

Mark a task complete or reopen it.

### `update_action_item(uid: str, action_item_id: str, description: Optional[str] = None, due_at: Union[str, datetime, None] = None) -> Dict[str, Any]`

Update a task's description and/or due date.

Only the fields provided are changed. Clearing a due date is not supported in
this version (an omitted ``due_at`` leaves it unchanged rather than nulling it).

### `delete_action_item(uid: str, action_item_id: str) -> None`

Delete a task and its search vector.

### `search_action_items(uid: str, query: Optional[str], limit: int = 10) -> List[Dict[str, Any]]`

Semantic search over the user's tasks, returned in relevance order.

## Internal functions

### `_normalize_description(description: object) -> str`

### `_require_unlocked(uid: str, action_item_id: str) -> Dict[str, Any]`

Fetch the item (uid-scoped, so a foreign id can never resolve) and reject
a missing/deleted item with ``ActionItemNotFound`` and a paywalled one with
``ActionItemLocked`` — mirroring the memory write guards.

### `_reload(uid: str, action_item_id: str) -> Dict[str, Any]`

Re-read the canonical item after a write, before public response shaping. Raises
ActionItemNotFound if a concurrent delete removed it between the write and
this read, rather than dereferencing None.

### `_sync_reminder(uid: str, item: Dict[str, Any]) -> Dict[str, Any]`
