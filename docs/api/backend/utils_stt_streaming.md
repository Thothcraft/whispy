# `utils.stt.streaming`

<small>`utils/stt/streaming.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/streaming.py)</small>

Live STT provider sockets: fallback connection chains, per-language/surface
provider selection, and the process-local health circuit.

The chain must advance to the next configured provider when a primary cannot
open a socket -- one dead provider otherwise took entire deployments' live
transcription down (#11695, #11752). The full incident narratives and routing
rationale live in backend/utils/stt/ARCHITECTURE.md so this file stays under
the product-file line ratchet.

**`DEFAULT_STT_SERVICE_MODELS`** = `default_models_for_surface(STTServingSurface.STREAMING)`

**`PARAKEET_WINDOW_SECONDS`** = `float(os.getenv('PARAKEET_WINDOW_SECONDS', '6.0'))`

**`PARAKEET_WS_CONNECT_TIMEOUT`** = `float(os.getenv('PARAKEET_WS_CONNECT_TIMEOUT', '10.0'))`


## class `STTService(str, Enum)`

- **`deepgram`** = `'deepgram'`
- **`modulate`** = `'modulate'`
- **`parakeet`** = `'parakeet'`
- **`soniox`** = `'soniox'`

### `get_model_name(value: 'STTService') -> Optional[str]`

`@staticmethod`

## class `ParakeetConnectionError(RuntimeError)`

### `__init__(self, reason: str, detail: str = '', *, capacity_subtype: str | None = None) -> None`

## class `DeepgramConnectionRejection(RuntimeError)`

Deepgram refused the WebSocket upgrade with a typed HTTP answer.

``status_code`` carries the refusal status (401 invalid key, 402
billing/quota, 403 forbidden). The SDK's ``websockets`` transport raises
``websockets.exceptions.InvalidStatus`` for these; this wrapper keeps the
answer typed instead of letting it collapse into a generic 'could not open
socket' string or a ``start() returned False`` retry (2026-09-18 prod: a
hosted key answered HTTP 402 for 12+h and every session logged the refusal
three times under four signatures, none naming 402).

### `__init__(self, detail: str, status_code: Optional[int] = None) -> None`

## class `_DeepgramRejectionCapture(logging.Handler)` *(internal)*

Remember the newest ERROR the Deepgram SDK emits (process-wide).

The SDK catches the WebSocket handshake failure internally: it logs
"server rejected WebSocket connection: HTTP 402" and ``start()`` just
returns ``False``, so the account-level rejection status is only visible
to logging. One slot is enough — consecutive connects overwrite it.

### `emit(self, record: logging.LogRecord) -> None`

## class `ProviderAccountRejection(RuntimeError)`

A provider refused this session for account-level reasons, not per-connect health.

HTTP 402 (payment required / balance exhausted) is deterministic for the whole
credential: no amount of connect retries can converge, so an account cooldown
(default 30m, vs the 30s connect cooldown) must hold the provider out of
selection instead of re-dialing a rejected account every session (#11695
recurrence 2026-09-14..18: a spent managed Deepgram key burned ~90k ERROR
lines/hour for 4 days).

### `__init__(self, provider: str, status: str) -> None`

## class `ModulateConnectionRejection(RuntimeError)`

Modulate refused the WebSocket upgrade with a typed answer.

``reason`` carries the bounded failure token (PROVIDER_BUDGET_EXHAUSTED or
PROVIDER_RATE_LIMITED) so the connect walks can bench the provider without
parsing free text. The detail stays bounded tokens — never the vendor body.

### `__init__(self, detail: str, *, reason: str) -> None`

## class `SafeModulateSocket(STTSocket)`

- **`max_replay_rate`** = `1.0`
- **`stream_end`** = `ProviderStreamEnd`
- **`replay_limits`** = `ReplayLimits()`

### `__init__(self, ws: Any, stream_transcript: Callable[[List[Dict[str, Any]]], None], loop: asyncio.AbstractEventLoop, preseconds: int = 0, *, sample_rate: int = 16000) -> None`

### `set_wav_header(self, header: bytes) -> None`

### `set_health_callbacks(self, on_success: Callable[[], None], on_close: Callable[[], None]) -> None`

Attach the selection circuit's health callbacks (probe evidence seam).

Only ``on_success`` is used today: the breaker closes on real serving
evidence, not on socket teardown, so ``on_close`` is accepted and
ignored to keep the shared signature. The callback fires at most once,
at the first transcript segment or the provider's done frame.

### `is_connection_dead(self) -> bool`

`@property`

### `death_reason(self) -> Optional[str]`

`@property`

### `typed_death_reason(self) -> Optional[str]`

`@property`

Bounded reason for the terminal-failure vocabulary (None = untyped).

### `connection_cause(self) -> Optional[str]`

`@property`

Content-free transport cause behind an untyped death, if one was seen.

### `has_pending_provider_output(self) -> bool`

### `send(self, data: bytes) -> bool`

Synchronously accept audio only when it reaches the provider queue.

The listen handler runs on ``self._loop``.  A producer on a different
event loop cannot safely wait for a queue callback without blocking that
loop, so it is treated as a terminal ownership error rather than
optimistically dropping audio.

### `enable_writer_pacing(self, sample_rate: int, rate: float, budget: Any = None) -> None`

Recovery legs only: pace wire writes at <=1x plus bounded jitter.

### `async wait_send_capacity(self, limit: int | None = None, timeout: float | None = None) -> bool`

### `finalize(self) -> None`

### `finish(self) -> None`

### `async drain_and_close(self) -> None`

**Internal methods**

### `_observe_served(self) -> None`

### `_mark_dead(self, reason: str, typed_reason: Optional[str] = None, *, cause: Optional[str] = None) -> None`

### `async _drain_and_close(self) -> None`

### `_note_wire_audio(self, data: bytes) -> None`

### `async _send_loop(self) -> None`

### `async _recv_loop(self) -> None`

### `_handle_partial_utterance(self, msg: Dict[str, Any]) -> None`

### `_flush_partial(self) -> None`

### `_handle_utterance(self, msg: Dict[str, Any]) -> None`

## class `ParakeetStreamingSocket(STTSocket)`

Streaming-shaped wrapper over the batch Parakeet /v1/transcribe service.

Implements the STTSocket interface the listen pipeline (and the VAD gate) expect: sync
send/finish/finalize plus the is_connection_dead/death_reason properties. The real tail
drain is async drain_and_close(), which the listen teardown awaits.

- **`replay_limits`** = `ReplayLimits()`

### `__init__(self, stream_transcript: Callable[[List[Dict[str, Any]]], None], api_url: str, sample_rate: int, window_seconds: float = PARAKEET_WINDOW_SECONDS) -> None`

### `start(self) -> None`

### `send(self, data: bytes) -> bool`

### `finish(self) -> None`

### `finalize(self) -> None`

### `is_connection_dead(self) -> bool`

`@property`

### `death_reason(self) -> Optional[str]`

`@property`

### `async drain_and_close(self) -> None`

Drain the final (sub-window) chunk INLINE before returning.

The listen teardown awaits this and then closes the client socket / cancels the
transcript-processing task, so the tail must be transcribed and delivered to
stream_transcript() *here*, not on the next pump tick (which would be dropped).

**Internal methods**

### `async _pump(self) -> None`

### `async _flush(self, force: bool) -> None`

### `async _assign_speaker(self, seg_pcm: bytes) -> int`

Cluster a segment's voice embedding into a session-stable speaker index.

Online greedy clustering uses the short-clip threshold and cluster cap from
speaker_clustering. Once the cap is full, the nearest centroid absorbs misses.
Falls back to the previous speaker when diarization is off, the clip is too short
to embed, or the embedding service errs, so a transient failure never drops text.

### `_slice_pcm(self, pcm: bytes, rel_start: float, rel_end: float) -> bytes`

Window-relative [rel_start, rel_end] seconds → PCM16 byte slice (clamped).

### `async _transcribe_chunk(self, pcm: bytes, start: float, dur: float) -> List[Dict[str, Any]]`

### `async _normalize_chunk(self, loaded: object, pcm: bytes, start: float, dur: float) -> List[Dict[str, Any]]`

## class `ParakeetWebSocketSocket(STTSocket)`

True streaming via Parakeet /v3/stream WebSocket with server-side VAD + diarization.

- **`replay_limits`** = `ReplayLimits()`

### `__init__(self, stream_transcript: Callable[[List[Dict[str, Any]]], None], ws_url: str, sample_rate: int) -> None`

### `async start(self) -> None`

### `send(self, data: bytes) -> bool`

### `finish(self) -> None`

### `finalize(self) -> None`

### `is_connection_dead(self) -> bool`

`@property`

### `death_reason(self) -> Optional[str]`

`@property`

### `async drain_and_close(self) -> None`

**Internal methods**

### `_mark_dead(self, reason: str) -> None`

### `_cancel_task(self, task: Optional[asyncio.Task[None]]) -> None`

### `_queue_finalize_nowait(self) -> None`

### `async _run(self) -> None`

### `async _receive_loop(self, ws: Any) -> None`

## Functions

### `deepgram_rejection_status(error: BaseException) -> Optional[int]`

Return the HTTP status of a terminal Deepgram WebSocket-upgrade refusal.

The Deepgram SDK (4.8.1) raises ``websockets.exceptions.InvalidStatus``
(or the legacy ``InvalidStatusCode``) from ``start`` when the endpoint
refuses the upgrade. Only account-state rejections are terminal:
401/402/403 answer deterministically for every attempt, so retrying the
same connect cannot succeed and only delays failover. Timeouts and
transient statuses (429, 5xx) stay unclassified — those same-call retries
have historically recovered.

### `parakeet_family_circuit_state() -> str`

### `open_provider_selection_circuit(provider: str | None, *, reason: str, endpoint: str | None = None) -> bool`

Open a provider's process-local selection circuit after a serve-time death.

Selection normally learns from connect-time outcomes alone, so a provider
that accepts the upgrade and dies while serving audio is invisible to it:
the next reconnect's successful connect resets the failure counter. The
live-session terminal path calls this so reconnecting clients skip the
provider that just died for one cooldown window. Returns whether a known
provider's circuit was opened; unknown provider names are tolerated
(same shapes metrics accept) and simply report ``False``.

``endpoint`` carries the selected target's serving endpoint when the
caller knows it, so a custom-endpoint death benches that endpoint's
selection state instead of poisoning the family default.

### `is_stt_available() -> bool`

Read-only preflight; see ARCHITECTURE.md (incident history).

### `async connect_stt_socket_with_fallback(*, primary_service: STTService, connect_primary: Callable[[], Awaitable[Optional[STTSocket]]], connect_modulate: Optional[Callable[[], Awaitable[Optional[STTSocket]]]] = None, connect_deepgram: Optional[Callable[[], Awaitable[Optional[STTSocket]]]] = None, connect_parakeet: Optional[Callable[[], Awaitable[Optional[STTSocket]]]] = None, connect_soniox: Optional[Callable[[], Awaitable[Optional[STTSocket]]]] = None, failed: Optional[set[str]] = None, use_config: Optional[bool] = None, routing_uid: Optional[str] = None, routing_language: Optional[str] = None, routing_languages: tuple[str, ...] = (), routing_models: dict[str, str | None] | None = None, failed_targets: set[str] | None = None) -> Tuple[STTSocket, STTService]`

Connect a serving provider; see ARCHITECTURE.md (incident history).

### `async drain_stt_socket(socket: STTSocket) -> None`

Await a serving socket's tail drain, with a synchronous close fallback.

### `validate_streaming_stt_env(env: Any = None) -> None`

Fail listen/pusher startup when soniox is listed without a key.

Selection already skips an empty key, but the listed slot still looks like
a next hop in the documented chain. Do not print secret values.

### `modulate_is_configured_fallback(language: Optional[str]) -> bool`

Return whether Modulate may take over a session whose primary failed.

``STT_SERVICE_MODELS`` is an ordered preference list, so Modulate serves a
failed primary only where the deployment actually lists it and Velma-2
accepts the session language.

### `deepgram_fallback_model(language: Optional[str]) -> Optional[str]`

Return the Deepgram model that may take over a session whose primary failed.

Same contract as ``modulate_is_configured_fallback``, but it resolves a model
rather than answering yes/no: a Modulate primary resolved ``stt_model`` and
``stt_language`` for Velma-2, so the caller has no Deepgram model to reuse and
cannot know which ``dg-*`` deployment the runtime actually lists. ``None``
means Deepgram must not be offered the session at all.

### `parakeet_is_configured_fallback(language: Optional[str]) -> bool`

RNNT fallback eligibility, including the operator-restored model slot.

### `get_stt_service_for_language(language: Optional[str], multi_lang_enabled: bool = True, *, surface: STTServingSurface = STTServingSurface.STREAMING, preferred_service: Optional[str] = None, exclude: frozenset[str] = frozenset(), window_uid: Optional[str] = None, language_profile: LiveLanguageProfile | None = None, prefer_window: bool = False) -> Tuple[Optional[STTService], Optional[str], Optional[str]]`

Select a surface-compatible provider; see ARCHITECTURE.md (incident history).

### `should_preserve_filler_words(language: str) -> bool`

Keep non-English fillers: Portuguese "um" is a word (#6575).

### `async process_audio_dg(stream_transcript: Callable[[List[Dict[str, Any]]], None], language: str, sample_rate: int, channels: int, model: str = 'nova-3', keywords: Optional[List[str]] = None, is_active: Optional[Callable[[], bool]] = None) -> Optional[SafeDeepgramSocket]`

`@live_provider('deepgram', 2)`

### `async connect_to_deepgram_with_backoff(on_message: Callable[..., Any], on_error: Callable[..., Any], language: str, sample_rate: int, channels: int, model: str, keywords: List[str] = [], retries: int = 3, is_active: Optional[Callable[[], bool]] = None) -> Optional[Any]`

### `connect_to_deepgram(on_message: Callable[..., Any], on_error: Callable[..., Any], language: str, sample_rate: int, channels: int, model: str, keywords: List[str] = []) -> Optional[Any]`

### `modulate_death_reason(err: Any) -> Optional[str]`

Bound a Velma in-stream error frame to a typed death reason.

Returns ``PROVIDER_BUDGET_EXHAUSTED`` for quota/monthly-cap text,
``MODULATE_DEATH_SERVE_ERROR`` when the text says the provider failed to
serve the stream it accepted, else ``None`` (untyped — the raw text stays
on the death latch for logs). New provider wordings degrade to untyped
rather than growing a new bounded token per message.

### `modulate_connect_rejection_reason(error: BaseException) -> Optional[str]`

Bound a refused Velma WebSocket upgrade to a typed connect reason.

HTTP 402 is credits/payment regardless of wording. A 429 is budget only
when the refusal text still visible to us (reason phrase, body, or header
values) carries a budget marker such as "insufficient credits" — the
answer Velma-2 gives when the account is out of credits (2026-10-22
outage: it reached selection as an untyped provider error and the
purpose-built budget page never fired). A plain 429 stays
PROVIDER_RATE_LIMITED; every other refusal returns None so the generic
connect-failure classification keeps owning it.

### `typed_modulate_connect_failure(error: BaseException) -> Optional[ModulateConnectionRejection]`

Typed rejection for a refused Velma upgrade, or None to keep the raw error.

Both Modulate dials (the default endpoint here and routed registry
endpoints in live_target_connect) refuse through this seam so a
402/"insufficient credits" answer records the budget stream close and
raises the bounded token on every lane, not just the default one.

### `async process_audio_modulate(stream_transcript: Callable[[List[Dict[str, Any]]], None], sample_rate: int, language: str, preseconds: int = 0) -> SafeModulateSocket`

`@live_provider('modulate', 1)`

### `async process_audio_parakeet(stream_transcript: Callable[[List[Dict[str, Any]]], None], language: str, sample_rate: int, channels: int, model: str = 'parakeet', keywords: Optional[List[str]] = None, is_active: Optional[Callable[[], bool]] = None) -> Optional[ParakeetWebSocketSocket]`

`@live_provider('parakeet', 2)`

STT path backed by the self-hosted Parakeet /v3/stream WebSocket.

Server-side VAD + diarization — the backend just relays PCM chunks
and receives speaker-labeled segments.

### `sort_segments_by_start(segments: List[Dict[str, Any]]) -> List[Dict[str, Any]]`

### `make_stream_callback(callback: Callable[[List[Dict[str, Any]]], None], vad_gate: Any, passthrough: bool) -> Callable[[List[Dict[str, Any]]], None]`

### `sort_transcript_segments_in_place(segments: List[Any]) -> None`

## Internal functions

### `_circuit_for_primary(primary_service: STTService) -> ProviderCircuitBreaker`

### `_primary_streaming_service() -> Optional[STTService]`

First configured provider; see ARCHITECTURE.md (incident history).

### `_fallback_failure_reason(error: BaseException) -> str`

Classify why a fallback provider could not serve, for the next leg's telemetry.

### `_classify_provider_account_rejection(provider: str, detail: str) -> Optional[ProviderAccountRejection]`

Return a typed account rejection when the failure text is account-level (HTTP 402).

### `async _primary_is_serving(primary_service: STTService, socket: STTSocket) -> bool`

Return whether a connected primary is actually serving the session.

Only providers that reject after the upgrade pay the liveness grace, so live
session setup keeps its hot path for the providers that fail at connect.

### `async _connect_serving_fallback(connect: Callable[[], Awaitable[Optional[STTSocket]]], service: STTService) -> STTSocket`

Connect a fallback provider and prove it is actually serving before adopting it.

### `_stt_selection_from_mode(_language: str, base_lang: str) -> str`

### `_requested_stt_language(language: Optional[str], base_lang: str, *, multi_lang_enabled: bool, surface: STTServingSurface) -> str`

Use auto-detect for live multi sessions; keep PTT's explicit language.

### `_models_with_preferred_service(models: List[str] | Tuple[str, ...], *, preferred_service: Optional[str], prefer_window: bool = False) -> Tuple[str, ...]`

Honor a recognized client engine preference within the serving policy.

### `_deepgram_options(endpoint: str) -> DeepgramClientOptions`

Build options per client, pinned to an endpoint, never the SDK default.

DeepgramClient.__init__ writes its key into what it is handed, so a shared
object strands the managed client on whichever BYOK key came last.

The option value MUST be the boolean ``True``: the SDK checks it two ways
on the same connect (deepgram-sdk 4.8.1) — the shared websocket base class
tests truthiness (``options.get(..., False)``) and raises, but the
``ListenWebSocketClient.start`` wrapper that actually serves sessions
re-tests with an identity comparison (``... is True``) and silently
swallows the exception back into ``start() is False`` when handed the
string ``"true"``. That swallow is what made a deterministic HTTP 402
account refusal look like a retryable 'start returned False' (three
identical attempts per session, ~4.2k log errors per 30m, 2026-09-18).

### `_require_self_hosted_deepgram_endpoint(endpoint: str) -> str`

Reject the hosted endpoint where a self-hosted one was promised.

Falling back to the hosted API would bill the wrong account and hide a
broken self-hosted deployment behind working transcription.

### `_build_managed_deepgram_client() -> Optional[DeepgramClient]`

Build the account-owned client, or None when no credential is configured.

### `_managed_deepgram_client() -> Optional[DeepgramClient]`

Return the account client, constructing it on first use.

Deferred so importing this module never depends on Deepgram configuration:
schema export, test collection and other non-serving entry points import it
without credentials. Mirrors the lazy client in ``utils/stt/pre_recorded.py``.

### `_deepgram_is_available() -> bool`

Return whether this request could reach Deepgram at all.

A BYOK user brings their own credential, so Deepgram stays selectable on a
runtime that has no account key of its own.

### `_dg_keywords_set(options: LiveOptions, keywords: List[str])`

### `_deepgram_client_for_request() -> DeepgramClient`

Return the Deepgram client for the current request.

BYOK users pay Deepgram directly, so their key serves their requests.
Self-hosted has no per-user billing and ignores BYOK.

### `_build_wav_header(sample_rate: int, bits_per_sample: int = 16, channels: int = 1) -> bytes`

### `_modulate_rejection_status(error: BaseException) -> Optional[int]`

### `_modulate_rejection_text(error: BaseException) -> str`

Lowercased refusal text for marker matching only. Never logged or labeled.

### `_pcm16_to_wav_bytes(pcm: bytes, sample_rate: int) -> bytes`
