# `whispy-sensor-csi.whispy_sensor_csi.observations`

<small>`whispy-sensor-csi/whispy_sensor_csi/observations.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-sensor-csi/whispy_sensor_csi/observations.py)</small>

Canonical metadata for legacy ESP serial observations.

Classification uses explicit host source configuration. Unknown sources stay
unclassified; proximity, packet shape, and the existence of a TX are not proof
of a direct propagation path. Legacy payloads remain available to consumers.

## Functions

### `normalize_observation(payload_type: str, payload: Mapping[str, Any], config: Mapping[str, Any], *, component_id: str, received_at: float) -> dict[str, Any]`

## Internal functions

### `_mac(value: Any) -> str | None`
