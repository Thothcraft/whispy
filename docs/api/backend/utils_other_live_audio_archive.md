# `utils.other.live_audio_archive`

<small>`utils/other/live_audio_archive.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/live_audio_archive.py)</small>

Bounded per-owner/conversation/hour capture packs, before lossy processing.

## class `LiveAudioArchive`

### `__init__(self, host)`

### `async append(self, raw: bytes, conversation_id, timestamp: float, samples: int, channel: int = 0, decoded: bytes | None = None, source_frame: dict | None = None) -> None`

### `async retarget(self, retired: str, successor: str) -> None`

After this returns, no frame can join `retired`; its packs can be finished and sealed.

### `async flush(self, channel: int)`

### `async defer_ack(self, key: str, publish: Callable[[], Awaitable[None]]) -> None`

Release cumulative coverage only after its original audio commits.

Keep at most two snapshots for each of 32 conversations. Refusal
withholds the optional ACK (the client's WAL remains authoritative),
never a captured frame.

### `async ensure_durable(self)`

Await already scheduled window commits without flushing active packs.

Relay sends can retire their PCM copy because the original remains in
the archive. Only a complete window receipt releases client custody.

### `async close(self)`

### `async finish_recording(self, conversation_id: str) -> None`

Commit one retired binding without flushing a continuing successor.

The receiver's frame fence must already forbid further appends for this
binding. Timeout/cancellation retains every pack and its tracked commit;
neither is evidence that custody finished.

**Internal methods**

### `_admitted(self, uid: str, phase: str) -> bool`

### `_producer_kwargs(self, conversation_id)`

### `async _append(self, raw, conversation_id, timestamp, samples, channel, decoded, source_frame)`

### `_disable(self, reason: str)`

### `_start(self, pack, channel)`

### `async _retry_pending(self)`

### `async _commit(self, pack: CapturePack, channel: int)`

### `_checkpoint_pending(self, checkpoint: dict[int, int]) -> bool`

### `async _publish_ready_acks(self) -> None`

### `async _write(self, pack: CapturePack, channel: int)`
