# `routers.pusher`

<small>`routers/pusher.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/pusher.py)</small>

The /v1/trigger/listen WebSocket: binary device-audio ingestion, live STT and
speaker dispatch, and record-barrier custody for realtime capture.

Each long-lived connection supervises several concurrent tasks under a strict
executor-pool discipline (workers are leaf operations; coordinators never share
a pool with their children), and uncommitted audio is never dropped -- durable
receipts and backpressure own the handoff. backend/docs/listen_pusher_pipeline.mdx
owns the wire and finalization contract this file implements.

**`MAX_PCM_WINDOW_FRAMES`** = `4096`

**`SPEAKER_SAMPLE_PROCESS_INTERVAL`** = `15.0`

**`SPEAKER_SAMPLE_MIN_AGE`** = `120.0`

**`PRIVATE_CLOUD_SYNC_PROCESS_INTERVAL`** = `1.0`

**`PRIVATE_CLOUD_CHUNK_DURATION`** = `60.0`

**`PRIVATE_CLOUD_BATCH_MAX_AGE`** = `60.0`

**`PRIVATE_CLOUD_SYNC_MAX_RETRIES`** = `3`

**`PROJECTION_RETRY_BUDGET`** = `2`

**`SPEAKER_SAMPLE_QUEUE_WARN_SIZE`** = `100`

**`V2_FLUSHED_RUN_LEDGER_SIZE`** = `64`

**`TRANSCRIPT_QUEUE_FLUSH_INTERVAL`** = `1.0`

**`TRANSCRIPT_QUEUE_WARN_SIZE`** = `50`

**`AUDIO_BYTES_QUEUE_WARN_SIZE`** = `20`

**`WS_RECEIVE_TIMEOUT`** = `300.0`

**`BG_DRAIN_TIMEOUT`** = `30.0`

**`RECORD_INLINE_FINISH_TIMEOUT`** = `20.0`


## Functions

### `async websocket_endpoint_trigger(websocket: WebSocket, uid: str, sample_rate: int = 8000, client_kind: str = 'unknown', audio_timeline: Optional[int] = None, audio_custody: Optional[int] = None, record_close_protocol: Optional[int] = None) -> None`

`@router.websocket('/v1/trigger/listen')` `@with_session_census('pusher')`

## Internal functions

### `_record_pcm_error(reason: PusherPcmErrorReason, error: Exception) -> None`

Bounded telemetry must never interfere with custody or socket survival.

### `_parse_finalization_result_protocol(value: Any) -> int`

Return the result capability, defaulting callers to the legacy wire contract.

### `_projection_raising_frame(exc: BaseException) -> str`

Innermost raising frame name, for RCA attribution of projection failures.

Only the code object's name is ever returned — the exception message and
args can carry user-identifying object paths and must not reach logs.

### `_projection_grpc_code(exc: BaseException) -> str`

Only the SDK's closed gRPC status enum; never message/metadata/reason text.

### `_projection_wait_bound_enabled() -> bool`

Emergency rollback of the capacity deadline only; custody ownership stays.

### `_ack_peer_departed(exc: Exception, websocket: Any) -> bool`

### `async _dispatch_transcript_item(uid: str, segments: List[Dict[str, Any]], memory_id: Optional[str], client_kind: ClientKind = 'unknown') -> None`

### `_queue_speaker_sample_request(data: bytes, speaker_sample_queue: 'Deque[SpeakerSampleRequest]', uid: str) -> None`

Parse and queue an opcode-105 speaker sample request; malformed frames raise.

### `async _commit_durable_audio_window(*, uid: str, payload: bytes, frames: List[Dict[str, Any]], conversation_id: Optional[str], start: Optional[float], sample_rate: int, custody_root: str, protection_level: Optional[str], audio_custody: Optional[int], timeline_v2: bool, websocket: Any, durable_queue: RecordProjectionQueue, budget: ByteBudget, queue_wait_timeout: float | None, on_committed: Optional[Callable[[], None]] = None, framed: bool = False, tail: bool = False) -> Optional[AudioReceipt]`

Commit one immutable media+manifest pair for a buffered audio window.

The per-message path this replaces wrote a custody pair per opcode-101
frame; at the ~0.5-1 s message cadence that was ~15-18M GCS writes/day
fleet-wide. Windows ride the same flush boundaries the batched .batch.enc
path always used (60 s of audio, conversation switch, discontinuity,
process request, shutdown), so a receipt still exists only after both
immutable objects commit and nothing acknowledged is ever uncommitted.
An audio ACK still requires both remote objects; a failed commit leaves
the producer unacknowledged. Returns None when there is no window to
commit.

### `async _websocket_util_trigger(websocket: WebSocket, uid: str, sample_rate: int = 8000, client_kind: str = 'unknown', audio_timeline: Optional[int] = None, audio_custody: Optional[int] = None, record_close_protocol: Optional[int] = None) -> None`

### `async _run_websocket_util_trigger(websocket: WebSocket, uid: str, sample_rate: int, client_kind: str, audio_timeline: Optional[int], audio_custody: Optional[int], *, observation: SocketObservation, record_close_protocol: Optional[int] = None) -> None`
