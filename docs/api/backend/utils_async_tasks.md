# `utils.async_tasks`

<small>`utils/async_tasks.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/async_tasks.py)</small>

Async concurrency utilities for production WebSocket and HTTP fan-out patterns.

Implements structured concurrency primitives that replace raw asyncio.gather():
- supervise_tasks(): FIRST_COMPLETED supervisor loop for WS handlers
- drain_tasks(): timeout-bounded task cancellation
- gather_safe(): bounded fan-out with exception observability
- gather_chunked(): chunked fan-out for large coroutine lists
- create_named_task(): tracked task creation with done-callback cleanup
- wait_for_event(): interruptible sleep that wakes on shutdown event

These replace ad-hoc asyncio.gather() patterns that cause:
1. Silent exception swallowing (return_exceptions=True with no inspection)
2. Orphaned tasks on first failure (gather without sibling cancellation)
3. Unbounded fan-out (50+ concurrent outbound connections per session)

Same pattern as utils/executors.py (thread pools) and utils/http_client.py (HTTP clients):
named utilities with bounded resources, clean shutdown, and observability.

**`T`** = `TypeVar('T')`

**`_METRIC_CACHE_MODULE`** = `'utils._async_tasks_metric_cache'`

**`SUPERVISOR_EXIT_TOTAL`** = `_get_or_create_metric(Counter, 'async_supervisor_exit_total', 'Supervisor loop exits by reason', ['label', 'reason'])`

**`DRAIN_TIMEOUT_TOTAL`** = `_get_or_create_metric(Counter, 'async_drain_timeout_total', 'Task drain operations that hit timeout', ['label'])`

**`DRAIN_DURATION`** = `_get_or_create_metric(Histogram, 'async_drain_duration_seconds', 'Time spent draining tasks', ['label'], buckets=[0.1, 0`

**`GATHER_FAILURES_TOTAL`** = `_get_or_create_metric(Counter, 'async_gather_failures_total', 'Individual coroutine failures in gather_safe', ['label'])`

**`GATHER_DURATION`** = `_get_or_create_metric(Histogram, 'async_gather_duration_seconds', 'Total duration of gather_safe calls', ['label'], buck`


## class `GatherResult(Generic[T])`

Result of a single coroutine in gather_safe.

Decorators: `dataclass(slots=True)`

- **`index`** = `int`
- **`ok`** = `bool`
- **`value`** = `T | None`
- **`exception`** = `BaseException | None`
- **`cancelled`** = `bool`

## class `SupervisorResult`

Result of supervise_tasks indicating why the supervisor loop exited.

Decorators: `dataclass(slots=True)`

- **`reason`** = `str`
- **`task_name`** = `str`
- **`exception`** = `BaseException | None`

## class `WebSocketTaskSupervisor`

Session-scoped task owner for long-lived WebSocket handlers.

The supervisor centralizes the invariants each handler used to maintain by
convention: active gauge pairing, ws:{uid}:{name} task names, finite-vs-
lifetime classification, FIRST_COMPLETED supervision, and bounded drain.

### `__init__(self, *, uid: str, label: str, gauge: Any | None = None)`

### `start_session(self) -> None`

### `end_session(self) -> None`

### `create_task(self, coro: Coroutine[Any, Any, Any], *, name: str, monitor: bool = False, finite: bool = False) -> asyncio.Task[Any]`

### `create_lifetime_task(self, coro: Coroutine[Any, Any, Any], *, name: str) -> asyncio.Task[Any]`

### `create_finite_task(self, coro: Coroutine[Any, Any, Any], *, name: str) -> asyncio.Task[Any]`

### `async supervise(self, *, receive_task: asyncio.Task[Any]) -> SupervisorResult`

### `async drain_monitored(self, *, timeout: float, cancel: bool = False, deadline: float | None = None) -> int`

### `async drain_all(self, *, timeout: float, cancel: bool = True) -> int`

### `monitored_tasks(self) -> list[asyncio.Task[Any]]`

`@property`

**Internal methods**

### `_log_unhandled_exception(self, task: asyncio.Task[Any]) -> None`

## Functions

### `async supervise_tasks(*, receive_task: asyncio.Task[Any], bg_tasks: list[asyncio.Task[Any]], finite_tasks: set[asyncio.Task[Any]] | None = None, label: str) -> SupervisorResult`

Supervisor loop using asyncio.wait(FIRST_COMPLETED).

Monitors receive_task + bg_tasks. Exits when:
- receive_task completes (disconnect)
- Any task raises an exception (crash)
- A lifetime task (not in finite_tasks) completes normally (session ending)

Re-waits when a finite task completes normally.

### `async drain_tasks(tasks: Iterable[asyncio.Task[Any]], *, timeout: float = 30.0, label: str = 'drain', cancel: bool = True, deadline: float | None = None) -> int`

Cancel and wait for tasks to finish within timeout.

Returns the number of tasks that had to be force-cancelled after timeout.

### `async gather_safe(*coros: Awaitable[T], label: str, max_concurrency: int = 10, timeout: float | None = None) -> list[GatherResult[T]]`

Fan-out coroutines with bounded concurrency and exception logging.

- Semaphore limits concurrent execution
- Exceptions are logged (not silently swallowed)
- Returns GatherResult list preserving order
- Cancellation of parent propagates to all children

### `async gather_chunked(coros: Iterable[Awaitable[T]], *, chunk_size: int = 10, label: str, max_concurrency: int | None = None, timeout: float | None = None) -> list[GatherResult[T]]`

Execute coroutines in chunks with bounded concurrency.

Processes chunk_size coroutines at a time, waiting for each chunk
to complete before starting the next. Useful for large fan-outs
where even semaphore-bounded gather creates too many pending tasks.

### `async wait_for_event(event: asyncio.Event, seconds: float) -> bool`

Sleep for `seconds` but wake immediately if `event` is set.

Returns True if woken early by the event (shutdown requested),
False if the full sleep elapsed normally.

### `create_named_task(coro: Coroutine[Any, Any, Any], *, name: str, task_set: set[asyncio.Task[Any]] | None = None) -> asyncio.Task[Any]`

Create a named task with optional tracking set.

- Names the task for debugging (visible in asyncio.all_tasks())
- Adds to task_set if provided
- Registers done callback to auto-remove from task_set

## Internal functions

### `_new_metric_cache_module() -> Any`

### `_metric_cache_state() -> Any`

### `_metric_cache() -> Any`

### `_cacheable_value(value: Any) -> Any`

### `_metric_cache_key(metric_class: Any, name: str, labelnames: Any = (), **kwargs: Any) -> Any`

### `_get_or_create_metric(metric_class: Any, name: str, documentation: str, labelnames: Any = (), **kwargs: Any) -> Any`
