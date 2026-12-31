# `utils.stt.connect_metrics`

<small>`utils/stt/connect_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/connect_metrics.py)</small>

Bounded per-provider live-STT connection-attempt counters.

Both connect paths record here: the legacy fixed-order walk in
``utils.stt.streaming.connect_stt_socket_with_fallback`` and the configured
chain in ``utils.stt.live_chain``. The 2026-09-26 incident left
``omi_stt_leg_attempts_total`` empty in prod because only the configured chain
(which was off) emits it; this counter is emitted on every connect path so a
leg-error alert can never again read a permanently empty series.

Labels are closed sets: provider tokens bounded by the stream-close vocabulary,
and an ``error_class`` folded from the bounded failure reasons both paths
already compute. Raw vendor messages never reach a label.

**`CONNECT_SUCCESS`** = `'success'`

**`CONNECT_FAILURE`** = `'failure'`

**`ERROR_CLASS_BUDGET`** = `'budget'`

**`ERROR_CLASS_AUTH`** = `'auth'`

**`ERROR_CLASS_SERVER_ERROR`** = `'server_error'`

**`ERROR_CLASS_TIMEOUT`** = `'timeout'`

**`ERROR_CLASS_RATE_LIMITED`** = `'rate_limited'`

**`ERROR_CLASS_CAPABILITY`** = `'capability'`

**`ERROR_CLASS_OTHER`** = `'other'`

**`ERROR_CLASS_NONE`** = `'none'`

**`STT_CONNECT_ERROR_CLASSES`** = `frozenset({ERROR_CLASS_BUDGET, ERROR_CLASS_AUTH, ERROR_CLASS_SERVER_ERROR, ERROR_CLASS_TIMEOUT, ERROR_CLASS_RATE_LIMITED`

**`_REASON_ERROR_CLASS`** = `{'quota': ERROR_CLASS_BUDGET, 'budget': ERROR_CLASS_BUDGET, 'provider_budget_exhausted': ERROR_CLASS_BUDGET, 'auth': ERR`


## Functions

### `connect_error_class(reason: Optional[str]) -> str`

Fold a bounded connect-failure reason onto the closed error-class set.

### `record_stt_provider_connect(*, provider: str, outcome: str, reason: Optional[str] = None) -> None`

Increment ``omi_stt_provider_connect_total``. Never raises.

``outcome`` is ``success`` or ``failure``; ``reason`` is the bounded
failure vocabulary (ignored for successes, which carry ``none``).

### `initialize_stt_provider_connect_children() -> None`

Pre-create the success/failure children for every known provider.

A counter series only exists after its first increment; touching ``labels``
instantiates the child at 0 without counting a phantom attempt, so a
provider that has never failed is queryable (and the emitter provably
alive) from process start. Never raises.
