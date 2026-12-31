# `models.entity_pages`

<small>`models/entity_pages.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/entity_pages.py)</small>

Entity pages v1: derived views; corrections enter the authoritative ledger.

## class `FactSource(BaseModel)`

- **`kind`** = `Literal['conversation', 'chat', 'screen', 'user']`
- **`label`** = `str`
- **`conversation_id`** = `Optional[str]`
- **`at`** = `Optional[datetime]`

## class `Fact(BaseModel)`

- **`fact_id`** = `str`
- **`text`** = `str`
- **`source`** = `FactSource`

## class `TaskRef(BaseModel)`

- **`task_id`** = `str`
- **`description`** = `str`
- **`owner_label`** = `Optional[str]`
- **`due_at`** = `Optional[datetime]`
- **`waiting_on`** = `Optional[str]`

## class `ConversationRef(BaseModel)`

- **`conversation_id`** = `str`
- **`title`** = `str`
- **`started_at`** = `datetime`
- **`duration_seconds`** = `int`

## class `EntityPage(BaseModel)`

- **`entity_id`** = `str`
- **`type`** = `EntityType`
- **`name`** = `str`
- **`subtitle`** = `Optional[str]`
- **`organization`** = `Optional[EntityRef]`
- **`summary`** = `Optional[str]`
- **`summary_updated_at`** = `Optional[datetime]`
- **`people`** = `list[EntityRef]`
- **`projects`** = `list[EntityRef]`
- **`facts`** = `list[Fact]`
- **`open_tasks`** = `list[TaskRef]`
- **`decisions`** = `list[Fact]`
- **`recent_conversations`** = `list[ConversationRef]`
- **`pending_question`** = `Optional[ReviewItem]`

## class `EntityCorrection(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`text`** = `str`

### `nonblank(cls, text: str) -> str`

`@field_validator('text')` `@classmethod`

## class `EntitiesResponse(BaseModel)`

- **`entities`** = `list[EntityRef]`
