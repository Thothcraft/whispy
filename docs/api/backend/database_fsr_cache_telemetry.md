# `database.fsr_cache_telemetry`

<small>`database/fsr_cache_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/fsr_cache_telemetry.py)</small>

Persistence-layer access to the shared fallback counter, without business imports.

**`OMI_FALLBACK_TOTAL`** = `Counter('omi_fallback_total', 'Fallback / resilience transitions by component, path, reason, and outcome', ['component',`


## Functions

### `record_fallback(*, component: str, from_mode: str, to_mode: str, reason: str, outcome: str, log: logging.Logger) -> None`
