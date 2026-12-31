# `utils.readiness`

<small>`utils/readiness.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/readiness.py)</small>

Reusable readiness/drain gate for the pusher process.

A module-level singleton (:data:`ReadinessGate`) tracks whether the process is
serving new traffic or draining for shutdown. It is intentionally dependency-free
so it can be reused by the pusher process (wired today) and, without pulling in
routers or database modules, the llm-gateway (planned) as well.

Honest availability model: flipping to DRAINING only stops NEW connections
(readiness fails so the LB stops sending new traffic; new WebSockets are rejected
at the app). In-flight WebSocket sessions are NOT migrated across a cutover over
the proxied ALB+NEG path; they are cut by the load balancer per BackendConfig
connectionDraining and reconnect through backend-listen. Never treat drain as
sub-second or zero-session-impact.

**`_STATE_SERVING`** = `'SERVING'`

**`_STATE_DRAINING`** = `'DRAINING'`


## class `_ReadinessGate` *(internal)*

Thread-safe singleton readiness/drain state.

``begin_drain`` is idempotent: the first call atomically flips SERVING ->
DRAINING, records the monotonic drain start, and exports the gauge flip; every
subsequent call is a no-op (NOT an error). Idempotency lets the preStop drain
hook and the SIGTERM-driven lifespan shutdown both invoke it safely without
coordinating.

### `__init__(self) -> None`

### `is_serving(self) -> bool`

### `begin_drain(self) -> None`

Atomically flip SERVING -> DRAINING and export the gauge flip.

Idempotent: a no-op (not an error) when already draining, so the preStop
drain hook and the lifespan shutdown path can both call it. Records
``drain_started_monotonic`` exactly once.

### `drain_age_seconds(self) -> float | None`

Seconds since drain began (monotonic), or ``None`` while still serving.

### `reset_for_test(self) -> None`

Test-only: return to SERVING, clear the drain start, restore gauges.

**Internal methods**

### `_export_drain_gauges() -> None`

`@staticmethod`

### `_export_serving_gauges() -> None`

`@staticmethod`
