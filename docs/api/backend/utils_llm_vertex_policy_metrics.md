# `utils.llm.vertex_policy_metrics`

<small>`utils/llm/vertex_policy_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/vertex_policy_metrics.py)</small>

Bounded, content-free telemetry for automatic managed 2.5 retirement.

**`MANAGED_25_ATTEMPTS`** = `Counter('omi_vertex_managed_25_attempts_total', 'Managed 2.5 Flash generation dispatches', ['lane', 'traffic_type'])`

**`UNEXPECTED_25_PAYGO`** = `Counter('omi_vertex_managed_25_on_demand_responses_total', 'Managed 2.5 responses unexpectedly reporting ON_DEMAND', ['l`

**`POLICY_DECISIONS`** = `Counter('omi_vertex_routing_decisions_total', 'Managed reservation routing decisions', ['lane', 'action'])`

**`NON_DREAM_FLASH_AFTER_CUTOVER`** = `Counter('omi_vertex_non_dream_flash_after_cutover_attempts_total', 'Forbidden non-Dream Flash generation attempts after `


## Functions

### `observe_forbidden_flash(model: str, capacity: str, lane: str) -> None`

### `observe_decision(lane: str, action: str) -> None`

### `observe_dispatch(model: str, capacity: str, lane: str) -> None`

### `observe_reported_traffic(model: str, traffic_type: str | None, lane: str) -> None`
