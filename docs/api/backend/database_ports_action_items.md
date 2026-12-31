# `database.ports.action_items`

<small>`database/ports/action_items.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/ports/action_items.py)</small>

Typed task storage contracts. Wire validation belongs to callers.

## class `ActionItemTransactionLimitError(ValueError)`

An atomic task operation would exceed the adapter's transaction budget.

## class `TaskSourceValidationError(ValueError)`

A supplied source is unavailable to this account, including deleted rows.

## class `TaskRelationshipConflictError(ValueError)`

## class `ActionItemEntity(BaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`id`** = `str`
- **`description`** = `str`
- **`completed`** = `bool | None`
- **`deleted`** = `bool | None`
- **`status`** = `str | None`
- **`due_at`** = `datetime | None`
- **`created_at`** = `datetime | None`
- **`updated_at`** = `datetime | None`
- **`completed_at`** = `datetime | None`
- **`goal_id`** = `str | None`
- **`workstream_id`** = `str | None`
- **`conversation_id`** = `str | None`
- **`account_generation`** = `int | None`
- **`revision`** = `int`

## class `ActionItemDraft(BaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`data`** = `dict[str, Any]`

## class `TaskRelationshipRule(BaseModel)`

- **`goal_id`** = `str | None`
- **`workstream_id`** = `str | None`
- **`allow_ended_goal`** = `bool`
- **`account_generation`** = `int | None`

## class `ActionItemsTx(Protocol)`

### `read_control(self) -> dict[str, Any]`

### `validate_task_relationship(self, rule: TaskRelationshipRule) -> None`

### `create(self, draft: ActionItemDraft, *, idempotency_key: str | None = None, document_id: str | None = None, reuse_finished: bool = True, mutation_id: str | None = None) -> str`

### `create_batch(self, drafts: List[ActionItemDraft], *, document_ids: List[str | None] | None = None) -> List[str]`

### `update(self, action_item_id: str, patch: dict[str, Any], *, expected_chat_state: dict[str, Any] | None = None, expected_revision: int | None = None, mutation_id: str | None = None) -> bool`

### `delete(self, action_item_id: str) -> bool`

### `delete_batch(self, ids: List[str]) -> List[str]`

### `retire_for_conversation(self, conversation_id: str, *, active_ids: List[str], replacements: dict[str, str] | None = None) -> int`

## class `ActionItemsRepo(ActionItemsTx, Protocol)`

### `get(self, action_item_id: str) -> ActionItemEntity | None`

### `get_by_ids(self, ids: List[str]) -> List[ActionItemEntity]`

### `list(self, *, conversation_id: str | None = None, completed: bool | None = None, start_date: datetime | None = None, end_date: datetime | None = None, due_start_date: datetime | None = None, due_end_date: datetime | None = None, limit: int | None = None, cursor: str | None = None) -> Page[ActionItemEntity]`

### `find_active_by_description(self, description: str) -> ActionItemEntity | None`

### `list_ids(self, *, completed: bool | None = None) -> List[str]`

### `iter_all(self) -> Iterator[ActionItemEntity]`

### `purge(self, space_id: str) -> int`

### `sync_page(self, *, updated_since: datetime | None = None, limit: int = 100, cursor: str | None = None) -> Page[ActionItemEntity]`
