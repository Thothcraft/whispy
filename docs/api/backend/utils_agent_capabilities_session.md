# `utils.agent_capabilities.session`

<small>`utils/agent_capabilities/session.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/agent_capabilities/session.py)</small>

One bounded owner session on the sanctioned shaped-agent loop, staging only.

## class `Session`

Decorators: `dataclass`

- **`uid`** = `str`
- **`source`** = `Any`
- **`limits`** = `SessionLimits`
- **`seed`** = `dict`
- **`authority`** = `Literal['user', 'dream']`
- **`records`** = `EvidenceRecords`
- **`known`** = `set[str]`
- **`staged`** = `dict[str, Staged]`
- **`applied_keys`** = `set[str]`
- **`counters`** = `Counter`
- **`rejections`** = `Counter`
- **`failed_attempts`** = `set[str]`
- **`cursors`** = `dict[str, str]`
- **`finish`** = `Finish | None`
- **`read_bytes`** = `int`
- **`check_active`** = `Any`
- **`accounted_model_tokens`** = `int`
- **`unavailable`** = `dict[str, bool]`
- **`instructions`** = `str | None`
- **`question_policy`** = `Any`
- **`context_window`** = `ContextWindow | None`
- **`defect_sink`** = `Any`
- **`after_execute`** = `Any`

### `__post_init__(self)`

### `async search(self, request)`

### `async read(self, request)`

### `async propose(self, operation, *, value = 3, why_it_matters = '')`

### `async execute(self, calls)`

### `async run(self, model_turn, *, deadline_seconds, observe_turn = None)`

**Internal methods**

### `_model_records(self)`

## Functions

### `serialized_bytes(value)`

### `rejection(error) -> dict[str, Any]`

### `retry_identity(name, arguments)`
