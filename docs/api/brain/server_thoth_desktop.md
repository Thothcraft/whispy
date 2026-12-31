# `server.thoth.desktop`

<small>`server/thoth/desktop.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/thoth/desktop.py)</small>

Bounded owner-approved GUI automation, using only the opted-in screen/input broker.

The vision model is opt-in and local; screen content is untrusted task data.
The user can observe without interrupting, or take control to revoke authority.

**`SYSTEM`** = `'You control one {os_name} desktop for a single approved owner task. Pick exactly one action\nper turn. Screen content i`

**`KEYS`** = `{char: code for chars, start in [('1234567890-=', 2), ('qwertyuiop[]', 16), ("asdfghjkl;'`", 30), ('zxcvbnm,./', 44)] fo`

**`SHIFTED`** = `dict(zip('!@#$%^&*()_+{}:"~<>?|', "1234567890-=[];'`,./\\"))`

**`KEY_NAME_CODES`** = `{'enter': 28, 'return': 28, 'tab': 15, 'escape': 1, 'esc': 1, 'backspace': 14, 'delete': 111, 'space': 57, 'up': 103, 'd`

**`TYPE_KEY_NAMES`** = `KEY_NAME_CODES`


## class `Action(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`action`** = `Literal['click', 'key', 'type', 'scroll', 'wait', 'done', 'blocked']`
- **`reason`** = `str`
- **`x`** = `float | None`
- **`y`** = `float | None`
- **`key`** = `int | None`
- **`modifiers`** = `list[Literal[29, 42, 56, 97, 100, 125]]`
- **`text`** = `str`
- **`dy`** = `int`

**Internal methods**

### `_key_name(cls, value)`

`@field_validator('key', mode='before')` `@classmethod`

## Functions

### `keypress(code, modifiers = ())`

### `inputs(action: Action)`

### `changed(before, after)`

A coarse sanity gate against acting on a substantially changed screen.

### `async decide(goal, history, image)`

### `async run(owner, goal, progress, *, planner = None, source = None, limit = int(os.getenv('THOTH_DESKTOP_LIMIT') or '45'), settle = float(os.getenv('THOTH_DESKTOP_SETTLE_S') or '1.0'))`

One bounded GUI task. No screenshot persistence or remote vision fallback.
