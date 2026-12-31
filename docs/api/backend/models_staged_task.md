# `models.staged_task`

<small>`models/staged_task.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/staged_task.py)</small>

Staged tasks — AI-generated tasks awaiting user promotion to action items.

Response wire shapes for /v1/staged-tasks*. Source of truth for the staged-task
response schema; routers/database construct dicts matching these fields.

Collection: users/{uid}/staged_tasks.

## class `StagedTask(BaseModel)`

A single staged task awaiting promotion to an action item.

- **`id`** = `str`
- **`description`** = `str`
- **`completed`** = `bool`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`
- **`due_at`** = `Optional[datetime]`
- **`source`** = `Optional[str]`
- **`priority`** = `Optional[str]`
- **`metadata`** = `Optional[str]`
- **`category`** = `Optional[str]`
- **`relevance_score`** = `Optional[int]`

## class `StagedTaskListResponse(BaseModel)`

Paginated list of staged tasks.

- **`items`** = `list[StagedTask]`
- **`has_more`** = `bool`

## class `PromoteStagedTaskResponse(BaseModel)`

Outcome of promoting the top-relevance staged task to an action item.

- **`promoted`** = `bool`
- **`reason`** = `Optional[str]`
- **`promoted_task`** = `Optional[dict]`

## class `MigrateConversationItemsResponse(BaseModel)`

Compatibility response for the retired conversation migration route.

The released ``migrated``/``deleted`` fields stay response-compatible for
older desktop clients; the route now reports restoration of explicitly
marked legacy rows instead of moving live action items.

- **`status`** = `str`
- **`migrated`** = `int`
- **`deleted`** = `int`
- **`restored`** = `int`
- **`skipped_existing`** = `int`
- **`has_more`** = `bool`
- **`next_cursor`** = `Optional[str]`

## class `RestoreLegacyConversationItemsResponse(BaseModel)`

Outcome of the safe action-items recovery endpoint.

- **`status`** = `str`
- **`restored`** = `int`
- **`skipped_existing`** = `int`
- **`has_more`** = `bool`
- **`next_cursor`** = `Optional[str]`
