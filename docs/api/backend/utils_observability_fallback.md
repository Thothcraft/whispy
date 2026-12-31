# `utils.observability.fallback`

<small>`utils/observability/fallback.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/fallback.py)</small>

Shared fallback / resilience telemetry for the Python backend.

Silent UX healing is allowed; silent ops is not. New degrade/failover branches
must call ``record_fallback`` instead of inventing per-domain counters.

Contract fields (same mental model as desktop Swift/Rust emitters):
  component, from_mode, to_mode, reason, outcome

**`FALLBACK_EVENT`** = `'omi_fallback_event'`

**`_LABEL_MAX_LENGTH`** = `64`

**`_SAFE_LABEL_CHARS`** = `frozenset('._:-')`

**`ALLOWED_OUTCOMES`** = `frozenset({'recovered', 'degraded', 'exhausted'})`

**`ALLOWED_REASONS`** = `reason_values(FallbackReason)`

**`ALLOWED_CAPACITY_SUBTYPES`** = `frozenset({'buffer_cap', 'span_cap', 'admission', 'queue_timeout'})`

**`FAILURE_DETAIL_REASONS`** = `frozenset({'first_text_deadline', 'capacity_full', 'replay_ring_overflow', 'gate_unavailable', 'send_queue_full', 'repla`

**`ALLOWED_STT_FAILURE_SUBTYPES`** = `frozenset({'initialization_failed', 'connection_lost', 'send_failed', 'socket_unavailable', 'modulate_serve_error', 'pro`

**`ALLOWED_COMPONENTS`** = `frozenset({'episode_f_join', 'screen_task_gate', 'sync_dispatch', 'pusher', 'stt_selection', 'stt_prerecorded', 'speaker`


## class `ReplayLagDiagnostics`

Numeric snapshot at replay-ring overflow; never contains customer content.

Decorators: `dataclass(frozen=True)`

- **`capture_seconds`** = `float`
- **`admitted_seconds`** = `float`
- **`seconds_since_text`** = `float`
- **`posts_since_anchor`** = `int`
- **`empty_posts_since_anchor`** = `int`
- **`post_in_flight`** = `bool`
- **`empty_streak`** = `int`
- **`cut_pending`** = `bool`
- **`pacing_wait`** = `bool`
- **`leg`** = `Literal['window', 'nonwindow']`
- **`speech_unemitted_seconds`** = `float`
- **`text_segments`** = `int`
- **`placed_text_segments`** = `int`
- **`provider_output_pending`** = `bool | None`

### `log_fields(self) -> str`

## class `FirstTextDeadlineDiagnostics`

Immutable numeric startup state before cancellation clears the window.

Decorators: `dataclass(frozen=True)`

- **`admitted_seconds`** = `float`
- **`posts`** = `int`
- **`empty_posts`** = `int`
- **`answered_empty_stranded_flushes`** = `int`
- **`seconds_since_first_speech`** = `float`
- **`episode_admitted_seconds`** = `float`
- **`seconds_since_deadline_speech`** = `float`
- **`answered_empty_admitted_seconds`** = `float`

### `log_fields(self) -> str`

## class `FirstTextFallbackKwargs(TypedDict)`

- **`first_text_diagnostics`** = `FirstTextDeadlineDiagnostics`

## class `CapacityFallbackKwargs(TypedDict)`

- **`capacity_subtype`** = `str`
- **`replay_diagnostics`** = `ReplayLagDiagnostics`

## class `FailureFallbackKwargs(TypedDict)`

- **`failure_subtype`** = `str`

## Functions

### `first_text_fallback_kwargs(diagnostics: FirstTextDeadlineDiagnostics | None) -> FirstTextFallbackKwargs`

### `capacity_fallback_kwargs(subtype: str | None, diagnostics: ReplayLagDiagnostics | None = None) -> CapacityFallbackKwargs`

Add capacity detail only when present; other fallback calls stay unchanged.

### `record_fallback(*, component: str, from_mode: str, to_mode: str, reason: str, outcome: str, log: logging.Logger | None = None, capacity_subtype: str | None = None, replay_diagnostics: ReplayLagDiagnostics | None = None, first_text_diagnostics: FirstTextDeadlineDiagnostics | None = None, failure_subtype: str | None = None, demand_cohort: str | None = None, connection_cause: str | None = None) -> None`

Increment ``omi_fallback_total`` and emit a matching warning log.

Never raises. Unknown reasons/components are bucketed to ``other``.
Invalid outcomes are bucketed to ``degraded`` so the counter still fires.

### `bucket_reason(reason: str, *, allowed: frozenset[str] | None = None) -> str`

### `bucket_outcome(outcome: str) -> str`

### `bucket_component(component: str) -> str`

### `safe_label(value: object, *, default: str = 'unknown') -> str`

### `initialize_live_stt_exhausted_children() -> None`

Expose zero before the first burst so increase() can observe it.

The full provider x replacement x reason matrix is deliberate: increase()
cannot observe a one-off burst on a lazily created counter (its first sample
already holds the burst, and the flat tail reads as zero), and the
retired-provider and capacity_full-by-to_mode alerts select across the whole
from x to x reason product over 6h windows. Each series costs one entry per
listen/pusher/gateway pod and per Cloud Run instance, so shrink this only by
shrinking the reason vocabulary itself, never by dropping combinations.

'text' and 'no_text' are transcript-outcome tokens, never fallback reasons,
so they stay out of the baseline (they were silently adding 2 x 24 series
per emitter).

### `initialize_cache_write_fail_open_children() -> None`

Expose zero before the first Redis cache-write fail-open so increase() can see it.
