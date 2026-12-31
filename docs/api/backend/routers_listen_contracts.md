# `routers.listen.contracts`

<small>`routers/listen/contracts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/contracts.py)</small>

Contracts shared by the listen WebSocket session components.

The route module owns HTTP/WebSocket admission.  This package owns the
long-lived session after the socket is accepted, so components can be tested
without importing the FastAPI router.

## class `ConversationCaptureOrigin(NamedTuple)`

One conversation's first-audio origin on the capture wall axis.

``pinnable`` is True only for a conversation admitted as v2 from its
first audio (created fresh by this v2 session). A resumed row's adopted
``started_at`` projects segment offsets but never pins the v2 marker —
that row stays legacy for its lifetime.

- **`wall`** = `float`
- **`pinnable`** = `bool`

## class `CustomSttMode(str, Enum)`

- **`disabled`** = `'disabled'`
- **`enabled`** = `'enabled'`

## class `ListenRequest`

Decorators: `dataclass(frozen=True)`

- **`websocket`** = `Any`
- **`uid`** = `str`
- **`language`** = `str`
- **`sample_rate`** = `int`
- **`codec`** = `str`
- **`channels`** = `int`
- **`include_speech_profile`** = `bool`
- **`stt_service`** = `Optional[str]`
- **`conversation_timeout`** = `int`
- **`source`** = `Optional[str]`
- **`custom_stt_mode`** = `CustomSttMode`
- **`onboarding_mode`** = `bool`
- **`speaker_auto_assign_enabled`** = `bool`
- **`create_speakers`** = `bool`
- **`vad_gate_override`** = `Optional[str]`
- **`call_id`** = `Optional[str]`
- **`client_conversation_id`** = `Optional[str]`
- **`conversation_role`** = `str`
- **`client_device_context`** = `Optional[ClientDeviceContext]`
- **`owner_persistence_blocked`** = `asyncio.Event`
- **`geolocation`** = `Optional[Geolocation]`
- **`speech_profile_redo`** = `bool`
- **`screen_evidence_pass`** = `bool`
- **`local_preview`** = `bool`

## class `ListenSessionState`

Decorators: `dataclass`

- **`active`** = `bool`
- **`close_code`** = `int`
- **`ws_close_initiator`** = `Optional[str]`
- **`ws_close_code`** = `Optional[int]`
- **`ws_close_observed_at`** = `Optional[float]`
- **`stt_terminal_failure`** = `bool`
- **`stt_cap_admission`** = `Any`
- **`shutdown_event`** = `asyncio.Event`
- **`audio_ring_buffer`** = `Any`
- **`speaker_id_enabled`** = `bool`
- **`speaker_id_done`** = `asyncio.Event`
- **`speaker_map_dirty`** = `bool`
- **`speaker_map_version`** = `int`
- **`first_audio_byte_timestamp`** = `Optional[float]`
- **`capture_timeline`** = `Any`
- **`source_position_map`** = `Any`
- **`capture_timeline_v2`** = `bool`
- **`capture_timeline_spans`** = `bool`
- **`conversation_capture_origins`** = `Dict[str, 'ConversationCaptureOrigin']`
- **`conversations_awaiting_capture_origin`** = `set`
- **`conversations_legacy_locked`** = `set`
- **`conversation_sample_ranges`** = `Any`
- **`live_transcription_attempt`** = `Any`
- **`client_live_transcription_attempt`** = `Any`
- **`live_transcription_failed`** = `bool`
- **`live_transcript_delivered`** = `bool`
- **`last_usage_record_timestamp`** = `Optional[float]`
- **`words_transcribed_since_last_record`** = `int`
- **`last_transcript_time`** = `Optional[float]`
- **`current_conversation_id`** = `Optional[str]`
- **`freemium_threshold_sent`** = `bool`
- **`remaining_seconds_cache`** = `Optional[int]`
- **`remaining_seconds_cache_ts`** = `float`
- **`remaining_seconds_cache_initialized`** = `bool`
- **`fair_use_last_check_ts`** = `float`
- **`fair_use_dg_budget_exhausted`** = `bool`
- **`fair_use_track_dg_usage`** = `bool`
- **`fair_use_plan`** = `Optional[Any]`
- **`dg_usage_ms_pending`** = `int`
- **`last_audio_received_time`** = `Optional[float]`
- **`last_audio_resume_time`** = `Optional[float]`
- **`last_activity_time`** = `Optional[float]`
- **`finalization_reason`** = `Optional[str]`
- **`realtime_demand`** = `RealtimeDemandTracker`
- **`listen_policy`** = `ListenSessionPolicy | None`
- **`policy_source`** = `str | None`

## class `ListenLimits`

Decorators: `dataclass(frozen=True)`

- **`max_segment_buffer_size`** = `int`
- **`max_photo_buffer_size`** = `int`
- **`max_audio_buffer_size`** = `int`
- **`max_pending_requests`** = `int`
- **`max_pending_speaker_sample_requests`** = `int`
- **`max_image_chunks`** = `int`
- **`image_chunk_ttl`** = `float`
- **`image_chunk_cleanup_interval`** = `float`
- **`image_chunk_cleanup_min_size`** = `int`
- **`ring_buffer_duration`** = `float`
- **`speaker_id_min_audio`** = `float`
- **`credits_refresh_seconds`** = `int`
- **`ws_receive_timeout`** = `float`
- **`bg_drain_timeout`** = `float`

## Functions

### `persisted_started_seconds(started_at: Any) -> Optional[float]`

Wall seconds for a persisted ``started_at`` (datetime, number, or ISO string).

Firestore rows may carry any of the three; an unparseable value returns
None so callers fail closed instead of crash-looping on ``.timestamp()``.
