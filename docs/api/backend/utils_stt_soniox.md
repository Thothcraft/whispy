# `utils.stt.soniox`

<small>`utils/stt/soniox.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/soniox.py)</small>

Soniox real-time streaming client.

Kept out of ``streaming.py`` so the shared module does not grow past the product
line-count ratchet, and so this provider's token-delta protocol stays readable on
its own. Imports flow one way: this module never imports from ``streaming.py``.

## class `SonioxRateLimitError(RuntimeError)`

Connect-time 429 after the bounded retry window has been spent.

- **`reason`** = `PROVIDER_RATE_LIMITED`

## class `SafeSonioxSocket(STTSocket)`

Streaming socket for Soniox real-time.

Soniox streams token deltas rather than utterances: every message carries a
``tokens`` list whose entries flip ``is_final`` once the model commits them.
Non-final tokens are revised in place, so only final ones are forwarded, and
consecutive finals from the same speaker are coalesced into one segment to match
what the listen pipeline expects from the other providers.

- **`max_replay_rate`** = `1.0`
- **`stream_end`** = `ProviderStreamEnd`
- **`replay_limits`** = `ReplayLimits()`

### `__init__(self, ws: Any, stream_transcript: Callable[[List[Dict[str, Any]]], None], loop: asyncio.AbstractEventLoop, preseconds: int = 0, *, sample_rate: int = 16000) -> None`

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

Whether received audio still has non-final or unflushed final text.

### `send(self, data: bytes) -> bool`

### `enable_writer_pacing(self, sample_rate: int, rate: float, budget: Any = None) -> None`

Recovery legs only: pace wire writes at <=1x plus bounded jitter.

### `async wait_send_capacity(self, limit: int | None = None, timeout: float | None = None) -> bool`

### `finalize(self) -> None`

### `finish(self) -> None`

### `async drain_and_close(self) -> None`

### `disable_capture_axis_diagnostics(self) -> None`

### `set_capture_axis_ledger(self, ledger: Callable[[], int | None], origin: int = 0, phase: str = 'initial') -> None`

### `set_wire_ledger(self, epoch: Any) -> None`

**Internal methods**

### `_mark_dead(self, reason: str, typed_reason: Optional[str] = None, *, transport_error: BaseException | None = None, operation: str = 'unknown') -> None`

### `_log_local_delivery_death(self, subtype: str) -> None`

One bounded WARNING per local delivery death: the subtype and numbers only.

These deaths carry no transport error, so until now they never logged
and the three local causes were indistinguishable in prod (P32).

### `async _drain_and_close(self) -> None`

### `_diagnostic(self, hook: Callable[[CaptureAxisDiagnostics], None]) -> None`

### `_sync_ordered_clock(self) -> None`

### `async _write(self, data: bytes | str) -> None`

### `async _send_loop(self) -> None`

### `async _recv_loop(self) -> None`

### `_flush_pending(self, ready: Optional[List[Dict[str, Any]]] = None) -> None`

### `_handle_tokens(self, tokens: List[Any]) -> None`

## Functions

### `soniox_death_reason(error_code: Any, error_type: Any, error_message: Any = None) -> str`

Bound a Soniox in-stream error frame to a typed death reason.

The raw provider text stays on the death latch for logs; this mapping is
what the bounded terminal-failure vocabulary consumes, so a new provider
error shape degrades to ``connection_lost`` rather than growing a new
metric cardinality per message.

### `async process_audio_soniox(stream_transcript: Callable[[List[Dict[str, Any]]], None], sample_rate: int, language: str, preseconds: int = 0, *, profile: LiveLanguageProfile | None = None, idle_budget: SonioxIdleBudget | None = None, uid: str | None = None) -> STTSocket`

`@live_provider('soniox', 1)`

## Internal functions

### `_rate_limit_persistent_error(message: str, *, force: bool = False) -> None`

Escalate a continuing organization-wide limit once per pod per window.

### `_websocket_status(error: BaseException) -> Optional[int]`

### `async _open_soniox(config: Dict[str, Any], url: str, stream_transcript: Any, preseconds: int) -> SafeSonioxSocket`
