# `server.thoth.persona`

<small>`server/thoth/persona.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/thoth/persona.py)</small>

## class `Persona(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`name`** = `str`
- **`voice`** = `str`
- **`style`** = `str`
- **`preferences`** = `list[str]`
- **`proactivity`** = `Literal['off', 'important', 'regular']`
- **`interests`** = `list[str]`
- **`interruption`** = `bool`
- **`memory_read`** = `bool`
- **`memory_write`** = `bool`
- **`autonomy`** = `list[Literal['timeline', 'interests', 'files', 'embeddings']]`
- **`notify`** = `Literal['active', 'desktop', 'mobile', 'browser', 'none']`

### `clean(cls, values)`

`@field_validator('preferences', 'interests')` `@classmethod`

### `prompt(self)`
