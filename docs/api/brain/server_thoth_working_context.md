# `server.thoth.working_context`

<small>`server/thoth/working_context.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/thoth/working_context.py)</small>

## class `Action(BaseModel)`

- **`plugin`** = `str`
- **`prompt`** = `str`

## class `WorkingContext(BaseModel)`

- **`revision`** = `int`
- **`updated_at`** = `str`
- **`current_situation`** = `dict`
- **`relevant_memories`** = `list[str]`
- **`active_goals`** = `list[str]`
- **`open_tasks`** = `list[str]`
- **`recent_findings`** = `list[str]`
- **`pending_decisions`** = `list[str]`
- **`persistent_interests`** = `list[str]`
- **`proposed_actions`** = `list[Action]`
- **`proactive_messages`** = `list[str]`
- **`evidence_references`** = `list[str]`

## class `Store`

One event-loop writer per owner. Keep synchronous transactions short, never across await.

### `__init__(self, owner, directory = None)`

### `put(self, name, data)`

### `get(self, name, default = None)`

### `persona(self)`

### `context(self)`

### `save(self, context, watermark, evidence_watermark = None)`

### `turns(self, limit = 100, offset = 0)`

### `runs(self)`

### `evidence(self, since, until)`

### `observe(self, key, source, kind, content)`
