# `utils.observability.firestore_request_reads`

<small>`utils/observability/firestore_request_reads.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/firestore_request_reads.py)</small>

Pure request-scoped read accounting shared by ASGI and the SDK read probe.

## class `RequestReadTrace`

Decorators: `dataclass`

- **`reads`** = `float`
- **`closed`** = `bool`
- **`lock`** = `Any`
- **`components`** = `dict[str, float]`

## class `ReadComponent(StrEnum)`

- **`AUTH`** = `'auth'`
- **`INCOMPLETE`** = `'incomplete'`
- **`COMPLETED`** = `'completed'`
- **`LEGACY`** = `'legacy'`
- **`COUNT`** = `'count'`
- **`OTHER`** = `'other'`

## Functions

### `read_component(component: ReadComponent)`

`@contextmanager`

### `bind_request_read_trace(trace: RequestReadTrace)`

### `reset_request_read_trace(token: Any) -> None`

### `trace_request_reads(amount: float) -> None`
