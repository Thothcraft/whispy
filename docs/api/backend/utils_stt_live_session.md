# `utils.stt.live_session`

<small>`utils/stt/live_session.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/live_session.py)</small>

Managed live-leg construction, VAD ownership and provider epoch timelines.

**`WINDOW_VAD_HANGOVER_MS`** = `300`

**`WINDOW_VAD_SPEECH_THRESHOLD`** = `0.65`

**`WINDOW_VAD_CONTINUE_THRESHOLD`** = `0.65`

**`NONWINDOW_SETTLE_GRACE_SECONDS`** = `15.0`


## class `LiveChainSession`

### `__init__(self, receiver: Any) -> None`

### `window_eligible(self) -> bool`

### `parakeet_failback_due(self, service: st.STTService) -> bool`

Spend this session's one idle-onset return to Parakeet (see config.live_stt_idle).

### `consume_speech_ms_delta(self) -> int`

### `get_metrics(self) -> dict[str, Any]`

### `to_json_log(self) -> dict[str, Any]`

### `async connect(self, sample_rate: int, epoch: Any = None, *, same_provider: bool = False, replay_start_sample: int = 0, demand_lane: str | None = None) -> STTSocket`

`@session_admission`

## class `LiveLegSocket(STTSocket)`

- **`manages_vad`** = `True`

### `__init__(self, raw: STTSocket, gate: VADStreamingGate | None, session: LiveChainSession, service: st.STTService, sample_rate: int, window: bool, passthrough: bool, send_tracker: Any = None) -> None`

### `window_replay_anchor_sample(self) -> int | None`

### `window_replay_pending_sample(self) -> int | None`

### `window_replay_accounted_span(self) -> tuple[int, int] | None`

### `window_replay_diagnostics(self, first: int, end: int, projected_samples: int) -> ReplayLagDiagnostics | None`

### `window_replay_settle_through(self, floor: int) -> bool`

Settle a non-window leg's quiet replay span once it ages past the ring.

VAD-positive noise, a cough or hangover that the provider correctly
ignores never gets a text segment, so on its own it would hold the
replay ring until it overflows into failover. Capture before ``floor``
settles like an answered-empty window only when the leg is serving,
the provider owes no partial or unflushed output, and every speech
send before ``floor`` is older than the grace. Spans with pending
provider output keep their replay obligation.

### `replay_lag_diagnostics(self) -> ReplayLagDiagnostics | None`

`@property`

### `connection_cause(self) -> str | None`

`@property`

### `first_text_diagnostics(self) -> FirstTextDeadlineDiagnostics | None`

`@property`

### `capacity_subtype(self) -> str | None`

`@property`

### `has_untranscribed_speech(self) -> bool`

### `fail(self, reason: str, *, capacity_subtype: str | None = None) -> None`

### `retire_for_replay(self) -> None`

### `is_connection_dead(self) -> bool`

`@property`

### `record_target_death(self, reason: str) -> bool`

### `death_reason(self) -> str | None`

`@property`

### `typed_death_reason(self) -> str | None`

`@property`

### `normalized_death_reason(self) -> str`

`@property`

### `set_selection_outcome(self, pending: PendingLiveFailover) -> None`

### `note_selection_transcript(self, segments: list[dict[str, Any]]) -> None`

### `defers_selection_success(self) -> bool`

`@property`

### `set_health_callbacks(self, on_success: Callable[[], None], on_close: Callable[[], None]) -> None`

### `enable_window_replay_tracking(self) -> None`

Retain future speech on a window-origin replacement, even without replay.

### `send(self, data: bytes, start_sample: int | None = None) -> bool`

### `replay_limits(self) -> Any`

`@property`

Typed endpoint limits: the selected target's declaration first.

### `async wait_send_capacity(self, limit: int | None = None, timeout: float | None = None) -> bool`

### `replay_send(self, data: bytes, start_sample: int) -> bool`

### `idle_close_enabled(self) -> bool`

`@property`

### `idle_cost_reselect_requested(self) -> bool`

`@property`

### `async complete_send(self) -> bool`

### `commit_send(self) -> None`

### `send_admitted_audio(self, data: bytes, spans: Any) -> bool`

### `take_unsent_packet(self) -> Any`

### `take_unsent_audio(self) -> bytes`

### `finalize(self) -> None`

### `mark_owner_teardown(self) -> None`

### `finish(self) -> None`

### `async drain_and_close(self) -> None`

**Internal methods**

### `_nonwindow_replay_diagnostics(self, first: int, end: int, projected_samples: int) -> ReplayLagDiagnostics | None`

### `_replay_accounted_sample(self) -> int`

### `_account_aged_sends(self) -> None`

Account tracked speech sent at least the settle grace before final text.

Soniox finalizes tokens in stream order within seconds, so final text
now proves every send older than the grace was transcribed or answered
empty, even when the translator could not place the text on the capture
axis (prod 2026-10-20 overflow lines: median 224 text segments but 11
placed, last text 2.9 s earlier, ~85 s of speech still unaccounted).
Ring retention and the settle's no-pending-output rule are unchanged;
only the unresolved-speech boundary advances.

### `_trim_window_replay_to_anchor(self) -> None`

### `_release_open_gauge(self) -> None`

### `_record_transcript_outcome(self, outcome: str) -> None`

### `_check_no_text_deadline(self) -> None`

### `_note_replay_capture(self, data: bytes, start_sample: int | None) -> None`

### `_note_replay_send(self, start_sample: int) -> None`

### `_send_unscored_replay_capture(self, data: bytes, start_sample: int | None = None) -> bool`

### `_leg_recovery_enabled(self) -> bool`

### `_configure_idle_cost_reselect(self) -> None`

### `_expire_rescue(self) -> None`

### `_latch_failure(self, *, reason: str | None = None) -> None`

### `_finish_transport(self) -> None`

### `_client_has_left(self) -> bool`
