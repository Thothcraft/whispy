# `utils.transcribe_decisions`

<small>`utils/transcribe_decisions.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/transcribe_decisions.py)</small>

**`MAX_CONVERSATION_TIMEOUT_SECONDS`** = `conversation_continuity.MAX_CONVERSATION_TIMEOUT_SECONDS`

**`MIN_CONVERSATION_TIMEOUT_SECONDS`** = `conversation_continuity.DEFAULT_GAP_SECONDS`

**`TARGET_SAMPLE_RATE`** = `16000`

**`USER_SELF_PERSON_ID`** = `'user'`

**`PHOTO_CAPABLE_SOURCE_VALUES`** = `frozenset({'openglass', 'rayban_meta'})`

**`OPUS_SUPPORTED_SAMPLE_RATES`** = `frozenset({8000, 12000, 16000, 24000, 48000})`

**`SUPPORTED_SAMPLE_RATES`** = `frozenset({8000, 11025, 12000, 16000, 22050, 24000, 32000, 44100, 48000})`

**`LANGUAGE_SENTINELS`** = `frozenset({'multi', 'auto'})`


## class `ConversationLifecycleAction(str, Enum)`

- **`continue_current`** = `'continue_current'`
- **`create_new`** = `'create_new'`
- **`process_and_create_new`** = `'process_and_create_new'`

## class `RecordingSessionReconnectAction(str, Enum)`

- **`resume_current`** = `'resume_current'`
- **`replay_terminal_and_rollover`** = `'replay_terminal_and_rollover'`
- **`suppress_discarded_and_rollover`** = `'suppress_discarded_and_rollover'`

## class `CodecFrameDecision`

Decorators: `dataclass(frozen=True)`

- **`codec`** = `str`
- **`lc3_chunk_size`** = `Optional[int]`
- **`lc3_frame_duration_us`** = `Optional[int]`

## class `SttBufferFlushDecision`

Decorators: `dataclass(frozen=True)`

- **`should_flush`** = `bool`
- **`socket_dead`** = `bool`
- **`send_to_stt`** = `bool`
- **`dg_usage_ms`** = `int`

## class `MultiChannelMixDecision`

Decorators: `dataclass(frozen=True)`

- **`should_mix`** = `bool`
- **`min_len`** = `int`

## class `SpeakerTextAssignmentDecision`

Decorators: `dataclass(frozen=True)`

- **`person_id`** = `Optional[str]`
- **`should_create_person`** = `bool`
- **`event_person_id`** = `str`
- **`update_maps`** = `bool`

## Functions

### `resolve_photo_conversation_source(current_source_value: Optional[str]) -> Optional[str]`

Source a conversation should carry once it has photos.

Returns the new source value, or None when the current source already
identifies a photo-capable device and must be preserved.

### `should_include_speech_profile(include_speech_profile: bool, is_multi_channel: bool, onboarding_mode: bool) -> bool`

### `normalize_codec_frame(codec: str) -> CodecFrameDecision`

Map a client codec parameter onto the decoder to build.

The `_fsNNN` suffixes name the frame duration the client encodes with. Opus packets are
self-describing, so its variants collapse to the same decoder; only LC3 needs the frame
duration handed to it up front.

### `validate_audio_format(codec: str, sample_rate: int) -> Optional[str]`

Reason the client codec/sample_rate cannot initialize a decoder, or None if it can.

sample_rate must be a standard rate for every codec (see SUPPORTED_SAMPLE_RATES).
opuslib.Decoder only accepts the standard opus sample rates, and lc3py.Decoder needs a frame
duration that only the lc3_fs1030 variant carries (bare 'lc3' normalizes to a None duration).
Checked before any decoder or buffer is constructed so an unsupported request closes the socket
cleanly instead of raising OpusError/TypeError out of the ASGI handler as an unclean 1006 drop.

### `normalize_language(language: str) -> str`

### `is_translation_target(language: str) -> bool`

### `should_force_single_language(onboarding_mode: bool, single_language_mode: bool) -> bool`

### `select_translation_language(*, single_language_mode: bool, stt_language: str, language: str, user_language_preference: str) -> Optional[str]`

### `effective_conversation_timeout(conversation_timeout: int, is_multi_channel: bool) -> int`

### `should_load_speech_profile(*, use_custom_stt: bool, is_multi_channel: bool, include_speech_profile: bool) -> bool`

### `should_enable_speaker_identification(*, use_custom_stt: bool, private_cloud_sync_enabled: bool, has_speech_profile: bool) -> bool`

### `decide_existing_conversation_action(*, seconds_since_last_segment: float, conversation_creation_timeout: float) -> ConversationLifecycleAction`

### `normalize_listen_source(value: Optional[str]) -> str`

Normalize listen sources the same way conversations persist them.

Empty/missing → `omi`. Unknown tokens → `unknown` via ConversationSource._missing_,
matching create_new_in_progress_conversation.

### `should_attach_to_existing_in_progress(*, existing_source: Optional[str], request_source: Optional[str]) -> bool`

Resume only when the live pointer and this socket share a source (#5388).

Device + web (or any other cross-source pair) must each own a conversation.
Attaching the second socket to the first pointer silently merges two audio
streams into one session and loses the web recording on stop.

### `decide_lifecycle_action(*, conversation_exists: bool, status: Any, in_progress_status: Any, seconds_since_last_update: Optional[float], conversation_creation_timeout: float) -> ConversationLifecycleAction`

### `select_recording_session_id(*, client_conversation_id: Optional[str], current_recording_session_id: Optional[str], rollover: bool, generated_id: str) -> str`

Choose the immutable recording identity for this listen generation.

A reconnect retries the current recording identity (and therefore returns
its canonical durable binding). A silence/status rollover is a new
recording generation even when the original client supplied an ID, so it
must receive a new server-generated identity instead of attempting to
mutate the completed binding.

### `decide_recording_session_reconnect_action(*, status: Any, discarded: bool = False, in_progress_status: Any) -> RecordingSessionReconnectAction`

Choose whether a reconnect may accept audio for an existing binding.

Only a non-discarded in-progress conversation can be resumed. A discarded
row is suppressed rather than replayed as a completion, while other
terminal bindings are replayed before rolling to a fresh generation so
bytes received before the next lifecycle tick cannot mutate terminal data.

### `recording_session_id_for_lifecycle_event(recording_session_ids_by_conversation: Mapping[str, str], conversation_id: str) -> Optional[str]`

Return the durable binding for a delayed lifecycle callback.

The current live conversation can roll over before pusher finishes the
prior one. Completion must still advance and emit the prior recording's
terminal envelope; client-side identity filtering decides presentation.

### `should_process_on_disconnect(*, is_multi_channel: bool, close_code: int, conversation_id: Optional[str], conversation: Mapping[str, Any], in_progress_status: Any) -> bool`

### `should_remove_in_progress_pointer(*, current_in_progress_id: Optional[str], conversation_id: Optional[str]) -> bool`

### `person_id_for_client(person_id: Optional[str], speaker_auto_assign_enabled: bool) -> str`

### `should_initialize_vad_gate(*, override: Optional[str], global_gate_enabled: bool) -> bool`

### `vad_gate_mode(*, override: Optional[str], default_mode: str) -> str`

### `stt_buffer_flush_size(sample_rate: int) -> int`

### `decide_stt_buffer_flush(*, buffer_len: int, flush_size: int, force: bool, socket_dead: bool, socket_available: bool, fair_use_dg_budget_exhausted: bool, fair_use_track_dg_usage: bool, sample_rate: int) -> SttBufferFlushDecision`

### `custom_stt_clock_origin(segments: Any, now: float) -> Optional[float]`

Session clock origin for custom STT whose raw audio never reaches Omi, or None.

With "send raw audio to Omi" off the app forwards only suggested transcripts, so no
frame ever sets first_audio_byte_timestamp and the legacy persist loop drops every
segment. Custom segment times count from the start of the custom provider's stream,
which began about the latest `end` before `now`. Non-finite or negative ends count
as 0, so the origin is never in the future.

### `decide_multi_channel_stt_send(*, socket_available: bool, fair_use_dg_budget_exhausted: bool, pcm_len: int, fair_use_track_dg_usage: bool) -> tuple[bool, int]`

### `decide_multi_channel_mix(buffers: Sequence[bytearray], audio_bytes_enabled: bool) -> MultiChannelMixDecision`

### `should_flush_final_multi_channel_mix(*, is_multi_channel: bool, audio_bytes_enabled: bool, buffers: Sequence[bytearray]) -> bool`

### `should_skip_speaker_detection(*, person_id: Optional[str], is_user: bool, segment_id: str, suggested_segments: Sequence[str]) -> bool`

### `should_queue_speaker_embedding(*, speaker_id: Any, person_id: Optional[str], is_user: bool, speaker_id_enabled: bool, has_person_embeddings: bool, speaker_already_mapped: bool) -> bool`

### `should_spawn_speaker_match(*, speaker_already_mapped: bool, duration: float, min_audio_seconds: float) -> bool`

### `decide_text_speaker_assignment(*, existing_person_id: Optional[str], create_speakers: bool, generated_person_id: str, speaker_auto_assign_enabled: bool) -> SpeakerTextAssignmentDecision`

### `is_user_self_match(person_id: Optional[str]) -> bool`
