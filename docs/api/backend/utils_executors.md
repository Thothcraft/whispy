# `utils.executors`

<small>`utils/executors.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/executors.py)</small>

Dedicated ThreadPoolExecutors for Lane 2 of the 3-lane async architecture (issue #6369).

Provides shared executors with strict separation (bulkhead pattern):
- critical_executor: auth verification, rate limiting, hard restriction checks,
  small session/code cache reads. Must never starve — gates every request.
- quiet_replay_executor: bounded quiet-check replay leaves, separate from the DB coordinator.
- db_executor: Firestore CRUD and Redis data mutations. High volume, moderate latency.
- record_barrier_executor: pusher recording custody transactions, isolated from
  integrations and webhook DB work even during Firestore retries.
- context_executor: optional context reads and fresh mount fences, four workers,
  zero queue, isolated from setup's Firestore work even after caller cancellation.
- llm_executor: persona generation, onboarding LLM, slow model-backed work. Bulkhead
  to prevent slow LLM retries from blocking DB or auth operations.
- stripe_executor: Stripe API calls (Subscription.retrieve, etc.). External network I/O
  with unpredictable latency, isolated from everything else.
- sync_executor: sync pipeline VAD/STT/segment processing.
- postprocess_executor: best-effort post-processing (memories, trends, vectors,
  action items, goals, conversation processing, webhook delivery).
- cleanup_executor: long-running account-deletion wipes (vectors, recordings,
  Firestore subcollections). Bulkheaded so bursts of account deletions cannot
  starve normal post-processing.
- erasure_executor: conversation batch purges and accepted-delete erasures
  (conversation-erasure queue), apart from account-deletion wipes.
- storage_executor: audio file precaching, GCS operations.
- pinecone_shutdown: lazy single-worker mutation settlement, isolated from
  provider calls and the event loop's default executor during termination.
- cimd_executor: hosted-MCP OAuth client-metadata (CIMD) lookups — DNS,
  connect, and body reads to arbitrary unauthenticated-supplied hosts, all
  inside one hard monotonic deadline. Bulkheaded so hostile client_id floods
  cannot starve Firestore or any shared pool.
- cimd_dns (module-local in database/mcp_client_metadata.py): the getaddrinfo
  hop inside a CIMD lookup, split out so a
  stalled resolver cannot hold a fetch worker hostage.

These replace ad-hoc ThreadPoolExecutor creation throughout the codebase,
preventing thread proliferation and providing bounded concurrency.

**`P`** = `ParamSpec('P')`

**`T`** = `TypeVar('T')`

**`_TASKS`** = `frozenset({'record_episode_finalized', 'record_moment', 'attach_conversation', 'process_with_episode_budget', 'process_c`

**`EXECUTOR_ACTIVE`** = `_gauge('omi_executor_task_active', 'Active worker tasks by bounded task kind.')`

**`EXECUTOR_QUEUED`** = `_gauge('omi_executor_task_queued', 'Queued worker tasks by bounded task kind.')`

**`EXECUTOR_MAX_WORKERS`** = `_gauge('omi_executor_max_workers', 'Configured worker capacity.', ('executor',))`

**`GATEWAY_SETTLEMENT_WORKERS`** = `8`

**`_ALL_EXECUTORS`** = `[quiet_replay_executor, critical_executor, db_executor, free_allowance_executor, read_cache_shadow_executor, record_barr`


## class `ExecutorSaturatedError(RuntimeError)`

Raised when a bounded executor has no worker or queue capacity left.

## class `MonitoredThreadPoolExecutor(ThreadPoolExecutor)`

ThreadPoolExecutor with active-task tracking and optional backpressure.

### `__init__(self, name: str, *, max_queue_size: int | None = None, wait_on_saturation: bool = False, **kwargs: Any)`

### `active_count(self) -> int`

`@property`

### `submit(self, fn: Callable[..., T], *args: Any, **kwargs: Any) -> Future[T]`

### `submit_when_available(self, fn: Callable[..., T], *args: Any, **kwargs: Any) -> Future[T]`

Queue a saturated sync submission, retried by capacity-release callbacks.

No retry thread or other feature pool is borrowed. At 64 deferred calls,
synchronous producers backpressure until an entry is admitted. Call only
from synchronous producers outside this executor, never the event loop.
Like the executor's ordinary queue this queue is process-local.

### `shutdown(self, wait: bool = True, *, cancel_futures: bool = False) -> None`

**Internal methods**

### `_release_slot(self, _future: Future[Any]) -> None`

### `_drain_deferred(self) -> None`

### `_tracked(self, fn: Callable[..., T], task: str, started: threading.Event, *args: Any, **kwargs: Any) -> T`

## class `ExecutorFutureTracker`

Session-scoped completion proof, independent of caller cancellation.

Only selected pools are shielded. Completed futures are immediately removed,
so a long-lived socket retains neither results nor upload arguments.

### `__init__(self, *pools)`

### `scope(self)`

`@contextmanager`

### `async wait(self)`

### `observe(self, executor, future)`

## Functions

### `in_db_worker() -> bool`

Identify the shared DB pool even for synchronous submissions.

### `lifecycle_executor(uid: str, *, episode: bool = False) -> MonitoredThreadPoolExecutor`

Isolate episode bookkeeping first; backpressure admitted postprocessing.

The legacy pool remains unchanged for shadow and off users. Async callers
await capacity on these pools; sync submission fails explicitly on saturation.

### `get_pinecone_shutdown_executor() -> MonitoredThreadPoolExecutor`

One shutdown worker plus one retry slot; created only when draining.

### `get_context_executor() -> MonitoredThreadPoolExecutor`

Lazy optional-read pool: four workers, no queue, true worker-lifetime slots.

### `get_rollout_executor() -> MonitoredThreadPoolExecutor`

Small isolated pool for optional cohort reads; bounded during Firestore outages.

### `after_db_call(callback: Callable[[], Coroutine[Any, Any, Any]]) -> bool`

Await post-commit IO in the async caller after its DB worker is released.

No task is detached. Cancellation leaves durable work for its retry owner.
A synchronous caller without a DB offload scope keeps its ordinary path.

### `track_executor_future(executor, future)`

Include direct metadata submissions in the same session completion proof.

### `async run_blocking(executor: ThreadPoolExecutor, fn: Callable[P, T], *args: P.args, **kwargs: P.kwargs) -> T`

Offload *fn* to *executor*, propagating ContextVars.

### `submit_with_context(executor: ThreadPoolExecutor, fn: Callable[P, T], *args: P.args, **kwargs: P.kwargs) -> Future[T]`

Submit *fn* to *executor*, propagating the current contextvars (BYOK keys, etc.).

Callers overwhelmingly discard the Future, so a raised exception would otherwise
be retained on it and never surface. The done callback logs it instead; callers
that do read the Future keep their own handling.

### `submit_with_context_retry(executor: MonitoredThreadPoolExecutor, fn: Callable[P, T], *args: P.args, **kwargs: P.kwargs) -> Future[T]`

Sync fire-and-forget admission with a bounded retry queue on saturation.

### `get_executor_metrics() -> List[Dict[str, Any]]`

Return health metrics for all named executor pools.

### `async log_executor_health(interval_seconds: int = 60, utilization_threshold_pct: float = 70.0, queue_depth_threshold: int = 100)`

Periodically log pool metrics when any pool exceeds a health threshold.

### `start_background_task(coro: Coroutine[Any, Any, Any], *, name: str) -> asyncio.Task[Any]`

Schedule *coro* as a tracked background task with exception logging.

Use this instead of bare ``asyncio.create_task()`` for production
fire-and-forget work.  Bare ``create_task`` silently drops exceptions
and can be garbage-collected if the caller doesn't keep a reference.

### `get_background_task_count() -> int`

Return the number of currently tracked background tasks.

### `async drain_background_tasks(timeout: float = 10.0) -> int`

Cancel and await all tracked background tasks at shutdown. Returns count cancelled.

### `shutdown_executors()`

Shut down all shared executors. Called at app shutdown.

## Internal functions

### `_gauge(name: str, description: str, labelnames: tuple[str, ...] = ('executor', 'task')) -> Gauge`

### `_task_label(fn, args = ()) -> str`

### `_byok_detail_code(error: BaseException) -> str | None`

Read the byok failure class off an already-mapped HTTPException detail.

Structural mirror of ``utils.llm.gateway_error_contract.byok_failure_class_of``
without importing it: this module sits below utils.byok in the import graph
(gateway_error_contract reads the BYOK contextvars), so an import here would
be circular. Only the typed conversation-processing boundary produces these
details.

### `_log_background_failure(name: str, future: 'Future[Any]') -> None`

### `_classify_byok_halt_in_context(fn: Callable[P, T]) -> Callable[P, T]`

Run *fn* and, on failure, classify a raw BYOK quota halt while the
task's propagated contextvars (validated BYOK keys) are still live.

The conversation boundary answers the same classification as a typed 429;
tagging the exception here lets the done callback log the bounded halt
without a traceback. A server-key error (no validated key in context)
stays untagged and remains a loud server fault.
