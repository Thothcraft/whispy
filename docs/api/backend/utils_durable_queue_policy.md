# `utils.durable_queue_policy`

<small>`utils/durable_queue_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/durable_queue_policy.py)</small>

I/O-free durable-queue policy: outcomes, attempt budget, adopt, drain, age.

Async callers (pusher finalization) import this module instead of
``database.durable_queue`` so the async-blocker gate does not treat a pure
decision as Firestore I/O. Firestore-touching drain helpers and redrive live
in ``database.durable_queue``.

**`T`** = `TypeVar('T')`

**`_MAX_ERROR_TEXT`** = `2000`

**`_MAX_BACKOFF_EXPONENT`** = `30`


## class `OutcomeKind(str, Enum)`

- **`ACK`** = `'ack'`
- **`RETRY`** = `'retry'`
- **`REJECT`** = `'reject'`

## class `ProcessOutcome`

Decorators: `dataclass(frozen=True)`

- **`kind`** = `OutcomeKind`
- **`error_text`** = `Optional[str]`
- **`reason`** = `Optional[str]`

### `ack() -> 'ProcessOutcome'`

`@staticmethod`

### `retry(error_text: str, reason: str = 'retryable') -> 'ProcessOutcome'`

`@staticmethod`

### `reject(error_text: str, reason: str) -> 'ProcessOutcome'`

`@staticmethod`

## class `QueuePolicy`

Decorators: `dataclass(frozen=True)`

- **`max_attempts`** = `int`
- **`base_backoff_seconds`** = `float`
- **`max_backoff_seconds`** = `float`

## class `AttemptDecision`

Decorators: `dataclass(frozen=True)`

- **`terminal`** = `bool`
- **`attempt_count`** = `int`
- **`available_at`** = `Optional[datetime]`
- **`error_text`** = `str`
- **`reason`** = `str`
- **`status`** = `str`

## class `EnqueueDecision`

Decorators: `dataclass(frozen=True)`

- **`adopted`** = `bool`

## class `IsolatedResult(Generic[T])`

Decorators: `dataclass(frozen=True)`

- **`item`** = `T`
- **`outcome`** = `ProcessOutcome`
- **`raised`** = `bool`

## Functions

### `backoff_seconds(policy: QueuePolicy, attempt_count: int) -> float`

### `decide_attempt(*, attempt_count: int, outcome: ProcessOutcome, policy: QueuePolicy, now: datetime) -> AttemptDecision`

Map one failure onto retry-or-dead-letter. ``attempt_count`` includes this try.

### `adopt_on_identity(*, existing_id: Optional[str], item_id: str) -> EnqueueDecision`

Collision on a stable item id is adopted. Never raise, never key on payload.

### `ready_sort_key(*, priority: int = 0, available_at: object = None, created_at: object = None, item_id: str = '', enable_priority: bool = False) -> tuple[object, ...]`

### `oldest_ready_age_seconds(created_ats: Sequence[Optional[datetime]], *, now: datetime) -> Optional[float]`

### `drain_isolated(items: Iterable[T], process_one: Callable[[T], object]) -> List[IsolatedResult[T]]`

Process each item independently. A raised or rejected item never stops the rest.

### `async drain_isolated_async(items: Iterable[T], process_one: Callable[[T], Awaitable[object]]) -> List[IsolatedResult[T]]`

## Internal functions

### `_bound_error(text: str) -> str`
