# `utils.observability.transcription`

<small>`utils/observability/transcription.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/transcription.py)</small>

Bounded instrumentation for voice, sync, and live transcription outcomes.

**`_ROUTES`** = `{'voice_chat_sse', 'voice_rest_multipart', 'voice_rest_pcm', 'sync'}`

**`_PLATFORMS`** = `{'android', 'desktop', 'ios', 'linux', 'macos', 'mobile', 'web', 'windows'}`

**`_REVISION_PATTERN`** = `re.compile('[^a-zA-Z0-9_.-]')`

**`_SYNC_LANES`** = `{'backfill', 'fresh'}`

**`_SYNC_MODELS`** = `{'nova-3', 'parakeet', 'velma-2', 'stt-async-v5'}`

**`_SYNC_INTERNAL_FAILURE_REASONS`** = `frozenset((reason.value for reason in SyncFailureReason)) - {SyncFailureReason.NONE.value}`

**`_LIVE_PHASES`** = `{'connection', 'initialization', 'send'}`

**`_LIVE_TERMINAL_OUTCOMES`** = `frozenset({'success', 'failure', 'cancelled'})`

**`_LIVE_TERMINAL_PHASES`** = `frozenset({'connection', 'initialization', 'send', 'teardown', 'transcript_delivery'})`

**`_LISTEN_AUDIO_OUTCOMES`** = `frozenset({'first_audio', 'no_audio_teardown'})`

**`_SYNC_INTAKE_OUTCOMES`** = `frozenset({'created', 'merged'})`

**`LIVE_SESSION_TRANSCRIPT_OUTCOMES`** = `frozenset({'transcribed', 'no_transcript', 'too_short'})`

**`_ZERO_TRANSCRIPT_EVENT_WINDOW_SECONDS`** = `5 * 60`

**`_ZERO_TRANSCRIPT_EVENT_UID_CAP`** = `10000`

**`_REALTIME_DEMAND_BUCKETS`** = `frozenset({'visible', 'foreground', 'background', 'unreported'})`


## class `TranscriptionAttempt`

Records one accepted journey and at most one terminal semantic outcome.

### `__init__(self, *, route: str, provider: str | None, platform: str | None, audio_seconds: float | None = None) -> None`

### `finished(self) -> bool`

`@property`

### `outcome(self) -> TranscriptionOutcome | None`

`@property`

### `finish(self, outcome: TranscriptionOutcome) -> None`

## class `LiveSTTAttempt`

One listener-local accepted live-STT attempt and at most one terminal outcome.

### `__init__(self, *, provider: str | None, platform: str | None, uid: str | None = None, recording_id: str | None = None, conversation_id: str | None = None, source: str | None = None, model: str | None = None, language: str | None = None, emitter: Callable[..., object] = emit_product_event, clock: Callable[[], float] = monotonic) -> None`

### `finished(self) -> bool`

`@property`

### `finish(self, outcome: LiveSTTTerminalOutcome, *, phase: LiveSTTTerminalPhase) -> None`

**Internal methods**

### `_base_properties(self) -> dict[str, Any]`

### `_emit(self, event: str, properties: Mapping[str, Any]) -> None`

## class `ListenNoAudioObservation`

Observe first decoded audio, then raw byte-frame inactivity; control messages never reset the timer.

### `__init__(self) -> None`

### `observe(self, *, has_audio: bool, audio_received_at: float | None = None) -> None`

### `close(self) -> None`

## Functions

### `bounded_client_platform(platform: str | None) -> str`

Public alias so listen-session counters share the bounded platform labels.

### `record_sync_transcription_outcome(*, kind: str, provider: str | None, model: str | None, lane: str | None, outcome: TranscriptionOutcome, failure_reason: SyncFailureReason = SyncFailureReason.NONE) -> None`

Record a bounded sync job or segment terminal outcome.

A persistence/finalize failure is ``internal_error``, never the vendor
``upstream_error``; its cause is counted in omi_sync_internal_failures_total.

### `record_live_stt_pre_audio_failure(*, provider: str | None, platform: str | None, phase: LiveSTTTerminalPhase | str) -> None`

Count an initialize_stt() (or other pre-audio) death as a live-STT terminal.

``LiveSTTAttempt`` is constructed only after first audio. A session that dies
in ``initialize_stt()`` never builds one, so ``omi_live_stt_terminal_total``
and ``omi_live_stt_accepted_total`` both stay at zero and the existing
failure-ratio alert is structurally blind. This increments both series with
``phase="initialization"`` (or the caller-supplied bounded phase) without
emitting product analytics for a transcript that never started.

### `record_sync_intake_outcome(*, created: bool, projected_size_bucket: str | None = None) -> None`

Count one sync intake as created or merged. Never labeled by uid.

### `record_live_stt_failure(*, provider: str | None, platform: str | None, outcome: TranscriptionOutcome, phase: str) -> None`

Record a bounded terminal live-STT failure without session identifiers.

### `record_live_stt_audio_seconds(*, provider: str | None, platform: str | None, seconds: float) -> None`

Add VAD-measured speech seconds for a backend-provider live-STT session.

Called once per speech-delta consumption in the listen usage flush; the
delta semantics of ``consume_speech_ms_delta`` make each millisecond reach
this counter exactly once.

### `record_live_stt_failover_accepted(*, provider: str | None, platform: str | None) -> None`

Count a replacement provider that accepted a mid-session failover.

A session's ``LiveSTTAttempt`` is bound to the provider that accepted it at
start, so a provider that only ever serves as a failover hop would otherwise
read as accepted=0 while carrying real traffic (#13662).

### `record_listen_session_accepted(*, source: str | None, platform: str | None, app_build: str | None = None) -> None`

Count one /v4/listen session admitted through STT setup with bounded labels only.

WebSocket accept paths omit app_build (unknown): the handshake does not
carry a trusted version contract.

### `record_listen_audio_outcome(*, source: str | None, outcome: str, platform: str | None) -> None`

Record a per-session listen audio funnel outcome (first audio / silent teardown).

### `record_live_session_transcript_outcome(*, demand_cohort: str = 'ineligible', outcome: LiveSessionTranscriptOutcome, uid: str | None = None, source: str | None = None, platform: str | None = None, recording_id: str | None = None) -> None`

Record the headline per-session transcript outcome once at session teardown.

The one number that answers the incident question "did this session get any
transcript?". ``too_short`` (under ~10s of audio, or no speech per the
existing VAD) is a separate bucket so silence cannot dilute or fake the
failure ratio: alerts divide ``transcribed`` by
``transcribed + no_transcript`` only.

### `initialize_live_session_transcript_outcome_children() -> None`

Pre-create the three headline-SLI children at process start. Never raises.

A counter child only exists after its first increment. Touching ``labels``
instantiates it at 0 without counting a phantom session (the same trick
``connect_metrics.initialize_stt_provider_connect_children`` uses), so the
``outcome="transcribed"`` numerator is a real series from process start:
a rolling restart into a total outage reads as a 0% ratio instead of an
empty vector the alert math turns into No Data (2026-09-26 review).

### `emit_listen_vad_gate_metrics(payload: Mapping[str, Any], *, source: str | None, platform: str | None) -> dict`

Emit the vad_gate_metrics payload as one pure JSON line on stdout.

A logger-prefixed line is not guaranteed to arrive as ``jsonPayload`` in
Cloud Logging; the self-heal wedge detector reads this event as structured
JSON, so the line must contain nothing but the payload. Adds the bounded
funnel labels and returns the emitted mapping for the caller's zero-byte
check.

### `record_listen_zero_byte_session(*, source: str | None, platform: str | None) -> None`

Count one VAD-gated session that tore down having received literally no audio.

### `record_listen_no_audio_teardown(*, source: str | None, platform: str | None, state: object | None = None) -> None`

Count one accepted listen session that ended before its first audio byte.

Emitted for every accepted session regardless of VAD or phone-call status so
the accepted -> first_audio -> no-audio funnel covers all sources. Never
labeled by uid. ``state`` (the listen session state) also yields the close reason.

### `record_listen_no_audio_close_reason(*, platform: str | None, close_reason: ListenNoAudioCloseReason) -> None`

Count one no-audio accepted session by the close the server observed. Never labeled by uid.

### `record_listen_realtime_demand(*, source: str | None, platform: str | None, seconds: Mapping[str, float]) -> None`

Add one session's wall seconds per real-time demand bucket.

### `record_listen_unknown_channel_prefix(*, source: str | None, platform: str | None) -> None`

Count a multi-channel frame dropped because its channel prefix was unknown.

## Internal functions

### `_bounded_route(route: str) -> str`

### `_bounded_platform(platform: str | None) -> str`

### `_bounded_source(source: str | None) -> str`

### `_deployment_version() -> str`

### `_deployment_environment() -> str`

Return the closed deployment category, never a revision or image identifier.
