# `utils.stt.provider_resilience`

<small>`utils/stt/provider_resilience.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/provider_resilience.py)</small>

Small process-local circuit used only to avoid repeated unhealthy STT connects.

Correct capacity ownership remains in the provider service. This circuit is a
latency optimization for each listener process, not a fleet-wide coordinator.

**`_CLOSED_SELECTION`** = `_SelectionState('closed', 0.0, 0, False, 1)`

**`EXPECTED_REJECTIONS`** = `frozenset({'capacity_full', 'allocation_rejected'})`


## class `_SelectionState(NamedTuple)` *(internal)*

Selection evidence an account bench temporarily supersedes.

- **`state`** = `str`
- **`opened_at`** = `float`
- **`failures`** = `int`
- **`opened_by_serve_error`** = `bool`
- **`remaining_successes_to_close`** = `int`

## class `ProviderCircuitBreaker`

### `__init__(self, *, failure_threshold: int, cooldown_seconds: float, clock: Callable[[], float] = time.monotonic, serve_error_cooldown_seconds: float | None = None, serve_error_successes_to_close: int = 3, account_cooldown_seconds: float | None = None, provider_label: str | None = None) -> None`

### `account_cooldown_seconds_remaining(self) -> float`

`@property`

Seconds left in the current open window (0 when not open).

### `account_cooldown_elapsed(self) -> bool`

Read-only: an account-level bench would let a dial through.

The account clause of ``allow_request`` (the one not even ``force``
bypasses) without claiming the single half-open probe slot, so a
fallback-leg dial can refuse to re-offer a provider whose credential
is rejecting at account level (HTTP 402) while serve-death and
connect benches stay outside its judgment.

### `state(self) -> str`

`@property`

### `serve_error_bench_seconds(self) -> float`

`@property`

The bench the NEXT serve-death bench would raise (escalation level).

### `cooldown_elapsed(self) -> bool`

Read-only: whether a caller *would* be let through right now.

Mirrors ``allow_request``'s open->half_open cooldown check without
mutating state or claiming the single half-open probe slot, so a
read-only pre-flight check can't itself flip the breaker or starve a
real connection attempt of the probe.

### `allow_request(self, *, max_probes: int = 1, force: bool = False) -> bool`

### `record_success(self, *, respect_open: bool = False, serving: bool = False) -> None`

### `record_failure(self, error_class: str | None = None) -> None`

### `record_serve_failure(self, error_class: str | None = None) -> None`

Open the circuit after a provider died while serving a session.

Serve-time deaths cannot flow through ``record_failure``: a provider
that accepted the upgrade and served audio before dying passes the
connect-time checks, and the next session's successful *connect* calls
``record_success``, resetting the failure counter. Under the reconnect
load a mid-session outage produces (connect -> die -> reconnect ->
die), the counter never reaches ``failure_threshold``, so selection
keeps choosing the provider that stopped serving. A serve-time death
is terminal evidence for the session it killed, so it opens the
circuit for the serve-error cooldown. Re-admission requires more than
one half-open success so a 5xx storm that still accepts connects
cannot flap the breaker every 30s.

``error_class`` is telemetry only (the trip counter's cause label);
it never changes which bench opens.

### `record_rejection(self, reason: str) -> None`

### `record_account_rejection(self, error_class: str | None = None) -> None`

Open the circuit for the account cooldown after an account-level rejection.

An HTTP 402 (payment required / balance exhausted) is not evidence about
connect health — the WebSocket upgrade path rejected the request before
any audio flowed, and it will keep rejecting for the whole credential
until the account is funded. Re-admitting every 30s (connect cooldown)
re-dials a dead account every session; the account bench (default 30m)
makes one probe per half hour the cost of noticing the bill got paid.
A half-open probe failure re-opens for the full account cooldown, and a
single probe success closes (the account is served again the moment it
is actually usable).

### `deferred_result_callbacks(self) -> tuple[Callable[[], None], Callable[[], None]]`

A batch adapter proves health on its first POST, not local construction.

### `release_probe(self) -> None`

Cancellation is not provider failure and must not strand a probe slot.

### `record_account_failure(self, cooldown_seconds: float = 1800, error_class: str | None = None) -> None`

### `observe_serving(self) -> None`

Record that the session admitted against this provider actually served.

A half-open probe under a serve-error bench only closes the breaker once
real serving evidence exists: the owning session calls this when its
socket delivers a transcript or completes its stream. Before that, the
probe's connect-time ``record_success`` keeps the breaker half-open, so
a stream doomed to die mid-session cannot re-open admission.

### `sync_account_identity(self, identity: str) -> None`

Record the credential fingerprint; a changed identity clears account state only.

A credential rotation clears the account bench and restores the
selection evidence it superseded (a half-open snapshot conservatively
re-opens with its original deadline); endpoint-scoped connect/serve
evidence is preserved. The generation bump strands the old
credential's callbacks.

### `reset_selection(self) -> None`

Clear connect/serve evidence only; an armed account bench keeps its deadline.

### `reset(self) -> None`

Clear every bench as if the breaker had just been constructed.

The full clear also drops the recorded account identity and any saved
selection snapshot, so a subsequent ``sync_account_identity`` records
its identity as the first. Bumping the generation strands callbacks
already handed out, exactly like any other superseding transition.

### `replacement_callbacks(self, *, serving: bool) -> tuple[Callable[[], None], Callable[[], None]]`

Callbacks a long-lived session uses to settle ITS admission.

The connect seam answers one question — is the provider reachable —
and a session that later serves (or dies serving) holds the better
evidence. ``serving=True`` closes a serve-death bench; ``serving=False``
releases the probe slot without counting a failure. Stale generations
are ignored, exactly like ``deferred_result_callbacks``.

### `refresh_gauge_if_bench_elapsed(self) -> None`

Publish the gauges when this breaker's active bench has elapsed.

Read-only observation of the clock: only an open bench
whose cooldown has expired republishes (as 0 for both kinds — the next
``allow_request`` would admit a probe). Breaker state is never mutated,
so the periodic refresh below cannot change admit/reject behavior.

**Internal methods**

### `_publish_state(self) -> None`

Mirror the current bench state onto the per-pod gauge. Never raises.

kind=account: the 402/balance bench is actively holding the provider
out (cooldown not yet elapsed). kind=selection: the connect/serve bench
has the circuit fully open. An open bench whose cooldown has already
elapsed publishes 0 for both kinds: the next ``allow_request`` would
flip it half-open and admit a probe, so it is not refusing traffic.
half_open means a probe is in flight — that is admitting traffic, not
refusing it, so neither gauge is set.

### `_active_cooldown(self) -> float`

### `_note_trip(self, error_class: str | None, *, kind: str, was_open: bool) -> None`

Count a real closed/half-open -> open transition by bounded cause.

Observability only: never raises, never mutates state. ``was_open``
suppresses re-arming escalations so one outage counts once per trip,
not once per serve death that extends its bench. Selection evidence
accumulated while an account bench holds the provider lives in the
shadow snapshot and never transitions ``self._state``, so it is not
counted here either.

## Functions

### `circuit_trip_reason(error_class: str) -> str`

Normalize known causes without guessing that capacity is an outage.

Keep the detailed error_class for existing queries. The reason dimension
groups auth/quota, server faults, latency, empty output and connection
failures; capacity and unknown remain explicit rather than misclassified.

### `initialize_stt_circuit_trip_children() -> None`

Pre-create the trip counter's zero children; never raises.

A lazily created counter's first sample already holds an outage's opening
burst and increase() reads it as zero, so the trip a dashboards reads at
breaker-open must exist before the first trip happens.

### `async fallback_socket_is_serving(socket: Any) -> bool`

Return whether a freshly connected fallback socket is actually serving.

Velma accepts the upgrade and only then rejects the stream — an over-quota
account answers ``{"type":"error","error":"Monthly usage limit reached."}``
about 150ms later, which the socket surfaces as ``is_connection_dead``.
Treating that connect as a heal reports ``outcome='recovered'`` for a session
that dies moments afterwards, so the outage never reaches ops (#11752).

### `close_rejected_socket(socket: Any) -> None`

Release a fallback socket that never served.

Deliberately the sync close and not the awaited tail drain: a rejected stream
transcribed nothing, and the drain path is allowed to wait on a provider that
has already gone away — which would stall session setup instead of failing it.

### `serve_bench_seconds(baseline_seconds: float, serve_error_events: int) -> float`

Escalating serve-error bench: baseline doubled per event, capped at 8x.

The cap bounds the ladder at 3 escalation events, so a provider benched in
a long outage is still re-probed every ~24 minutes, never written off.

### `refresh_published_circuit_gauges() -> None`

Re-publish gauges whose selection/account bench elapsed on the clock.

An idle, benched target may receive no next dial to refresh either kind.
Never raises, and never mutates breaker state — this is
the read side observing the clock, not a dial.

### `soniox_circuit_from_env() -> ProviderCircuitBreaker`

Keep the historical env lookup until the configured live chain is enabled.

## Internal functions

### `_register_published_breaker(breaker: 'ProviderCircuitBreaker') -> None`

### `_circuit_gauge_refresh_loop() -> None`

### `_gauge_refresh_iteration() -> None`

One loop turn; never raises.

The loop thread is started once (_gauge_refresh_thread_started stays true),
so an iteration that escapes kills the refresh for the life of the process
and kind=account sticks at 1. list(_published_breakers) itself can raise —
a WeakSet mutated mid-iteration surfaces as RuntimeError — so the guard
wraps the whole iteration, not just the per-breaker publishes.
