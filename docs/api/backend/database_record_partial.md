# `database.record_partial`

<small>`database/record_partial.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/record_partial.py)</small>

Partial finish and serial continuation; no complete-seal authority.

**`PAYER_REFUSALS`** = `Counter('omi_record_audio_partial_byok_refusals_total', 'Partial finishes refused for BYOK')`


## Functions

### `continuation_refusal(store, pending)`

Fresh row/payer read immediately before continuation storage IO.

### `finish_partial(store, path, *, reason, proof, now, register = None, preview = False, retry_aged = False)`

Fresh transactional fence, including producer completion during planning.

The complete planner's refusal is diagnostic only. This path checks its own
age, producer and privacy authorities and can only write a partial marker.

### `update_run(store, pending, barrier, expected_run, run, *, now, applied = False)`

CAS the coordinator and marker in one transaction; never overwrite text.
