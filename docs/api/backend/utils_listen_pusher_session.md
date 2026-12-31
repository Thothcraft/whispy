# `utils.listen_pusher_session`

<small>`utils/listen_pusher_session.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/listen_pusher_session.py)</small>

**`TARGET_SAMPLE_RATE`** = `16000`

**`AUDIO_RUN_GAP_TOLERANCE_SECONDS`** = `0.001`

**`PUSHER_EXPECTED_RESTART_CLOSE_CODES`** = `frozenset({1012})`

**`PUSHER_MAX_RECONNECT_ATTEMPTS`** = `6`

**`PUSHER_DEGRADED_COOLDOWN`** = `60.0`

**`PUSHER_RECONNECT_BASE_DELAY`** = `1.0`

**`PUSHER_RECONNECT_MAX_DELAY`** = `60.0`

**`PENDING_REQUEST_TIMEOUT`** = `120`

**`MAX_RETRIES_PER_REQUEST`** = `PROCESSING_BURST_ATTEMPTS - 1`

**`PENDING_REQUEST_RECOVERY_COOLDOWN`** = `300`

**`MAX_PROCESSING_REQUEST_ATTEMPTS`** = `1 + 2 * MAX_RETRIES_PER_REQUEST`

**`FINALIZATION_IN_FLIGHT_ERROR`** = `'job_leased'`

**`FINALIZATION_RESULT_PROTOCOL`** = `2`

**`FINALIZATION_STALE_GENERATION_ERROR`** = `'job_stale_generation'`

**`AUDIO_TIMELINE_ACK_TIMEOUT_SECONDS`** = `4.0`

**`RECORD_CLOSE_DEADLINE_SECONDS`** = `30.0`

**`RECORD_CLOSE_ATTEMPT_SECONDS`** = `5.0`


## class `PusherReconnectState(str, Enum)`

- **`CONNECTED`** = `'connected'`
- **`RECONNECT_BACKOFF`** = `'reconnect_backoff'`
- **`DEGRADED`** = `'degraded'`
- **`HALF_OPEN_PROBE`** = `'half_open_probe'`

## class `ListenPusherSessionConfig`

Decorators: `dataclass`

- **`uid`** = `str`
- **`session_id`** = `str`
- **`sample_rate`** = `int`
- **`is_multi_channel`** = `bool`
- **`language`** = `str`
- **`audio_bytes_enabled`** = `bool`
- **`max_segment_buffer_size`** = `int`
- **`max_audio_buffer_size`** = `int`
- **`max_pending_requests`** = `int`
- **`max_pending_speaker_sample_requests`** = `int`
- **`client_kind`** = `str`
- **`audio_timeline_v2`** = `bool`
- **`audio_timeline_spans`** = `bool`

## class `AudioRun`

One retained contiguous buffered audio run.

The conversation binding and the projected start of the run's first sample
are captured at acceptance time and travel with the bytes through replays
and reconnects; they are never recomputed from a later arrival. A run that
has been framed for a first send attempt freezes into an immutable
envelope: ``header_timestamp`` pins the exact opcode-101 wire timestamp,
the conversation binding is resolved, and ``uncertain`` marks a send that
raised after the frame may have been delivered. Only a negotiated
timeline socket can prove such an envelope: it is reconciled against
committed storage before any resend instead of being recombined with
newer audio or retimed. On a legacy socket a failed send keeps main's
semantics: the raw runs return to the buffer and are regrouped and retried
while the same socket stays installed (``failed_socket``); once a
replacement socket is installed they are discarded once and counted, never
replayed, because legacy storage cannot prove whether they were committed.

Decorators: `dataclass`

- **`conversation_id`** = `Optional[str]`
- **`start_wall`** = `Optional[float]`
- **`data`** = `bytes`
- **`header_timestamp`** = `Optional[float]`
- **`uncertain`** = `bool`
- **`failed_socket`** = `Any`
- **`source_runs`** = `Optional[List['AudioRun']]`
- **`binding_pinned`** = `bool`

## class `ListenPusherSessionDeps`

Decorators: `dataclass`

- **`get_current_conversation_id`** = `Callable[[], Optional[str]]`
- **`is_active`** = `Callable[[], bool]`
- **`shutdown_event`** = `asyncio.Event`
- **`get_byok_keys`** = `Callable[[], Dict[str, Any]]`
- **`on_conversation_processed`** = `Callable[[str], None]`
- **`wait_for_event`** = `Callable[[asyncio.Event, float], Awaitable[bool]]`
- **`connect_to_pusher`** = `Callable[..., Awaitable[Optional[WebSocketClientProtocol]]]`
- **`sleep`** = `Callable[[float], Awaitable[None]]`
- **`random`** = `Callable[[], float]`
- **`now`** = `Callable[[], float]`
- **`monotonic`** = `Callable[[], float]`
- **`finish_recording_audio`** = `Callable[[str], Awaitable[bool]] | None`

## class `ListenPusherSession`

### `__init__(self, config: ListenPusherSessionConfig, deps: ListenPusherSessionDeps)`

### `audio_frame(self, conversation_id: str | None)`

### `uid(self)`

`@property`

### `session_id(self)`

`@property`

### `transcript_send(self, segments: List[Dict[str, Any]]) -> None`

### `async request_conversation_processing(self, conversation_id: str, finalization_job_id: Optional[str] = None, dispatch_generation: Optional[int] = None)`

Request pusher to process a conversation through its durable lease.

### `async transcript_consume(self)`

### `audio_bytes_send(self, audio_bytes: bytes, received_at: float, *, conversation_id: Optional[str] = None, start_wall: Optional[float] = None, binding_pinned: bool = False)`

Buffer one accepted audio run with its binding and projected start.

The conversation id and the capture-projected wall time of the run's
first sample are stored at acceptance time, so audio is never bound to
whatever conversation happens to be current a second later, and a
replayed or reconnected run keeps its original position. A clipped
dropped prefix shifts the retained start by exactly the samples kept.

### `async request_recording_close(self, conversation_id: str) -> bool`

Order accepted audio before a close-only request; never run a finalizer.

### `async audio_bytes_consume(self)`

### `async pusher_receive(self)`

Receive and handle messages from pusher, with timeout-based retry for pending requests.

### `async connect(self)`

### `async close(self, code: int = 1000)`

### `is_degraded(self)`

### `async send_speaker_sample_request(self, person_id: str, conv_id: str, segment_ids: List[str])`

Send speaker sample extraction request to pusher with segment IDs.

### `is_connected(self)`

### `async pusher_heartbeat(self)`

Send periodic data-frame heartbeats to reset the GKE ILB idle timer.

### `start_degraded(self)`

Enter degraded mode and start reconnect loop after initial connect failure.

**Internal methods**

### `_buffer_pending_conversation_request(self, conversation_id: str, *, finalization_job_id: Optional[str] = None, dispatch_generation: Optional[int] = None)`

### `_processing_request_terminal(self, conversation_id: str) -> None`

### `async _transcript_flush(self)`

### `_remember_record_boundary(self, cid: str, *, accepted: bool) -> None`

### `async _send_recording_close(self, conversation_id: str) -> bool`

### `_record_close_fallback(self, reason: str, close: PendingClose | None = None) -> None`

### `async _audio_bytes_flush(self, *, lock_held: bool = False)`

### `async _flush(self)`

### `_mark_disconnected(self)`

Signal pusher disconnection and ensure one reconnect loop is running.

### `async _pusher_reconnect_loop(self)`

Single reconnect loop per session.

### `_audio_timeline_ack_check(self, message: Any) -> Optional[bool]`

Validate one received frame as the audio-timeline acknowledgment.

Shared by the connect-time wait and the ordinary receive loop: a late
ACK arriving on a suspended socket is held to exactly the same wire
contract. Returns ``None`` when the frame is not an ACK at all (short,
non-bytes, or a different opcode), otherwise whether the payload is a
supported ``audio_timeline_ack``.

### `async _await_audio_timeline_ack(self) -> bool`

Wait for the pusher's v2 acknowledgment on a fresh connection.

Must run before ``pusher_connected`` flips and before the ordinary
``pusher_receive`` task starts, so this coroutine is the only reader.
An old pusher ignores the unknown ``audio_timeline`` query parameter
and stays silent: the bounded timeout below then means v1.

### `async _resume_audio_timeline(self, sock: Any) -> None`

Accept a late audio-timeline ACK that arrived on the live socket.

Only a suspended session that negotiated a timeline on this very
socket may resume: an unsolicited ACK on the legacy fallback socket —
which never requested the capability — or on a replaced socket is
ignored, so it can never promote a connection the pusher did not
acknowledge. Resuming runs the ordinary flush, which replays the
retained runs verbatim with their pinned identity fields.

### `async _connect(self)`

## Functions

### `log_pusher_connection_closed(logger: Any, e: ConnectionClosed, message: str, *, uid: str, session_id: str) -> None`

Log one pusher WebSocket close at the severity its close code carries.

1012 (service restart) logs at INFO: it is the pusher deployment's own
rolling-update close, every buffered item replays on the replacement
socket, and the reconnect loop recovers without operator action. At ERROR
it fired once per live session per restart wave (~x342/30m for the
audio-bytes line alone during the 2026-10-09 wave) and buried the genuine
abnormal closes that share the message shape.
