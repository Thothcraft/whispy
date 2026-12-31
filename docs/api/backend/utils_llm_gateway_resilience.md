# `utils.llm.gateway_resilience`

<small>`utils/llm/gateway_resilience.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/gateway_resilience.py)</small>

Bound gateway transport failures before they become user-visible stalls.

The gateway is an optional serving hop: a transport failure may use the legacy
provider, but it must never make every subsequent feature call wait for the
upstream client timeout.  This module owns the process-local circuit state and
the transport deadline used by every gateway-first client.

**`GATEWAY_CONNECT_TIMEOUT_SECONDS_ENV`** = `'OMI_LLM_GATEWAY_CONNECT_TIMEOUT_SECONDS'`

**`GATEWAY_FIRST_BYTE_TIMEOUT_SECONDS_ENV`** = `'OMI_LLM_GATEWAY_FIRST_BYTE_TIMEOUT_SECONDS'`

**`GATEWAY_CIRCUIT_FAILURE_THRESHOLD_ENV`** = `'OMI_LLM_GATEWAY_CIRCUIT_FAILURE_THRESHOLD'`

**`GATEWAY_CIRCUIT_COOLDOWN_SECONDS_ENV`** = `'OMI_LLM_GATEWAY_CIRCUIT_COOLDOWN_SECONDS'`

**`DEFAULT_GATEWAY_CONNECT_TIMEOUT_SECONDS`** = `3.0`

**`DEFAULT_GATEWAY_FIRST_BYTE_TIMEOUT_SECONDS`** = `15.0`

**`DEFAULT_GATEWAY_CIRCUIT_FAILURE_THRESHOLD`** = `2`

**`DEFAULT_GATEWAY_CIRCUIT_COOLDOWN_SECONDS`** = `30.0`


## class `GatewayCircuitBreaker`

A small lock-protected circuit breaker for one backend process.

### `__init__(self, *, failure_threshold: int | None = None, cooldown_seconds: float | None = None, monotonic: Callable[[], float] = time.monotonic) -> None`

### `allow_request(self) -> bool`

### `record_transport_success(self) -> None`

### `record_transport_failure(self) -> None`

### `reset(self) -> None`

Clear state for hermetic process-local tests.

## Functions

### `gateway_transport_timeout() -> httpx.Timeout`

Return the shared bounded gateway transport timeout.

``read`` is the SDK's first-response-byte deadline and also remains the
maximum silent interval while a streamed response is active.  A successful
stream is never replayed through the legacy provider after output begins.

### `gateway_connect_timeout_seconds() -> float`

### `gateway_first_byte_timeout_seconds() -> float`

### `observe_gateway_first_byte(*, feature: str, started_at: float, outcome: str) -> None`

Observe the bounded gateway hop without adding a serving dependency on metrics.

## Internal functions

### `_positive_float(env_var: str, default: float) -> float`

### `_positive_int(env_var: str, default: int) -> int`

### `_set_circuit_metric(open_: bool) -> None`
