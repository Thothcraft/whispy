# `utils.pusher_protocol`

<small>`utils/pusher_protocol.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/pusher_protocol.py)</small>

**`PRIVATE_CLOUD_QUEUE_MAX_SIZE`** = `20`

**`MIN_SAMPLE_RATE`** = `8000`

**`MAX_SAMPLE_RATE`** = `48000`

**`BUFFERED_AUDIO_MAX_BYTES`** = `20 * 1024 * 1024`

**`OPTIONAL_AUDIO_MAX_BYTES`** = `8 * 1024 * 1024`

**`PRIVATE_CLOUD_PENDING_MAX_CONVERSATIONS`** = `PRIVATE_CLOUD_QUEUE_MAX_SIZE`

**`AUDIO_TIMELINE_QUERY_PARAM`** = `'audio_timeline'`

**`AUDIO_TIMELINE_PROTOCOL`** = `2`

**`PUSHER_AUDIO_TIMELINE_ACK_OPCODE`** = `202`

**`PUSHER_AUDIO_CUSTODY_ACK_OPCODE`** = `203`

**`PUSHER_RECORD_CLOSE_ACK_OPCODE`** = `204`


## class `AudioBackpressure(RuntimeError)`

No custody transfer: caller/producer must retain and retry the input.

### `__init__(self, stage: str, pending: Any = None)`

## class `ByteBudget`

### `__init__(self, limit: int)`

### `reserve(self, size: int) -> bool`

### `release(self, size: int) -> None`

## class `SpeakerSampleRequest(TypedDict)`

- **`person_id`** = `str`
- **`conversation_id`** = `str`
- **`segment_ids`** = `List[str]`
- **`queued_at`** = `float`

## class `TranscriptQueueItem(TypedDict)`

- **`segments`** = `List[Dict[str, Any]]`
- **`memory_id`** = `Optional[str]`

## class `AudioBytesQueueItem(TypedDict)`

- **`type`** = `str`
- **`sample_rate`** = `int`
- **`data`** = `bytearray`

## class `PrivateCloudSpan(TypedDict)`

- **`samples`** = `int`
- **`sample_rate`** = `int`

## class `PrivateCloudChunk(TypedDict)`

- **`data`** = `bytes`
- **`conversation_id`** = `str`
- **`timestamp`** = `float`
- **`span`** = `NotRequired[PrivateCloudSpan]`
- **`timeline_generation`** = `NotRequired[int]`

## Functions

### `record_close_ack_frame() -> bytes`

### `audio_custody_ack_frame(receipt: Dict[str, Any]) -> bytes`

### `audio_timeline_ack_frame() -> bytes`

The pusher->listen v2 acknowledgment frame (opcode 202 + JSON).

### `record_queue_drop(queue_name: str, size: int = 0) -> None`

### `append_bounded(queue: Deque[_QueueItem], item: _QueueItem, queue_name: str, *, byte_budget: Optional[ByteBudget] = None, size_of: Optional[Any] = None) -> bool`

### `extend_bounded(buffer: bytearray, data: bytes, queue_name: str, byte_budget: ByteBudget) -> bool`

### `optional_flush_bytes(sample_rate: int, interval_seconds: float) -> int`

Bytes at which an optional buffer is queued for its consumer.

The configured interval (``sample_rate * seconds * 2``), capped at a quarter of the optional
budget so a long user-configured webhook interval can never strand a partial buffer below
its own threshold with the budget exhausted (e.g. 120 s at 48 kHz is 11.5 MB > 8 MB).

### `extend_optional(buffer: bytearray, data: bytes, queue_name: str, byte_budget: ByteBudget, queue: Optional[Deque['AudioBytesQueueItem']] = None) -> bool`

Buffer audio for an optional consumer; drop it instead of back-pressuring capture.

Never raises AudioBackpressure: optional app/webhook audio is best-effort and
must not close or stall the capture socket (prod 2026-11-16: a full optional
queue closed live sockets with 1011 ~180 times an hour). When the budget is
short, the oldest queued optional items are evicted first (they are the
stalest), then the new data is dropped.

### `append_optional(queue: Deque['AudioBytesQueueItem'], item: 'AudioBytesQueueItem', queue_name: str, byte_budget: ByteBudget) -> int`

Queue one optional audio item, evicting the oldest while full. Never waits or raises.

The item's bytes were already reserved by ``extend_optional``; evicted items
release theirs. Returns the number of evicted items.

### `bound_private_pending(pending: Dict[str, Dict[str, Any]], byte_budget: ByteBudget) -> None`

### `frame_header(data: bytes) -> int`

### `json_object(data: bytes) -> Dict[str, Any]`

### `pusher_session_outcome(close_code: int, *, application_failed: bool = False) -> JourneyOutcome`

Classify accepted sessions without counting normal disconnects as failures.
