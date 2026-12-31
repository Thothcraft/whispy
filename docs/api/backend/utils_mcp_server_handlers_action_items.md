# `utils.mcp_server.handlers.action_items`

<small>`utils/mcp_server/handlers/action_items.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/handlers/action_items.py)</small>

Action-item tool handlers for the hosted MCP server.

## Functions

### `action_items_list_page_core(uid: str, *, completed: Optional[bool], due_start: Optional[Any], due_end: Optional[Any], limit: int, offset: int = 0, cursor_token: Optional[str] = None, cursor_kind: str) -> Tuple[List[Dict[str, Any]], Optional[str]]`

Shared product-ordered action-item page for the MCP tool and REST list.

### `action_items_sync_page_core(uid: str, *, updated_since: Any, limit: int, cursor_token: Optional[str] = None, cursor_kind: str) -> Tuple[List[Dict[str, Any]], Optional[str]]`

Shared ``(updated_at ASC, __name__ ASC)`` incremental feed for REST sync.

Emits the persisted ``updated_at`` watermark on every item and includes
soft tombstones only where a row with ``deleted: true`` actually exists;
hard deletes leave no row and are not reported.

### `get_action_items(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `search_action_items(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `create_action_item(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `complete_action_item(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `update_action_item(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

### `delete_action_item(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`
