# `utils.batch_pipeline.projection_prefetch`

<small>`utils/batch_pipeline/projection_prefetch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_prefetch.py)</small>

Read-ahead of an owner chain's immutable per-row inputs.

Once a row is in the result log its successor link, job binding, result payload
and audio manifest never change, so they can be read while earlier rows commit.
Receipt state is mutable and is never taken from here: the walk reads it fresh,
and the assignment transaction rereads everything it fences on. A miss or a
failed load falls back to the walk's own read; a load still running at the step
deadline ends the step instead. So read-ahead can only make a walk faster,
never change what it persists.

**`PREFETCH_WAIT_SECONDS`** = `30.0`

**`EMPTY_OUTCOMES`** = `frozenset({'silence', 'no_recoverable_speech'})`

**`NOT_READY`** = `object()`

**`NATIVE_AUDIO_PREFETCH`** = `Counter('omi_batch_projection_native_audio_prefetch_total', 'Native audio read-ahead lifecycle, including candidates def`


## class `NativeAudioPrefetch`

One candidate and its optional assignment-time load, owned by one step at a time.

### `__init__(self, executor = None) -> None`

### `settle(self, outcome: Literal['consumed', 'abandoned']) -> None`

### `context(self, fetch_audio: Callable[[WorkItem], bytes], item: WorkItem, deadline: float | None) -> dict[str, Any]`

## class `NativeAudioPending(Exception)`

The assigned row still needs its verified context on a later step.

## class `Prefetched`

Decorators: `dataclass(frozen=True)`

- **`job`** = `dict[str, Any]`
- **`binding`** = `ProjectionBinding`
- **`payload`** = `dict[str, Any] | None`
- **`manifest`** = `dict[str, Any] | None`
- **`native_audio`** = `NativeAudioPrefetch | None`

### `settle_audio(self, outcome: Literal['consumed', 'abandoned']) -> None`

### `abandon_audio(self) -> None`

## class `ChainPrefetch`

Keeps up to ``depth`` successors of the walk's position loading.

Runs on the storage pool: every task is a leaf read and nothing here waits
on another pool. The walk thread waits only on these leaf futures.

### `__init__(self, projector: Projector, key: str, depth: int, *, executor = None)`

### `successor(self, previous: str | None) -> str | None`

A link already read ahead (append-only, so never stale), else None.

### `advance(self, previous: str | None) -> None`

The walk is about to take ``previous``'s successor: keep the window full.

### `take(self, segment_id: str, timeout: float = PREFETCH_WAIT_SECONDS) -> Prefetched | object | None`

The row's inputs; None means read inline; NOT_READY means still loading.

A load still running at ``timeout`` stays queued for the next step: a
slow read is never repeated inline on the walk's pool slot. Only a
failed load is read inline. The storage calls carry their own
timeouts, and a drain turn starts a fresh read-ahead.

### `close(self) -> None`

### `defer(self, segment_id: str, inputs: Prefetched) -> bool`

Keep a claimed row's in-flight manifest read across step boundaries.

**Internal methods**

### `_scout(self, cursor: str | None, count: int) -> None`

### `_load(self, segment_id: str) -> Prefetched`

## Internal functions

### `_read_manifest(fetch_audio: Callable[[WorkItem], bytes], item: WorkItem) -> dict[str, Any]`

### `_abandon_future(future: Future) -> None`
