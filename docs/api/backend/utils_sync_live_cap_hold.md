# `utils.sync.live_cap_hold`

<small>`utils/sync/live_cap_hold.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/live_cap_hold.py)</small>

Bounded PCM custody at the live admission boundary, before provider replay.

Pending PCM is bounded to 15 seconds (60 with the fragment kill switch off) and supervised cleanup flushes socket tails.
A hard process kill can lose that pending PCM; only published seconds are
reported to clients. No capture bytes or encryption work block the event loop.

**`MAX_MONTHLY_BYTES`** = `96 * 1024 ** 3`

**`MAX_MONTHLY_CHUNKS`** = `3000000`

**`CHUNK_SECONDS`** = `60`

**`MAX_PENDING_SECONDS`** = `15`

**`MAX_POD_PENDING_SECONDS`** = `600`

**`WARNING_INTERVAL_SECONDS`** = `60.0`


## class `StagingDeferred(RuntimeError)`

Both staging stores are temporarily unavailable; this sink owns PCM.

## class `LiveHeldAudio`

Only unique, denied capture PCM enters this sink; replay has no append path.

### `__init__(self, host: Any) -> None`

### `append(self, data: bytes, rate: int, timestamp: float, conversation_id: str | None, channel: int = 0) -> None`

### `buffered_seconds(self) -> float`

### `async append_async(self, data: bytes, rate: int, timestamp: float, conversation_id: str | None, channel: int = 0) -> None`

### `async observe_async(self, receiver: Any, data: bytes, rate: int, start: int, admitted: bool) -> None`

### `async flush(self, *, force: bool = False, seal: bool = True, final: bool = False) -> None`

### `async seal(self, channel: int | None = None) -> None`

### `async notice(self, *, paused: bool | None = None) -> None`

### `observe(self, receiver: Any, data: bytes, rate: int, start: int, admitted: bool) -> None`

### `async run_updates(self, receiver: Any) -> None`

### `async finish_updates(self, updates: asyncio.Task | None, stop: asyncio.Event) -> bool`

### `async close(self) -> bool`

Return false if the final flush reached the storage quota with PCM still pending.

**Internal methods**

### `_warn_deferred(self, outcome: str, error: BaseException) -> None`

### `_observe_flush(self, task: asyncio.Task) -> None`

### `_append(self, data: bytes, rate: int, timestamp: float, conversation_id: str | None, channel: int) -> None`

### `async _packet_parts(self, data: bytes, rate: int)`

### `_queue(self, key: tuple[int, int, str | None]) -> None`

### `async _seal_group(self) -> None`

### `async _reserve_capacity(self, month: str) -> None`

### `async _flush(self, *, force: bool = False, seal: bool = True, final: bool = False) -> None`

### `async _finish_updates(self, updates: asyncio.Task | None, stop: asyncio.Event) -> bool`

### `async _close(self) -> bool`

## Functions

### `pod_pending_seconds() -> float`

### `fragments_enabled() -> bool`

### `reserve(uid: str, size: int, *, month: str | None = None, recovery: bool = False, reservation_id: str | None = None) -> None`

## Internal functions

### `_encode_audio(uid: str, data: bytes, rate: int, fragmented: bool) -> bytes`

### `_upload_audio(uid: str, data: bytes, rate: int, start: float, group: Publication | None, source: Publication, metadata: dict, duration: float) -> dict`

One executor leaf owns scratch until the actual upload has completed.

Cancelling the async waiter cannot run a finally that unlinks a file still
used by this thread. A queued cancelled call never creates any scratch.

### `async _publish_audio(uid: str, data: bytes, rate: int, start: float, group: Publication | None, source: Publication, metadata: dict, duration: float) -> bool`
