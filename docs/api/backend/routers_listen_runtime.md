# `routers.listen.runtime`

<small>`routers/listen/runtime.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/runtime.py)</small>

Runtime coordinator for an accepted /v4/listen WebSocket.

**`PUSHER_ENABLED`** = `bool(os.getenv('HOSTED_PUSHER_API_URL'))`

**`FREEMIUM_THRESHOLD_SECONDS`** = `180`


## class `ListenSessionRuntime`

Stateful session coordinator; subcomponents only communicate through this surface.

- **`demand_telemetry`** = `DemandTelemetry | None`
- **`_demand_cohort`** = `str | None`
- **`receiver`** = `Any`
- **`SESSION_TOO_SHORT_AUDIO_SECONDS`** = `10.0`

### `__init__(self, request: ListenRequest)`

### `spawn(self, coro: Awaitable[Any], *, name: str) -> asyncio.Task[Any]`

### `async wait(self, seconds: float) -> bool`

### `async drain(self, tasks: List[asyncio.Task[Any]], *, timeout: float, label: str) -> None`

### `async asend_event(self, event: MessageEvent | CaptureCommittedEvent) -> bool`

### `send_event(self, event: MessageEvent | CaptureCommittedEvent) -> None`

### `emit_speaker_suggestion(self, speaker_id: int, person_id: str, person_name: str, segment_id: str, suggested_person_id: Optional[str] = None, *, retracted: bool = False) -> None`

### `start_live_transcription(self) -> None`

Accept the journey once the listen socket has received real audio.

### `capture_client_audio(self, audio: bytes) -> None`

### `capture_outbound_stt(self, audio: bytes) -> None`

### `capture_inbound_stt(self, segments: List[Dict[str, Any]]) -> None`

### `complete_live_transcription(self) -> None`

Record the first nonempty transcript successfully delivered to the client.

### `async refresh_mobile_batch_admission(self) -> None`

### `async run(self) -> None`

`@with_session_census('listen')`

**Internal methods**

### `_build_components(self) -> None`

### `_finish_live_transcription(self) -> None`

Terminalize an accepted attempt that never delivered a transcript.

### `_session_speech_seconds(self) -> Optional[float]`

Cumulative VAD speech seconds, or None when no gate measured speech.

The managed chain exposes the total on its session object (which also
plays the receiver's vad_gate role); the legacy path exposes it through
VADStreamingGate.get_metrics(). Multi-channel and VAD-off sessions have
no gate, so they are judged on audio span alone.

### `_session_ended_in_terminal_stt_failure(self) -> bool`

### `_session_transcript_outcome(self) -> LiveSessionTranscriptOutcome`

Classify the session for the headline SLI (what the user felt).

### `_capture_cost_routing_arm(self) -> None`

### `_record_session_transcript_outcome(self) -> None`

Emit omi_live_session_transcript_outcome_total exactly once per session.

Session-end seam: _teardown_components reaches this on every disconnect
path after STT initialization (the run() finally). Limitations, on
purpose: (1) sessions that fail admission/_bootstrap or crash before
the supervisor starts never tear down and are not counted — the same
seam the existing LiveSTTAttempt terminal uses; (2) the unit is one
accepted backend-STT WebSocket, so a client that reconnects mid
conversation counts once per socket: the runtime cannot see the prior
socket's transcripts without cross-connection state, and each
transcript-less reconnect is itself a user-felt failure. Custom-STT
sessions are skipped: their transcripts are the client's own.

### `async _admit(self) -> bool`

### `async _bootstrap(self) -> bool`

### `async _send_ping(self) -> bool`

Write one keepalive frame, owning a gone peer the same way `asend_event` does.

The client can vanish between the `client_state` read and the write, so the
keepalive is the writer that most often observes the disconnect first. That is
an ordinary end of session, not a background-task crash.

### `async _heartbeat(self) -> None`

### `async _allowance_watch(self) -> None`

### `_allowance_billable_clock(self) -> float`

### `async _record_usage_periodically(self) -> None`

### `async _refresh_credits(self, *, transcription_seconds: int = 0) -> None`

### `async _flush_usage(self, *, final: bool) -> int`

### `async _start_pusher(self) -> None`

### `_ready_event(self) -> MessageServiceStatusEvent`

Name the provider actually serving this session on the `ready` event (#11306).

The client clears its terminal-failure state on `ready`, so a bare event leaves a
fallback socket that is about to die indistinguishable from a healthy session on
the provider the user selected. `_create_stt_socket` can walk the fallback chain
(#11695, #11752), so the serving provider is only knowable once the socket exists
— resolving it any earlier is the attribution bug #11359 fixed on the
terminal-failure path, which is why this reads `_serving_provider()` here rather
than reusing a value from bootstrap.

Optional fields use `exclude_none=True`, preserving the legacy payload when absent.

### `async _run(self) -> None`

### `_supervisor_failed_transcription(self, result: Any, *, ordinary_close: bool) -> bool`

### `_ordinary_client_close(self, result: Any) -> bool`

### `async _complete_receive(self, receive_task: asyncio.Task[Any], *, deadline: float) -> None`

### `async _observe_pending_client_close(self) -> None`

### `_cap_held_at_close(self) -> bool`

### `async _teardown(self) -> None`

### `async _teardown_components(self) -> None`

## Functions

### `should_emit_plus_meter_warning(subscription: Any) -> bool`

S18: the listen threshold event is the Plus (1,500-min) meter warning only.

Basic no longer enters on-device through this event (S17). Inactive or
missing subscriptions must not emit it.

### `async run_listen_session(request: ListenRequest) -> None`

## Internal functions

### `_account_deletion_blocks_owner_persistence(uid: str) -> bool`

### `_normalize_client_conversation_id(value: Optional[str]) -> Optional[str]`
