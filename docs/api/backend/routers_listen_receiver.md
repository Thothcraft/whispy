# `routers.listen.receiver`

<small>`routers/listen/receiver.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/receiver.py)</small>

Inbound listen WebSocket frames, audio decoding, and image assembly.

**`STT_DEATH_POLL_INTERVAL_SECONDS`** = `1.0`

**`SHUTDOWN_CLEANUP_SECONDS`** = `2.0`

**`OPUS_MAX_FRAME_MS`** = `120`

**`DECODE_FAILURE_STREAK_ALERT`** = `50`

**`CAPTURE_RANGE_RETENTION_SECONDS`** = `120.0`

**`CAPTURE_RANGE_MAX_RUNS`** = `512`


## class `_RecordingSTTSocket` *(internal)*

Account for direct sends while preserving the provider socket's state and API.

### `__init__(self, raw: Any, epoch: ProviderEpochTranslator)`

### `__getattr__(self, name: str) -> Any`

### `send(self, data: bytes, start_sample: Optional[int] = None) -> bool`

## class `ListenReceiver(ReplayFilterMixin)`

### `__init__(self, host: Any, channel_configs: List[ChannelConfig], channel_id_to_index: Dict[int, int])`

### `edge_shadow_tap(self) -> Any`

A tap for a newly built VAD gate when the session is mirrored (D2), else None.

### `initialize_decoders(self) -> None`

### `async initialize_stt(self) -> bool`

### `ensure_live_demand_routing(self) -> Any`

Start demand routing once a stream exists; idempotent for deferred and cap-paused starts.

### `note_deferred_stream_opened(self) -> None`

Count a deferred session's stream once, whether it opened on audio or on cap recovery.

### `delivery_active(self) -> bool`

### `async finish_recording_audio(self, conversation_id: str) -> bool`

Join dequeued frames and the original archive before relay close.

Retirement and reservation checks never yield. Later frames use explicit
unlinked custody while successor persistence is delayed or fails.

### `async receive_data(self) -> None`

### `async flush_multi_channel_tail(self) -> None`

### `finish(self) -> None`

### `clear(self) -> None`

**Internal methods**

### `_owner_for_sample(self, sample: int) -> Optional[str]`

The conversation that owned a capture sample at acceptance time.

### `_proven_send_owner(self, start_sample: int, length: int) -> Optional[str]`

Require one recorded owner across every sample in the sent span.

### `_note_accepted_frame(self, start_sample: int, end_sample: int, *, conversation_id: str | None = None, binding_pinned: bool = False) -> None`

Record ownership and pin the conversation's first-audio origin.

### `_write_ring_buffer_frame(self, decoded: bytes, now: float, start_sample: int) -> None`

Position one accepted decoded frame in the speaker-ID ring buffer.

v2 speaker queries project capture samples onto the wall axis
(``started_at + capture offset``) for the whole recording, so a v2
session keeps ``write_positioned`` even when the kill switch is off:
arrival-timestamped spans under capture-clock queries would feed every
speaker window the wrong bytes for the entire session, not just one
buffer length. The switch may only revert the legacy (clock-only)
session, whose matcher formula is ``first_audio + provider time``.

### `_enqueue_translated_segments(self, segments: List[Dict[str, Any]], provider: Optional[str] = None, speaker_epoch: Optional[SpeakerProviderEpoch] = None) -> None`

Owner-resolve epoch-translated segments before they enter the buffer.

Segments arrive with absolute projected wall start/end plus the private
capture sample interval the translator mapped them onto. The owner is
resolved from that capture span, never from current_conversation_id at
callback time. A segment straddling two recording generations has no
provable audio owner: without word-to-audio alignment its text cannot be split, and
assigning its audio window to one conversation would guess. Its text
is retained as explicitly unplaced under its provider SEND owner.

### `_fallback_unplaced(self, segment: Dict[str, Any], kept: List[Dict[str, Any]], outcome: str) -> None`

### `_unplaced_owner(self, proven_owner: Optional[str]) -> Optional[str]`

### `_enqueue_clock_positioned_segments(self, segments: List[Dict[str, Any]], provider: Optional[str] = None, speaker_epoch: Optional[SpeakerProviderEpoch] = None) -> None`

Attach a private capture window for speaker ID in clock-only mode.

Transcript times stay provider-native; the window survives failover.
LIVE_SPEAKER_CAPTURE_CLOCK=false restores legacy speaker-ID timing.

### `_run_on_listen_loop(self, action, segments: List[Dict[str, Any]]) -> None`

Run a provider callback on the listen event loop.

Deepgram's SDK invokes its message handlers on its own thread; every
other provider's receive loop is an asyncio task on this loop. Timeline
and send-map state is unsynchronized, so an off-loop caller defers
here instead of mutating it concurrently; ``call_soon_threadsafe``
preserves cross-thread FIFO order.

Every action runs on a copy of the provider dictionaries. Failures
count as batch events and v2 retains the original text as unplaced.

### `async _persist_after_loop_close(self, run: Any) -> None`

### `_enqueue_epoch_segments(self, segments: List[Dict[str, Any]], provider: Optional[str] = None, speaker_epoch: Optional[SpeakerProviderEpoch] = None) -> None`

Owner-resolve epoch-translated segments by the pinned persistence mode.

The managed live chain routes its callbacks through here so it uses
the same enqueue the receiver's own callbacks chose: v2 owner-fencing
when admitted, clock-only (legacy pipeline, capture window attached)
when not.

### `_record_elapsed_validation(provider: str, interval: Optional[Tuple[int, int]], gate: Any) -> None`

`@staticmethod`

### `_build_stt_callbacks(self) -> Tuple[Any, Any, Optional[ProviderEpochTranslator]]`

Fresh legacy callbacks bound to one provider stream's epoch (see stt_callbacks.build_stt_callbacks).

### `_loop_hop(self, callback)`

Bind a provider callback to the listen loop (see `_run_on_listen_loop`).

### `_capture(self, method: str, *args: Any) -> None`

Keep optional dev capture out of the production audio failure domain.

### `_record_decode_failure(self, codec: str, error: BaseException, payload_len: int, channel: Optional[int] = None) -> None`

Report an undecodable audio frame with enough detail to act on it.

Dropping the frame keeps the socket alive, so an undecodable stream is a fail-open
branch. Count every rejected frame, but log only the first failure and one event when
the streak proves the whole stream is failing.

### `_serving_provider(self) -> str`

Read the actual provider after connection fallback, never the initial selection.

### `_enqueue_stt_segments(self, segments: List[Dict[str, Any]], provider: Optional[str] = None, speaker_epoch: Optional[SpeakerProviderEpoch] = None) -> None`

Persist the provider epoch before local speaker numbers enter the conversation.

### `_settle_pending_live_failover_failure(self, socket: Any = None, *, continuing: bool = False) -> None`

### `_record_cloud_live_saved_seconds(self, request: Any, decoded_audio_bytes: int) -> None`

### `_emit_realtime_demand(self, request: Any, decoded_audio_bytes: int) -> None`

Report who could have watched this session live. Telemetry only; never raises.

### `_telemetry_platform(self) -> Any`

Platform label for listen funnel counters; never part of the audio failure domain.

### `_note_audio_activity(self) -> None`

Renew the recovery fence from the accepted-frame path.

### `_mark_first_audio(self, now: float) -> None`

Record the funnel's first-audio transition once a frame was accepted.

Called only after a frame passed channel-prefix validation and decoding,
so a session of purely unknown-prefix or undecodable frames stays at zero
audio and can still surface as a no-audio teardown. Reads defensively:
funnel telemetry never belongs to the audio failure domain.

### `async _create_stt_socket(self, callback: Any, sample_rate: int, modulate_callback: Any = None, epoch: Optional[ProviderEpochTranslator] = None, same_provider: bool = False, replay_start_sample: int = 0) -> Any`

### `async _connect_stt_socket(self, callback: Any, sample_rate: int, modulate_callback: Any = None, epoch: Optional[ProviderEpochTranslator] = None, same_provider: bool = False, replay_start_sample: int = 0) -> Any`

### `async _drain_stt_sockets(self) -> None`

### `_release_drained_sockets(self) -> None`

### `_wrap_legacy_stt_socket(self, raw: Any, epoch: Optional[ProviderEpochTranslator]) -> Any`

Keep send accounting when VAD is disabled or fails to initialize.

### `_record_selected_epoch(self, epoch: Optional[ProviderEpochTranslator], socket: Any) -> None`

### `async _initialize_stt(self) -> bool`

### `async _switch_live_demand(self, lane: str) -> bool`

### `async _open_deferred_stream(self) -> bool`

Audio reached a deferred session: open the provider stream it would have had.

### `async _failover_stt_socket(self) -> bool`

Serialize monitor/send-path failover so only one replacement is adopted.

### `_attempted_identity(self, socket: Any, service: Any) -> str`

Remember the identity a real dial carried, for harness fakes that
bypass the chain's attempt seam.

### `_shutdown_budget(self) -> float | None`

### `_recovery_write_budget(self) -> float | None`

Single-write bound inputs: remaining episode, and remaining live
residence of the oldest queued tail packet when one is held.

### `async _pump_replacement(self, raw: Any, epoch: Any, hop: Any, replay: tuple[tuple[int, bytes], ...], ring: Any, previous: Any, *, sample_rate: int, limits: Any, dead_provider: str) -> bool`

Pump cross-provider replay and adoption: candidate binding, opt-in
writer pacing, the paced prefix under the 20s wall (enqueues and frozen
writes share it), tail transfer, then adoption.

### `_release_stt_session_failures(self, serving_provider: str) -> None`

Drop the current provider from this session's recovery exclusions.

A hop the receiver actually adopted is new evidence that the provider
serves: its family dialled, connected, and passed the serving gate
after this session condemned it. Keeping it failed would pair the
controller ledger with a receiver-side veto and exhaust the walk on
the next ordinary death. Other providers keep their session exclusion
unless replay overflow alone excluded them; the provider-level circuit
breaker still owns cross-session health.

### `async _reject_candidate(self, raw: Any, epoch: Any, hop: Any, previous: Any) -> None`

Release an unadopted replacement and keep walking the episode.

### `async _rebuild_stt_socket_locked(self, *, idle_reopen: bool = False) -> bool`

### `async _monitor_stt_death(self) -> None`

Terminate the client session promptly when the provider STT socket dies.

The receive loop only observes provider death while flushing a client
audio buffer (``_flush_stt_buffer`` → ``live_stt_socket_is_dead``), so a
clean upstream close with no further client audio could hold the mobile
socket in the "Listening" state until the 300s ``ws_receive_timeout``.
This frame-independent poll drives the same idempotent terminal path
(``stt_failed`` + WebSocket 1011) as soon as the death latch flips (#10028).

### `_cleanup_expired_image_chunks(self) -> None`

### `async _process_photo(self, image_b64: str, temporary_id: str) -> None`

### `async _handle_image_chunk(self, payload: Dict[str, Any]) -> None`

### `_observe_cap_capture(self, data, rate, start, admitted)`

### `async _cap_hold_updates(self)`

### `async _emit_stt_cap_live_held(self) -> None`

### `async _flush_stt_buffer(self, buffer: bytearray, *, force: bool = False) -> None`

### `async _recover_ingested_audio(self) -> None`

### `async _handle_multi_channel_audio(self, data: bytes, now: float | None = None, source_claim: dict | None = None) -> int`

### `async _handle_text(self, message: str) -> None`

### `async _expire_translation_demand(self, expires_at: float) -> None`

### `async _handle_speaker_assigned(self, payload: Dict[str, Any]) -> None`

### `async _bounded_teardown(self, buffer: bytearray, decoded_audio_bytes: int) -> None`

### `async _abort_shutdown_transports(self, bound: float) -> None`

### `async _teardown_body(self, buffer: bytearray, decoded_audio_bytes: int) -> None`

## Functions

### `mark_listen_internal_error(state: Any) -> None`

Close the listen socket when a turn raised after audio was not staged.

Published fragments and encrypted journals keep custody with redrive.
Retained PCM stays live through transient failures. This path remains for
failures where the receiver cannot retain or durably hand off more audio.

### `opus_decode_capacity(sample_rate: int) -> int`

Samples to hand `Decoder.decode` as its output-buffer size.

Opus packets are self-describing: `frame_size` is only the capacity of the buffer the
decoder writes into, and it never emits more samples than the packet actually holds, so
a 10 ms frame still decodes to 10 ms under a larger buffer. Sizing it to the negotiated
frame duration instead made libopus answer `buffer too small` for every longer frame a
client sent, and the receiver dropped the whole session's audio one frame at a time.

## Internal functions

### `_get_opuslib() -> Any`

### `_get_lc3() -> Any`

### `_strip_capture_word_ranges(segments: List[Dict[str, Any]]) -> None`
