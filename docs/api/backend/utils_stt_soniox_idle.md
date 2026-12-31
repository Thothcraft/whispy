# `utils.stt.soniox_idle`

<small>`utils/stt/soniox_idle.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/soniox_idle.py)</small>

Planned Soniox transport suspension without ending the logical provider leg.

VAD's admitted onset (including its original PCM pre-roll) is held until the
old receive loop has flushed, then the identical connector opens a new socket.
Only provider audio time is rebased; the existing send ledger / WallTimeMapper
still owns capture and wall placement. No recovery episode is opened for idle.

**`IDLE_DRAIN_SECONDS`** = `20.0`

**`ONSET_BUFFER_SECONDS`** = `30`

**`PRE_SPEECH_CLOSE_SECONDS`** = `MIN_IDLE_CLOSE_SECONDS`


## class `IdleSettings(NamedTuple)`

- **`close_seconds`** = `float`
- **`rearm_seconds`** = `float`
- **`max_closes_per_hour`** = `int`

## class `SonioxIdleBudget`

Session-owned settings and churn limits, retained through leg rotation.

### `__init__(self)`

### `close_seconds(self) -> float`

`@property`

### `rearm_seconds(self) -> float`

`@property`

### `max_closes_per_hour(self) -> int`

`@property`

### `reserve_close(self, now: float) -> bool`

Spend one rolling-hour slot shared by every planned-close trigger.

Each reopen starts a new provider speaker scope, so the cap bounds that
churn for the whole session whatever caused the close.

**Internal methods**

### `_resolve(self) -> IdleSettings`

## class `IdleSonioxSocket(STTSocket)`

- **`idle_close_enabled`** = `True`

### `__init__(self, transport: Any, connect: Callable[..., Awaitable[Any]], callback: Any, rate: int, seconds: float, *, idle_budget: SonioxIdleBudget | None = None)`

### `set_wire_ledger(self, epoch: Any) -> None`

### `set_capture_axis_ledger(self, ledger: Callable[[], int | None]) -> None`

### `disable_capture_axis_diagnostics(self) -> None`

### `__getattr__(self, name: str) -> Any`

### `is_connection_dead(self) -> bool`

`@property`

### `death_reason(self) -> str | None`

`@property`

### `typed_death_reason(self) -> str | None`

`@property`

### `observe_vad(self, output: Any, mode: str) -> None`

### `check_no_frames(self, now: float | None = None) -> float | None`

Close when the client sent no frames for the no-frames interval.

VAD only runs on arriving frames, so a backgrounded app or a dropped
pendant would otherwise hold the billed socket open with keepalives
until the session ends. Returns seconds until the next check, or
``None`` when this watchdog has nothing left to guard.

### `send(self, data: bytes, start_sample: int | None = None) -> bool`

### `async complete_send(self) -> bool`

### `idle_reopen_pending(self) -> bool`

`@property`

### `set_cost_reselect_managed(self, enabled: bool, failback_due: Callable[[], bool] | None = None) -> None`

### `idle_reopen_cost_reselect_pending(self) -> bool`

`@property`

### `defer_admission_charge(self) -> bool`

`@property`

### `async request_cost_reselect(self) -> bool`

Flush old text before yielding the retained onset to managed handoff.

This is a planned transport boundary, not provider-failure evidence.
The serving owner takes the pending PCM through its existing retry or
ordered-tail path; no new socket is opened from inside the old writer.

### `note_cost_reopened(self) -> None`

### `take_unsent_audio(self) -> bytes`

### `set_resume_provider_offset(self, sample: int) -> None`

### `commit_send(self) -> None`

### `enable_writer_pacing(self, *args: Any) -> None`

### `async wait_send_capacity(self, **kwargs: Any) -> bool`

### `finalize(self) -> None`

### `finish(self) -> None`

### `async drain_and_close(self) -> None`

### `async abort_transport(self, timeout: float) -> None`

**Internal methods**

### `_heard_speech(self) -> bool`

### `_threshold(self) -> float`

### `_count_refusal(self, now: float) -> None`

### `_begin_idle_close(self, now: float, trigger: str) -> None`

### `_start_watchdog(self) -> None`

### `async _watch_frames(self) -> None`

### `async _close_idle(self) -> None`

### `async _resume(self) -> bool`

### `_socket_callback(self, offset: float, epoch: int) -> Any`

### `_account_avoided(self) -> None`

### `_stop_watchdog(self) -> None`

## Functions

### `unaccepted_onset(data: bytes, spans: Any, tracker: Any) -> tuple[bytes, tuple[tuple[int, int], ...]]`

Exclude only capture prefixes proven accepted by a successor's replay.
