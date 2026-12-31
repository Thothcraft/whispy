# `utils.mcp_server.registry`

<small>`utils/mcp_server/registry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/registry.py)</small>

Declarative registry for every hosted MCP tool.

One ``ToolSpec`` per tool is the single source of truth for ``tools/list``,
scope enforcement, write rate-limit buckets, analytics dimensions, and
dispatch. REST ``routers/mcp.py`` may read this registry for overlapping
metadata, but its response contracts stay its own.

**`_ARRAY_OF_OBJECTS`** = `{'type': 'array', 'items': {'type': 'object'}}`

**`_DATETIME_OR_NULL`** = `{'type': ['string', 'null'], 'format': 'date-time'}`

**`_TIMEZONE_INPUT`** = `{'type': 'string', 'description': 'IANA timezone (e.g. Asia/Ho_Chi_Minh), or profile to use the user profile. Omitted pr`

**`_FIELDS_INPUT`** = `{'oneOf': [{'type': 'array', 'items': {'type': 'string'}}, {'type': 'string'}], 'description': 'Return selected card fie`

**`_SUMMARY_ONLY_INPUT`** = `{'type': 'boolean', 'default': False, 'description': 'Return the conversation card without transcript segments.'}`

**`MEMORIES_READ_SECURITY`** = `[{'type': 'oauth2', 'scopes': ['memories.read']}]`

**`MEMORIES_WRITE_SECURITY`** = `[{'type': 'oauth2', 'scopes': ['memories.write']}]`

**`CONVERSATIONS_READ_SECURITY`** = `[{'type': 'oauth2', 'scopes': ['conversations.read']}]`

**`ACTION_ITEMS_READ_SECURITY`** = `[{'type': 'oauth2', 'scopes': ['action_items.read']}]`

**`ACTION_ITEMS_WRITE_SECURITY`** = `[{'type': 'oauth2', 'scopes': ['action_items.write']}]`

**`GOALS_READ_SECURITY`** = `[{'type': 'oauth2', 'scopes': ['goals.read']}]`

**`CHAT_READ_SECURITY`** = `[{'type': 'oauth2', 'scopes': ['chat.read']}]`

**`SCREEN_ACTIVITY_READ_SECURITY`** = `[{'type': 'oauth2', 'scopes': ['screen_activity.read']}]`

**`PEOPLE_READ_SECURITY`** = `[{'type': 'oauth2', 'scopes': ['people.read']}]`

**`PEOPLE_RENAME_SECURITY`** = `[{'type': 'oauth2', 'scopes': ['people.rename']}]`

**`PEOPLE_CLEANUP_SECURITY`** = `[{'type': 'oauth2', 'scopes': ['people.cleanup']}]`

**`_SECURITY_BY_SCOPE`** = `{entry['scopes'][0]: [{'type': 'oauth2', 'scopes': list(entry['scopes'])}] for security in (MEMORIES_READ_SECURITY, MEMO`

**`_MEMORY_CATEGORY_ENUM`** = `[c.value for c in MemoryCategory]`

**`_CONVERSATION_CATEGORY_ENUM`** = `[c.value for c in CategoryEnum]`

**`_READ`** = `'none'`

**`_MEMORY_CREATE`** = `'memory_create'`

**`_MEMORY_UPDATE`** = `'memory_update'`

**`_MEMORY_DELETE`** = `'memory_delete'`

**`_ACTION_ITEM_CREATE`** = `'action_item_create'`

**`_ACTION_ITEM_COMPLETE`** = `'action_item_complete'`

**`_ACTION_ITEM_UPDATE`** = `'action_item_update'`

**`_ACTION_ITEM_DELETE`** = `'action_item_delete'`

**`_PEOPLE_RENAME`** = `'people_rename'`

**`_PEOPLE_DISMISS`** = `'people_dismiss'`

**`WRITE_OPERATION_NONE`** = `_READ`


## class `ToolSpec`

Decorators: `dataclass(frozen=True)`

- **`name`** = `str`
- **`title`** = `str`
- **`description`** = `str`
- **`input_schema`** = `Dict[str, Any]`
- **`output_schema`** = `Dict[str, Any]`
- **`annotations`** = `Dict[str, Any]`
- **`scope`** = `str`
- **`operation`** = `str`
- **`write_operation`** = `str`
- **`rate_bucket`** = `Optional[str]`
- **`handler`** = `ToolHandler`

### `list_entry(self) -> Dict[str, Any]`

## Functions

### `spec_for_tool(tool_name: object) -> Optional[ToolSpec]`

### `execute_tool(user_id: str, tool_name: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

Execute an MCP tool and return the result. Raises ToolExecutionError on failure.

## Internal functions

### `_output_schema(success_schema: Dict[str, Any]) -> Dict[str, Any]`

### `_object_schema(required: List[str], **properties: Any) -> Dict[str, Any]`

### `_object_array_with(**properties: Any) -> Dict[str, Any]`

### `_read_annotations(title: str) -> Dict[str, Any]`

### `_edit_annotations(title: str) -> Dict[str, Any]`

### `_destructive_annotations(title: str) -> Dict[str, Any]`

### `_create_annotations(title: str, *, idempotent: bool) -> Dict[str, Any]`

### `_delete_annotations(title: str) -> Dict[str, Any]`
