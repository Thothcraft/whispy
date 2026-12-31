# `server.thoth.companion`

<small>`server/thoth/companion.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/thoth/companion.py)</small>

Owner workspace. Device IDs are routing labels, never credentials.

**`ACCESSORIES`** = `Literal['watch', 'necklace', 'earbuds']`

**`ENDPOINT`** = `'^[a-f0-9]{16}:[1-9][0-9]{0,2}$'`

**`ID`** = `'^[a-zA-Z0-9_-]{8,80}$'`

**`TRAINABLE`** = `('desktop.task', 'mark.submission', 'drive.upload', 'docs.create', 'sheets.create', 'pdf.create', 'room.switch', 'device`


## class `Strict(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', strict=True, str_strip_whitespace=True)`

## class `Client(Strict)`

- **`device_id`** = `str`
- **`action`** = `Literal['sync', 'join', 'rename', 'alerts', 'remove', 'handoff', 'watch', 'room', 'city', 'rehearse', 'dream', 'practice', 'preview', 'save', 'forget', 'run', 'chat', 'control', 'timeline', 'google_start', 'google_finish']`
- **`data`** = `dict`

## class `Presence(Strict)`

- **`kind`** = `Literal['phone', 'pc', 'chrome']`
- **`name`** = `str`
- **`connected`** = `list[ACCESSORIES]`

## class `Style(Strict)`

- **`face`** = `int`
- **`color`** = `str`
- **`apps`** = `int`
- **`tasks`** = `bool`
- **`reminders`** = `bool`

## class `Dream(Strict)`

- **`enabled`** = `bool`
- **`zone`** = `str`
- **`start`** = `int`
- **`end`** = `int`
- **`interval`** = `int`

### `valid_zone(cls, zone)`

`@field_validator('zone')` `@classmethod`

## class `Rehearsal(Strict)`

- **`player`** = `str`
- **`destination`** = `int`

## class `Appliance(Strict)`

- **`action`** = `Literal['list', 'open', 'close', 'power', 'read', 'level', 'rename', 'remove']`
- **`id`** = `str | None`
- **`value`** = `bool | int | None`
- **`name`** = `str | None`

## class `Block(Strict)`

- **`template`** = `str`
- **`params`** = `dict[str, str]`

## class `Lesson(Strict)`

- **`name`** = `str`
- **`blocks`** = `list[Block]`
- **`digest`** = `str`

## class `SharedPage(Strict)`

- **`title`** = `str`
- **`text`** = `str`

## Functions

### `async room(operation)`

### `async switch(spec)`

### `catalog()`

### `preview(data)`

### `async companion_step(rt, task, step)`

### `launch(rt, name, source, page = None)`

### `check_due(rt, now)`

### `async reminders(rt)`

### `snapshot(rt, devices, key, now)`

### `async dispatch(rt, req)`

## Internal functions

### `async _dispatch(rt, req)`
