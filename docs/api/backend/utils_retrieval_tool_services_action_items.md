# `utils.retrieval.tool_services.action_items`

<small>`utils/retrieval/tool_services/action_items.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/tool_services/action_items.py)</small>

Shared service functions for action item retrieval and management.
Used by both LangChain tools (mobile chat) and REST router (desktop/web).

## Functions

### `create_action_item(uid: str, data: Dict[str, Any], **kwargs) -> str`

Shared create boundary; callers retain their HTTP/tool error contracts.

### `create_action_items_batch(uid: str, items: List[Dict[str, Any]]) -> List[str]`

### `get_action_items_text(uid: str, limit: int = 50, offset: int = 0, completed: Optional[bool] = None, conversation_id: Optional[str] = None, start_date: Optional[str] = None, end_date: Optional[str] = None, due_start_date: Optional[str] = None, due_end_date: Optional[str] = None, source_sink: Optional[List[dict[str, Any]]] = None) -> str`

Fetch action items and format as LLM-ready text.

### `create_action_item_text(uid: str, description: str, due_at: Optional[str] = None, conversation_id: Optional[str] = None) -> str`

Create an action item and return confirmation text.

### `update_action_item_text(uid: str, action_item_id: str, completed: Optional[bool] = None, description: Optional[str] = None, due_at: Optional[str] = None) -> str`

Update an action item and return confirmation text.
