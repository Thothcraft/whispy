# `utils.observability.fair_use`

<small>`utils/observability/fair_use.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/fair_use.py)</small>

Read-path fair-use dwell samples and committed decay transitions, with closed labels.

**`STAGES`** = `('none', 'warning', 'throttle', 'restrict')`

**`DECAYS`** = `(('restrict', 'throttle'), ('throttle', 'warning'), ('warning', 'none'))`

**`STAGE_DWELL_SECONDS`** = `Gauge('omi_fair_use_stage_dwell_seconds', 'Dwell of the last authoritative fair-use row read per stage; legacy rows use `

**`STAGE_DECAY_TOTAL`** = `Counter('omi_fair_use_stage_decay_total', 'Persisted fair-use stage expiry transitions.', ['from_stage', 'to_stage'])`


## Functions

### `observe_stage_dwell(stage: str, seconds: float) -> None`

### `record_decay(from_stage: str, to_stage: str) -> None`
