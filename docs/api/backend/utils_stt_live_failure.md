# `utils.stt.live_failure`

<small>`utils/stt/live_failure.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/live_failure.py)</small>

Terminal handling for live transcription provider failures.

**`LIVE_STT_FAILURE_CLOSE_CODE`** = `1011`

**`LIVE_STT_FAILURE_CLOSE_REASON`** = `'transcription_service_unavailable'`

**`MAX_STT_FAILOVERS`** = `2`

**`_KNOWN_FAILURE_REASONS`** = `LIVE_STT_FAILURE_REASONS`

**`_FAILURE_PHASE_BY_REASON`** = `{'initialization_failed': 'initialization', 'connection_lost': 'connection', 'socket_unavailable': 'connection', 'send_f`

**`_CIRCUIT_OPENING_REASONS`** = `frozenset({*ACCOUNT_REJECTION_REASONS, 'modulate_serve_error'})`

**`_SERVE_FAILURE_REASONS`** = `frozenset({'connection_lost', 'send_failed'})`

**`SELECTION_SKIP_REASONS`** = `frozenset({'circuit_open', 'last_resort', 'session_excluded', 'recovery_budget', 'policy', 'unconfigured'})`


## class `PendingLiveFailover`

A mid-session hop that is not recovered until the new provider transcribes.

Connect-time ``record_fallback(..., outcome='recovered')`` counted a Soniox
socket that the vendor then closed for monthly budget exhaustion as a heal,
so a 100% dead failover leg looked 100% healthy for 27.5h.

### `__init__(self, *, from_mode: str, to_mode: str, component: str = 'stt_live_session', reason: str, capacity_subtype: str | None = None, source_outcome: LiveLegOutcome | None = None) -> None`

### `from_socket(cls, source: object, from_mode: str, to_mode: str) -> 'PendingLiveFailover'`

`@classmethod`

Capture the source cause before a successor can change the hop.

### `settled(self) -> bool`

`@property`

### `capture_window_failure_details(self, source: object) -> None`

Carry the immutable pre-cancellation snapshot onto the hop outcome.

### `note_transcript(self, segments: object | None = None) -> None`

### `note_failure(self, typed_reason: str | None, *, continuing: bool = False) -> None`

**Internal methods**

### `_settle_delayed_hop(self) -> None`

### `_mark_settled(self) -> None`

### `_emit(self, **kwargs: Any) -> None`

## class `LiveSTTSession(Protocol)`

- **`active`** = `bool`
- **`close_code`** = `int`
- **`stt_terminal_failure`** = `bool`
- **`live_transcription_attempt`** = `Any`
- **`client_live_transcription_attempt`** = `Any`

## class `LiveSTTClientSocket(Protocol)`

### `async send_json(self, data: Any) -> None`

### `async close(self, code: int = 1000, reason: str | None = None) -> None`

## Functions

### `fallback_metric_reason(reason: str | None) -> str`

Keep established account labels while sharing bounded source causes.

### `settle_terminal_socket(stt_socket: Any, provider: str | None, reason: str, *, departing: bool = False) -> None`

Settle a managed serving leg when the owner has exhausted recovery.

### `async terminate_live_stt_backoff(websocket: LiveSTTClientSocket, session: LiveSTTSession, *, reason: str, retry_after: int) -> bool`

Send the existing terminal status and close before session work starts.

### `live_stt_upstream_failure(provider: str | None) -> TranscriptionFailure`

Build the shared bounded failure used after a live socket becomes unusable.

### `live_stt_initialization_failure(error: BaseException, provider: str | None) -> TranscriptionFailure`

Classify live provider startup failures using the shared outcome vocabulary.

### `live_stt_socket_is_dead(stt_socket: Any) -> bool`

Treat a broken or unreadable provider death latch as terminal.

### `socket_connection_cause(stt_socket: Any) -> str | None`

Read a socket's bounded transport cause; observers never fail on it.

### `live_stt_terminal_reason(stt_socket: Any, fallback: str) -> str`

Prefer a socket's typed provider rejection over the observing path's fallback.

Every observer of a dead socket (death monitor, send path) knows only its
own vantage point ('connection_lost', 'send_failed'); the socket knows why
the provider actually refused to serve. Providers that answer typed
in-stream error frames (Soniox) latch that reason at the frame; this keeps
it bounded and lets every terminal funnel report it instead of collapsing
a named provider rejection back to generic connection loss.

### `local_tail_terminal_reason(stt_socket: Any) -> str`

The bounded local cause for a live tail that refused audio.

The owner's exhausted-recovery terminate has never voted on the provider
circuit (it reported a fixed local token before the P34 split), so it may
forward only a local-delivery token: a tail that died without latching one
— a residence-deadline write stall with the vendor socket still open — must
not surface as the default ``connection_lost`` and bench the provider from
this site. Provider deaths keep their attribution through the death monitor.

### `note_typed_provider_death(stt_socket: Any, provider: str | None) -> bool`

Open the selection circuit when a socket died by provider-level rejection.

A 402 ``organization_balance_exhausted`` stream is served by NO session
while the provider keeps accepting connects, so the mid-session failover
path moves each dying session to the next provider and the session
SURVIVES — which is exactly why the death would otherwise stay invisible
to selection: the surviving session never runs the terminal path that
feeds the circuit, and the next new session is handed right back to the
provider that refuses to serve it. Observing the typed rejection at the
failover seam gives selection the same one-cooldown skip it already gets
from a serve-time death. Session-scoped reasons (idle timeout, rotation)
are deliberately ignored here: they are evidence about one session, not
the provider.

### `async terminate_live_stt_session(websocket: LiveSTTClientSocket, session: LiveSTTSession, *, failure: TranscriptionFailure, reason: str, platform: str | None) -> bool`

Send the terminal status before closing the client socket.

The transition is idempotent because single- and multi-channel send paths can
observe the same provider death during teardown. The close reason and event
fields are deliberately bounded and never include provider exception text.

### `async send_live_stt_audio(websocket: LiveSTTClientSocket, session: LiveSTTSession, *, stt_socket: Any, audio: bytes, provider: str | None, platform: str | None, attempt_failover: Callable[[], Awaitable[bool]] | None = None, start_sample: int | None = None) -> bool`

Send one audio chunk, terminating the client if the provider is unusable.

``attempt_failover`` is the session's chance to swap a dead provider socket
for the next one in the chain before this path declares the failure
terminal. The send path observes a provider death on the very next audio
chunk — hundreds of milliseconds before the 1s death-monitor poll — so
without the gate here the monitor's failover (#12459) loses that race on
every session with audio flowing. After a successful failover the chunk is
reported unsent so the caller retries it against the replacement socket.

### `async flush_live_stt_buffer(websocket: LiveSTTClientSocket, session: LiveSTTSession, *, stt_socket: Any, buffer: bytearray, provider: str | None, platform: str | None, attempt_failover: Callable[[], Awaitable[bool]] | None = None, start_sample: int | None = None) -> bool`

Send and clear a buffer only after the provider accepted its contents.

## Internal functions

### `_segments_have_transcript(segments: object) -> bool`

### `_open_serving_provider_circuit(bounded_reason: str, provider: str | None, *, endpoint: str | None = None) -> bool`

Open the process-local selection circuit of the provider who died serving.

Deliberately cheap and fail-open: the terminal close of the client session
must never be delayed or failed by circuit bookkeeping. Imported lazily
because ``utils.stt.streaming`` imports the socket implementations this
module classifies, so a module-level import would be circular.

Returns whether a known provider's circuit actually opened, mirroring
``open_provider_selection_circuit``: unknown provider tokens and internal
failures report ``False`` so the seam never claims learning that did not
happen.
