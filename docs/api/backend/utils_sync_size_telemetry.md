# `utils.sync.size_telemetry`

<small>`utils/sync/size_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/size_telemetry.py)</small>

Content-free attribution scoped to one sync call and one size-backstop run.

**`_P`** = `ParamSpec('_P')`

**`_R`** = `TypeVar('_R')`


## class `_Attribution` *(internal)*

Decorators: `dataclass`

- **`job_ref`** = `str`
- **`attempt_ref`** = `str`
- **`shapes`** = `dict[str, str]`
- **`backstop`** = `bool`
- **`rollover`** = `str | None`

## Functions

### `shape_fields(payload: dict | None) -> str`

### `remember_size_payload(cid: str | None, payload: dict) -> None`

### `size_fields(payload: dict | None = None, *, cid: str | None = None, target_kind: str = 'none') -> str`

### `log_size_rollover(log: Logger, message: str, *args: object) -> None`

### `finish_size_attempt(log: Logger, *, committed: bool) -> None`

### `size_backstop_scope() -> Iterator[None]`

`@contextmanager`

### `with_size_attribution(fn: Callable[_P, _R]) -> Callable[_P, _R]`

Keep refs across synchronous ingestion without persisting them in a row.
