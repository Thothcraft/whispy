# `utils.mcp_server.handlers.sync`

<small>`utils/mcp_server/handlers/sync.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/mcp_server/handlers/sync.py)</small>

``get_deleted_conversations``: what the user deleted, so agents can drop their copies.

Conversations have no truthful ``updated_since`` feed (their ``updated_at`` is
document metadata, not a stored revision), but deletions do: each one leaves a
durable, content-free tombstone with ``deleted_at``. Agents that keep a copy of
the user's conversations page this feed from their last watermark and remove
every listed id.

Two limits, stated in the tool description and ``docs/mcp-rest-sync.md``:
``deleted_at`` is stamped when the delete is requested, so a tombstone can commit
a moment after a later one was already served (resume from the watermark minus a
minute and dedupe by id); and conversations absorbed by a merge leave no
tombstone (the merged conversation is new; reconcile held ids with
``get_conversations_by_ids``, whose ``not_found`` lists ids that are gone).

**`DELETIONS_DEFAULT_LIMIT`** = `100`

**`DELETIONS_MAX_LIMIT`** = `500`


## Functions

### `deleted_conversations_page_core(uid: str, *, deleted_since: Any, limit: int, cursor_token: Optional[str], cursor_kind: str) -> Tuple[List[Dict[str, Any]], Optional[str]]`

Shared by the MCP tool and ``GET /v1/mcp/conversations/deleted``.

### `get_deleted_conversations(uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`
