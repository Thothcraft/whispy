# `server.thoth.conversation`

<small>`server/thoth/conversation.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/thoth/conversation.py)</small>

## class `Turn(BaseModel)`

- **`turn_id`** = `str`
- **`source`** = `str`
- **`thread_id`** = `Literal['main']`
- **`text`** = `str`
- **`complex`** = `bool`
- **`include_context`** = `bool`
- **`context`** = `dict | None`

### `nonempty(cls, value)`

`@field_validator('text')` `@classmethod`

## class `Conversation`

### `__init__(self, runtime)`

### `recover(self)`

### `submit(self, turn, *, owner_workspace = False)`

### `interrupt(self, key = None)`

### `async wait(self, key)`

**Internal methods**

### `_finish(self, key, source, status, answer = '')`

### `async _answer(self, turn, owner_workspace = False)`
