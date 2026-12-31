# `services.home_health_repair`

<small>`services/home_health_repair.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/home_health_repair.py)</small>

Repair a missing Home summary obligation through existing delivery policy.

**`GENERATION_FIELDS`** = `('record_projection_revision', 'sync_content_revision', 'finalization_job_id', 'finalization_revision')`

**`DISCOVERY_FIELDS`** = `tuple(dict.fromkeys((*METADATA_FIELDS, 'content_word_units', *GENERATION_FIELDS)))`

**`APPLY_METADATA_FIELDS`** = `(*DISCOVERY_FIELDS, 'summary_lane')`

**`APPLY_CARD_FIELDS`** = `(*CARD_FIELDS, 'structured.sections')`


## Functions

### `generation(row)`

### `candidate(row, *, now)`

Cheap scan fence. The masked survey can admit a candidate for rechecking only.

### `commit(client, transaction, ref, uid, expected, *, now)`

Recheck all fences in the conflict set before updating scheduling metadata.

### `arm(client, ref, uid, expected, *, deadline, execute_before)`

## Internal functions

### `_eligible_metadata(row, *, now)`

### `_missing_summary(row)`

### `_pending(row, now)`
