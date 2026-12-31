# `utils.record_projection_rebuild`

<small>`utils/record_projection_rebuild.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/record_projection_rebuild.py)</small>

Bounded playback-metadata maintenance pass for the existing repair CronJob.

**`MAX_PER_PASS`** = `128`

**`MAX_COLLECTION_MARKERS`** = `10000`

**`NO_OBJECTS_MAX_AGE_SECONDS`** = `7 * 86400`

**`BACKLOG`** = `Gauge('omi_projection_rebuild_marker_count', 'Bounded marker count; saturated at collection limit plus one')`

**`OLDEST`** = `Gauge('omi_projection_rebuild_oldest_age_seconds', 'Oldest marker age in the bounded collection scan')`

**`AT_CAPACITY`** = `Gauge('omi_projection_rebuild_at_capacity', 'Marker collection exceeds its maintenance limit')`

**`PRESSURE_BLOCKED`** = `Gauge('omi_projection_rebuild_pressure_blocked', 'Observed empty-marker retirement blocked by producer fences under pres`


## Functions

### `run(*, mode = 'apply', budget, firestore_client = None, report = None)`

### `run_job(*, seconds = 60)`
