# `utils.stt.soniox_wire_metrics`

<small>`utils/stt/soniox_wire_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/soniox_wire_metrics.py)</small>

Bounded ON-only Soniox wire-ledger correctness cohorts.

## class `SonioxWireMetrics(NamedTuple)`

- **`checkpoints`** = `Counter`
- **`holes`** = `Counter`
- **`hole_samples`** = `Counter`
- **`intervals`** = `Counter`

## class `SonioxGateMetrics(NamedTuple)`

- **`controls`** = `Counter`
- **`association_lost`** = `Counter`
- **`sockets`** = `Gauge`
- **`recoveries`** = `Counter`

## Functions

### `finalize_gate_metrics() -> SonioxGateMetrics`

Successful controls and active socket occupancy; fixed label sets only.

### `ordered_finalize_metrics() -> Counter`

One bounded family, registered only by the new enabled clock.

### `wire_metrics() -> SonioxWireMetrics`

Register only on an ON clock or bound wire epoch; OFF has no new series.
