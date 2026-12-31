# `utils.llm.vertex_reservation_state`

<small>`utils/llm/vertex_reservation_state.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/vertex_reservation_state.py)</small>

Bounded reservation evidence in shared Redis or an explicitly local store.

No customer data, ADC, or network at import time. Missing configuration uses
process-local evidence; a configured Redis outage fails open, never replaying
cached negative state. Both storage modes use the same strict reducer.

**`UNKNOWN_SHARED_ALERT_SECONDS`** = `6 * 3600`

**`UNKNOWN_SHARED_ALERT_REPEAT_SECONDS`** = `3600`

**`UNKNOWN_SHARED_REQUESTS`** = `Counter('omi_vertex_reservation_unknown_shared_total', 'Shared requests while a declared reservation with shared unknown`


## class `ReservationState`

### `__init__(self, client: Any = None) -> None`

### `client(self) -> Any`

### `key() -> str`

`@staticmethod`

### `note_request(self, model: str, capacity: str, state: State) -> None`

Bounded warning on actual shared dispatch after six hours unknown.

The first-request timestamp is carried into the next evidence transaction;
reads merge its earliest value across replicas. No request content/identity.

### `async transact(self, model: str = '', outcome: str = '', *, claim: bool = False, probe_model: str = '', fresh_seconds: float | None = None) -> tuple[dict[str, State], str | None]`

### `async refresh(self, probe: Probe | None = None, *, timeout_seconds: float = 1.6, apply_overrides: bool = True, probe_model: str = '', fresh_seconds: float | None = None) -> dict[str, State]`

Refresh routing state, optionally probing one model at admission freshness.

Targeted claims bypass the routing snapshot: ACTIVE lasts 24 hours and
cannot answer whether Dream's much shorter evidence window has elapsed.
They use raw evidence, independent of desktop routing overrides; the
caller owns their kill switch. Freshness and the existing per-model
lease are checked atomically.

### `async dream_headroom(self, model: str, *, fresh_seconds: float, utilization_limit: float) -> str | None`

Strict shared evidence for background admission, without operator/local overrides.

A utilization producer may SET EX `<key>:dedicated-utilization:<model>` to
{"utilization": fraction, "observed_at": Redis epoch seconds}. Absence
selects the saturation-only policy; malformed/stale samples always wait.
Existing reservation observations do not measure utilization.

### `async aclose(self) -> None`

### `async record(self, model: str, capacity: str, status: int, traffic_type: str | None, *, timeout_seconds: float = 0.3) -> None`

### `async record_response(self, model: str, capacity: str, response: httpx.Response) -> bool`

**Internal methods**

### `_check_scope(self) -> None`

### `_advance(self, doc: dict[str, Any], now: float, model: str, outcome: str, claim: bool, pending: dict[str, float], probe_model: str = '', fresh_seconds: float | None = None) -> tuple[dict[str, Any], dict[str, tuple[State, str]], str | None]`

### `_log_probe_claim(self, doc: dict[str, Any], now: float, selected: str | None, probe_model: str) -> None`

### `_committed(self, before: dict[str, Any], after: dict[str, Any], states: dict[str, tuple[State, str]], now: float, pending: dict[str, float], storage: str) -> None`

### `async _run_probe(self, model: str, probe: Probe, key: str, *, respect_overrides: bool = True) -> None`

## Functions

### `discovery_models(env: Mapping[str, str]) -> frozenset[str]`

Operator pins suppress automatic discovery; per-model auto is explicit.

### `effective_states(observed: Mapping[str, State], env: Mapping[str, str], *, admission: bool = False) -> dict[str, State]`
