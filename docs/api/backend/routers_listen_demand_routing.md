# `routers.listen.demand_routing`

<small>`routers/listen/demand_routing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/demand_routing.py)</small>

Session policy and wall-time metering for phase-4 demand-driven live STT.

**`PRESENCE_LEASE_SECONDS`** = `30.0`

**`NON_ADMITTED_HEARTBEAT_SECONDS`** = `10.0`


## class `DemandPolicy`

### `__init__(self, clock: Callable[[], float] = time.monotonic)`

### `observe(self, payload: Mapping[str, Any]) -> None`

### `decide(self, *, enabled: bool, visible: bool, consumer: bool | None) -> str`

### `ready(self, current: str, desired: str, dwell: float) -> bool`

### `switched(self) -> None`

## class `LiveDemandRouting`

### `__init__(self, receiver, *, eligible: bool)`

### `window_permitted(self) -> bool`

`@property`

### `observe(self, payload) -> None`

### `cohort(self) -> str`

`@property`

### `async publish(self, *, tolerate_miss: bool = True) -> bool`

### `async can_admit_window(self) -> bool`

### `meter(self) -> None`

### `async run(self) -> None`

### `close(self) -> None`

**Internal methods**

### `_presence_due(self) -> bool`

### `_consumer_unavailable(self) -> None`

## Functions

### `attach_live_demand(receiver) -> LiveDemandRouting | None`

### `ineligible_reason(host) -> str | None`

The first admission condition this host fails, in the order
``capture_demand_admission`` checks them; None when it fails none.

Telemetry only (the ``ineligible_reason`` label on the demand sessions
metric). Eligibility itself stays the conjunction below, so this never
decides admission; it only names why a session is in the ineligible cohort.

### `capture_demand_admission(host) -> DemandTelemetry | None`
