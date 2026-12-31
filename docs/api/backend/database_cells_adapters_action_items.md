# `database.cells.adapters.action_items`

<small>`database/cells/adapters/action_items.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/adapters/action_items.py)</small>

Cell-backed action items domain operations; writes use the shared cell flush.

**`_LIST_KEY`** = `'coalesce(q_completed,false), (q_due_at IS NULL),\n    coalesce(extract(epoch FROM q_due_at AT TIME ZONE \'UTC\'),\'Infi`


## class `CellActionItems(WorkflowRepo)`

- **`domain`** = `'action_items'`
- **`entity_type`** = `ActionItemEntity`
- **`collection`** = `'action_items'`

### `read_control(self) -> dict[str, Any]`

`@atomic`

### `validate_task_relationship(self, rule: TaskRelationshipRule) -> None`

`@atomic`

### `create(self, draft: ActionItemDraft, *, idempotency_key: str | None = None, document_id: str | None = None, reuse_finished: bool = True, mutation_id: str | None = None) -> str`

`@atomic`

### `create_batch(self, drafts: list[ActionItemDraft], *, document_ids: list[str | None] | None = None) -> list[str]`

`@atomic`

### `update(self, action_item_id: str, patch: dict[str, Any], *, expected_chat_state: dict[str, Any] | None = None, expected_revision: int | None = None, mutation_id: str | None = None) -> bool`

`@atomic`

### `delete(self, action_item_id: str) -> bool`

`@atomic`

### `delete_batch(self, ids: list[str]) -> list[str]`

`@atomic`

### `retire_for_conversation(self, conversation_id: str, *, active_ids: list[str], replacements: dict[str, str] | None = None) -> int`

`@atomic`

### `get(self, action_item_id: str) -> ActionItemEntity | None`

`@atomic`

### `get_by_ids(self, ids: list[str]) -> list[ActionItemEntity]`

`@atomic`

### `iter_all(self) -> Iterator[ActionItemEntity]`

`@atomic`

### `list(self, *, conversation_id: str | None = None, completed: bool | None = None, start_date: datetime | None = None, end_date: datetime | None = None, due_start_date: datetime | None = None, due_end_date: datetime | None = None, limit: int | None = None, cursor: str | None = None) -> Page[ActionItemEntity]`

`@atomic`

### `find_active_by_description(self, description: str) -> ActionItemEntity | None`

`@atomic`

### `list_ids(self, *, completed: bool | None = None) -> list[str]`

`@atomic`

### `sync_page(self, *, updated_since: datetime | None = None, limit: int = 100, cursor: str | None = None) -> Page[ActionItemEntity]`

`@atomic`
