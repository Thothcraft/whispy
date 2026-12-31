# `utils.batch_pipeline.record_partial`

<small>`utils/batch_pipeline/record_partial.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_partial.py)</small>

Resumable partial admission on the real batch worker and projection path.

**`RERUNS`** = `Counter('omi_record_audio_partial_reruns_total', 'Observed partial continuation outcomes', ['phase', 'outcome'])`


## class `PartialRerunOutcome(StrEnum)`

- **`UNKNOWN`** = `'unknown'`
- **`SCHEDULED`** = `'scheduled'`
- **`COMPLETED`** = `'completed'`
- **`UNCHANGED`** = `'unchanged'`
- **`NO_NEW_AUDIO`** = `'no_new_audio'`
- **`WAITING`** = `'waiting'`
- **`STATE_CHANGED`** = `'state_changed'`
- **`BOUNDED`** = `'bounded'`
- **`RETRY`** = `'retry'`
- **`PRIVACY_REFUSED`** = `'privacy_refused'`
- **`BYOK_REFUSED`** = `'byok_refused'`
- **`DISCARDED_REFUSED`** = `'discarded_refused'`
- **`RETIRED`** = `'retired'`

## Functions

### `event(outcome, *, late = False)`

### `record_failure(error, *, privacy = False, run = None)`

### `seed_for(pending)`

### `page_content(run)`

### `unit_coverage(units)`

### `async prepare_run(store, pending, current, barrier, client, artifacts, units_reader, now)`

### `async drain_partial(store, pending, current, client, artifacts, units_reader, *, now, provider_outbox_factory = None)`

### `async admit_page(store, pending, current, barrier, artifacts, plan, run, units, content, now, *, provider_outbox_factory = None)`
