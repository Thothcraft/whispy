# `utils.batch_pipeline.recovery_steps`

<small>`utils/batch_pipeline/recovery_steps.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/recovery_steps.py)</small>

Resume fenced recovery around provider waits without retaining an executor slot.

## class `ProviderReply`

Decorators: `dataclass(frozen=True)`

- **`value`** = `Any`
- **`error`** = `Exception | None`

### `result(self)`

## class `ProviderStep`

Decorators: `dataclass(frozen=True)`

- **`operation`** = `Callable[..., Any]`
- **`arguments`** = `tuple[Any, ...]`
- **`asynchronous`** = `Callable[..., Awaitable[Any]] | None`

## Functions

### `advance(steps, reply)`

### `run_sync(steps)`

### `async run_async(steps)`
