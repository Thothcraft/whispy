# `utils.observability.delivery`

<small>`utils/observability/delivery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/delivery.py)</small>

Content-free delivery terminal counters. No alarm is armed by this module.

**`DELIVERY_OUTCOME`** = `Counter('omi_delivery_outcome_total', 'Durable summary, sync processing and action export terminal attempts', ['kind', '`

**`KINDS`** = `frozenset({'summary', 'sync', 'action_item_export'})`

**`OUTCOMES`** = `reason_values(DeliveryOutcome)`


## Functions

### `record_delivery(kind: str, outcome: str, count: int = 1) -> None`

### `observe_action_export(function: AsyncFunction) -> AsyncFunction`

Count the public single-item or batch terminal once, including no-ops.

### `summary_terminal_outcome(existing: dict[str, Any], write: dict[str, Any]) -> str | None`

Classify final committed processing output; no state/receipt changes.

### `observe_sync_failures(function: SyncFunction) -> SyncFunction`

Successful/deferred returns are counted explicitly at their sites.

### `sync_result(outcome: str) -> None`

`@overload`

### `sync_result(outcome: str, result: Result) -> Result`

`@overload`

### `sync_result(outcome: str, result: Any = None) -> Any`

### `sync_defer(context: dict[str, Any] | None, reason: str) -> None`

### `sync_refreshed(row: dict[str, Any] | None, decode: Callable[[dict[str, Any]], Result], present: Callable[[Any], bool]) -> Result | None`

### `sync_done(result: Result) -> Result`

## Internal functions

### `_sync_outcome(value: Any, present: Callable[[Any], bool]) -> str`
