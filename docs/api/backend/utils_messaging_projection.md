# `utils.messaging.projection`

<small>`utils/messaging/projection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/projection.py)</small>

One immutable manifest supplies both advertisement and execution authority.

## class `ToolProjection`

Decorators: `dataclass(frozen=True)`

- **`registry`** = `Mapping[str, Any]`
- **`principal`** = `Principal`

### `build(cls, core, surface, entitled, *, device_names = (), live_devices = False, principal, excluded_names = ())`

`@classmethod`

### `authorize(self, uid, name)`

## class `SurfaceRuntime`

Decorators: `dataclass(frozen=True)`

- **`surface`** = `str`
- **`skill`** = `str`
- **`principal`** = `Principal`
- **`tools`** = `tuple[Any, ...]`
- **`evidence`** = `tuple[dict, ...]`
- **`link_id`** = `str | None`
- **`session_id`** = `str | None`
- **`guard`** = `Any`
- **`persist`** = `Any`
- **`action_receipts`** = `list[ActionReceipt] | None`
- **`turn_id`** = `str | None`
- **`request_at`** = `datetime | None`
- **`withhold_private_memories`** = `bool`
- **`channel`** = `str | None`

## Functions

### `project_runtime_tools(runtime, core, device, entitled, device_names)`
