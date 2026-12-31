# `models.action_item`

<small>`models/action_item.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/action_item.py)</small>

Canonical action-item contracts and legacy compatibility projections.

## class `TaskStatus(str, Enum)`

- **`active`** = `'active'`
- **`completed`** = `'completed'`
- **`cancelled`** = `'cancelled'`
- **`superseded`** = `'superseded'`

## class `TaskOwner(str, Enum)`

- **`user`** = `'user'`
- **`other`** = `'other'`
- **`unknown`** = `'unknown'`

## class `TaskPriority(str, Enum)`

- **`high`** = `'high'`
- **`medium`** = `'medium'`
- **`low`** = `'low'`

## class `EvidenceKind(str, Enum)`

- **`conversation`** = `'conversation'`
- **`memory_item`** = `'memory_item'`
- **`workstream_event`** = `'workstream_event'`
- **`artifact`** = `'artifact'`
- **`chat_message`** = `'chat_message'`
- **`local_screen`** = `'local_screen'`
- **`external`** = `'external'`

## class `EvidenceScope(str, Enum)`

- **`canonical`** = `'canonical'`
- **`device_local`** = `'device_local'`

## class `EvidenceRef(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`kind`** = `EvidenceKind`
- **`id`** = `StableId`
- **`version`** = `Optional[str]`
- **`scope`** = `EvidenceScope`
- **`device_id`** = `Optional[StableId]`
- **`excerpt_hash`** = `Optional[str]`
- **`transcript_segment_ids`** = `Optional[list[StableId]]`
- **`start_seconds`** = `Optional[float]`
- **`end_seconds`** = `Optional[float]`

### `validate_scope(self)`

`@model_validator(mode='after')`

## class `CanonicalTaskCreate(BaseModel)`

Shared create contract accepted by every task-writing surface.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`description`** = `str`
- **`status`** = `Optional[TaskStatus]`
- **`completed`** = `Optional[bool]`
- **`goal_id`** = `Optional[StableId]`
- **`workstream_id`** = `Optional[StableId]`
- **`owner`** = `TaskOwner`
- **`due`** = `Optional[TaskDue]`
- **`due_at`** = `Optional[AwareDatetime]`
- **`due_confidence`** = `Optional[float]`
- **`source`** = `str`
- **`provenance`** = `list[EvidenceRef]`
- **`priority`** = `Optional[TaskPriority]`
- **`sort_order`** = `int`
- **`indent_level`** = `int`
- **`recurrence_rule`** = `Optional[str]`
- **`recurrence_parent_id`** = `Optional[StableId]`
- **`conversation_id`** = `Optional[StableId]`
- **`is_locked`** = `bool`
- **`exported`** = `bool`
- **`export_date`** = `Optional[AwareDatetime]`
- **`export_platform`** = `Optional[str]`
- **`apple_reminder_id`** = `Optional[str]`

### `reconcile_due_precision(self)`

`@model_validator(mode='after')`

### `reconcile_legacy_completed(self)`

`@model_validator(mode='after')`

### `storage_payload(self) -> dict[str, Any]`

## class `CanonicalTaskUpdate(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`description`** = `Optional[str]`
- **`status`** = `Optional[TaskStatus]`
- **`completed`** = `Optional[bool]`
- **`goal_id`** = `Optional[StableId]`
- **`workstream_id`** = `Optional[StableId]`
- **`owner`** = `Optional[TaskOwner]`
- **`due`** = `Optional[TaskDue]`
- **`due_at`** = `Optional[AwareDatetime]`
- **`due_confidence`** = `Optional[float]`
- **`source`** = `Optional[str]`
- **`provenance`** = `Optional[list[EvidenceRef]]`
- **`priority`** = `Optional[TaskPriority]`
- **`sort_order`** = `Optional[int]`
- **`indent_level`** = `Optional[int]`
- **`recurrence_rule`** = `Optional[str]`
- **`recurrence_parent_id`** = `Optional[StableId]`
- **`superseded_by`** = `Optional[StableId]`
- **`exported`** = `Optional[bool]`
- **`export_date`** = `Optional[AwareDatetime]`
- **`export_platform`** = `Optional[str]`
- **`apple_reminder_id`** = `Optional[str]`

### `reconcile_due_precision(self)`

`@model_validator(mode='after')`

### `reconcile_legacy_completed(self)`

`@model_validator(mode='after')`

### `storage_payload(self) -> dict[str, Any]`

## class `ActionItemCreateRequest(CanonicalTaskCreate)`

Released-client adapter; unknown historical fields remain ignored at this route boundary.

- **`model_config`** = `ConfigDict(extra='ignore')`

## class `ActionItemUpdateRequest(CanonicalTaskUpdate)`

Released-client adapter with the desktop's explicit due-date clearing flag.

- **`model_config`** = `ConfigDict(extra='ignore')`
- **`clear_due_at`** = `bool`

### `storage_payload(self) -> dict[str, Any]`

## class `ActionItemResponse(BaseModel)`

Canonical response plus stable fields required by deployed old clients.

- **`model_config`** = `ConfigDict(extra='ignore')`
- **`id`** = `StableId`
- **`task_id`** = `Optional[StableId]`
- **`reminder_origin`** = `Optional[ReminderOrigin]`
- **`creation_receipt`** = `Optional[dict[str, Any]]`
- **`description`** = `str`
- **`status`** = `TaskStatus`
- **`completed`** = `bool`
- **`goal_id`** = `Optional[StableId]`
- **`workstream_id`** = `Optional[StableId]`
- **`owner`** = `TaskOwner`
- **`due`** = `Optional[TaskDue]`
- **`due_at`** = `Optional[datetime]`
- **`due_confidence`** = `Optional[float]`
- **`source`** = `str`
- **`provenance`** = `list[EvidenceRef]`
- **`priority`** = `Optional[TaskPriority]`
- **`sort_order`** = `int`
- **`indent_level`** = `int`
- **`recurrence_rule`** = `Optional[str]`
- **`recurrence_parent_id`** = `Optional[StableId]`
- **`created_at`** = `Optional[datetime]`
- **`updated_at`** = `Optional[datetime]`
- **`completed_at`** = `Optional[datetime]`
- **`superseded_by`** = `Optional[StableId]`
- **`conversation_id`** = `Optional[str]`
- **`is_locked`** = `bool`
- **`exported`** = `bool`
- **`export_date`** = `Optional[datetime]`
- **`export_platform`** = `Optional[str]`
- **`apple_reminder_id`** = `Optional[str]`

### `project_legacy_fields(cls, value: Any)`

`@model_validator(mode='before')` `@classmethod`

**Internal methods**

### `_naive_timestamps_are_utc(cls, value: Optional[datetime]) -> Optional[datetime]`

`@field_validator('due_at', 'created_at', 'updated_at', 'completed_at', 'export_date', mode='after')` `@classmethod`

## class `ActionItemsResponse(BaseModel)`

List envelope; ``truncated`` is set only when the request's list-read
budget ended the aggregate scan early (#11831) — such pages may not be a
complete prefix, so ``has_more`` is forced true as well.

- **`action_items`** = `list[ActionItemResponse]`
- **`has_more`** = `bool`
- **`truncated`** = `bool`

## class `ActionItemsSearchResponse(BaseModel)`

- **`action_items`** = `list[ActionItemResponse]`

## class `ConversationActionItemsResponse(BaseModel)`

- **`action_items`** = `list[ActionItemResponse]`
- **`conversation_id`** = `str`

## class `PendingSyncResponse(BaseModel)`

- **`pending_export`** = `list[ActionItemResponse]`
- **`synced_items`** = `list[ActionItemResponse]`

## class `TaskCreatePayload(BaseModel)`

Candidate task-create payload; envelope metadata is intentionally absent.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`description`** = `str`
- **`owner`** = `TaskOwner`
- **`due`** = `Optional[TaskDue]`
- **`due_at`** = `Optional[AwareDatetime]`
- **`due_confidence`** = `Optional[float]`
- **`priority`** = `Optional[TaskPriority]`
- **`recurrence_rule`** = `Optional[str]`
- **`recurrence_parent_id`** = `Optional[StableId]`

### `reconcile_due_precision(self)`

`@model_validator(mode='after')`

## class `TaskChangePayload(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`description`** = `Optional[str]`
- **`status`** = `Optional[TaskStatus]`
- **`owner`** = `Optional[TaskOwner]`
- **`due`** = `Optional[TaskDue]`
- **`due_at`** = `Optional[AwareDatetime]`
- **`due_confidence`** = `Optional[float]`
- **`priority`** = `Optional[TaskPriority]`
- **`recurrence_rule`** = `Optional[str]`
- **`recurrence_parent_id`** = `Optional[StableId]`
- **`superseded_by`** = `Optional[StableId]`

### `reconcile_due_precision(self)`

`@model_validator(mode='after')`

### `require_change(self)`

`@model_validator(mode='after')`
