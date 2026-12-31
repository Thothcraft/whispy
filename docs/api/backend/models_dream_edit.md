# `models.dream_edit`

<small>`models/dream_edit.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/dream_edit.py)</small>

Typed edits shared by Dream planning and the Review proposal contract.

**`QUESTION_VALUE_DESCRIPTION`** = `"how much the answer changes what future agents should believe about this person's people, projects or vocabulary; trivi`

**`MEMORY_HYGIENE_KINDS`** = `frozenset({'merge_memories', 'retire_memory', 'supersede_memory'})`


## class `Strict(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`

## class `Edit(Strict)`

- **`kind`** = `Literal['spelling', 'title', 'overview', 'memory', 'merge_people', 'entity_summary', 'close_task', 'retire_task', 'merge_memories']`
- **`target`** = `str`
- **`other`** = `str`
- **`before`** = `str`
- **`after`** = `str`
- **`reason`** = `str`
- **`evidence`** = `list[str]`

### `field_semantics(self)`

`@model_validator(mode='after')`

### `conversation_summary(self)`

`@model_validator(mode='after')`

## class `Term(Strict)`

- **`kind`** = `Literal['person', 'organization', 'project', 'jargon']`
- **`spelling`** = `str`
- **`aliases`** = `list[str]`
- **`evidence`** = `list[str]`

## class `MemoryHygieneEdit(Strict)`

- **`kind`** = `Literal['retire_memory', 'supersede_memory']`
- **`target`** = `str`
- **`before`** = `str`
- **`other`** = `str`
- **`after`** = `str`
- **`effective_from`** = `str`
- **`reason`** = `str`
- **`evidence`** = `list[str]`

### `hygiene_semantics(self)`

`@model_validator(mode='after')`
