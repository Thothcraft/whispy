# `utils.batch_pipeline.route_selection`

<small>`utils/batch_pipeline/route_selection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/route_selection.py)</small>

Admission-time STT route selection across GPU and vendors (all-vendor routing, slice B).

``select_route`` replaces intake's direct ``provider_stt_admission.resolve_route`` call. Outside the
vendor-routing cohort, with the kill switch off, or for an owner whose legacy sync is still
on, it returns ``resolve_route`` itself, so today's routing is unchanged byte for byte. Inside
the cohort it reads the route table (configured -> last valid -> builtin), keeps only the
options code-owned capability admits, applies vendor health and the GPU floor share, then
picks the cheapest (or first, for an ordered table) route that is not failover-only. When
GPU would win but its ring is past the fresh-backlog SLO (``gpu_overflow``), a fresh unit
starts on the next healthy primary vendor instead.

Selection only chooses where a unit starts. It never mints a vendor intent: the provider
stage owns paid-once, failover and ``vendor_held``. A vendor that is unhealthy at admission
is skipped; when no capable route is healthy the unit still takes its first capable vendor
route and the stage holds it with its audio, so an outage never stops admission.

## class `RouteDecision`

What intake stamps (``route``) plus why, for metrics and the provider stage.

Decorators: `dataclass(frozen=True)`

- **`route`** = `SttRoute`
- **`selected`** = `str`
- **`reason`** = `VendorRouteReason`
- **`table_version`** = `str`
- **`failover`** = `tuple[str, ...]`

## class `_TableCache` *(internal)*

Parses each distinct payload once; the ladder keeps last-valid across payloads.

### `__init__(self) -> None`

### `resolve(self, raw: str | None) -> tuple[contracts.RouteTable, VendorRouteTableOutcome]`

## Functions

### `configure_health(health: contracts.VendorHealth) -> None`

Bind an explicit ``VendorHealth`` (tests, tools); serving binds slice C's via ``serving_health``.

### `serving_health() -> contracts.VendorHealth`

The process's vendor health: slice C's cross-pod service reading the served table's route
configs (daily caps, monthly budgets), bound once on first use unless one was configured.

Admission selection and the provider stage share it, so an outage steers new units to GPU
where it is capable and a configured cap is enforced at the mint.

### `current_table() -> tuple[contracts.RouteTable, VendorRouteTableOutcome]`

### `route_allowed(service: str) -> bool`

Health gate for one route; GPU always passes. Never raises.

### `decide(table: contracts.RouteTable, language: str | None, *, byok: bool, uid: str, gpu_saturated: Callable[[], bool] | None = None) -> RouteDecision | None`

Selection over one table; ``None`` when the table offers no capable route.

``gpu_saturated`` is the capacity input (``gpu_overflow``): asked only when GPU would be chosen
as a primary and another healthy primary vendor exists, outside the GPU floor share. When it
answers true the unit starts on that vendor instead (``GPU_OVERFLOW``).

### `failover_vendors(language: str | None, exclude: frozenset[str] | set[str] = frozenset()) -> tuple[str, ...]`

Vendor routes the provider stage may fail a unit over to, in table row order.

Capable and healthy now, from the currently served table (kill switch: builtin), minus
``exclude`` (vendors already attempted). The stage still applies ``check_new_attempt``.
Never raises: on any error there is no failover candidate and the stage holds the unit.

### `select_route(language: str | None, *, byok: bool, uid: str, batch_percent: float, vendor_eligible: bool, gpu_saturated: Callable[[], bool] | None = None) -> RouteDecision`

The admission route for one upload. Never raises past today's routing.

``vendor_eligible`` is false while the owner's legacy sync is on: the provider route only
exists once legacy is draining or dark (intake), so those owners keep today's routing.
``gpu_saturated`` (intake passes it for configured priorities) enables GPU-capacity overflow.

### `route_decision_fields(decision: RouteDecision) -> dict[str, Any]`

Bounded, id-free fields for logs and the job record (slice D may persist them).

## Internal functions

### `_builtin(language: str | None, byok: bool, reason: VendorRouteReason) -> RouteDecision`

### `_as_stt_route(selected: str, language: str | None, byok: bool) -> SttRoute`

### `_price(table: contracts.RouteTable, route: str) -> float`

### `_primary(table: contracts.RouteTable, capable: list[str], primaries: list[str]) -> tuple[str, VendorRouteReason]`

### `_in_cohort(uid: str, percent: float) -> bool`

### `_table_decision(language: str | None, *, byok: bool, uid: str, gpu_saturated: Callable[[], bool] | None = None) -> RouteDecision`

### `_log_shadow(language: str | None, *, byok: bool, uid: str, served: RouteDecision, gpu_saturated: Callable[[], bool] | None = None) -> None`

Decision quality for the shadow step: computed, logged without ids, never served.
