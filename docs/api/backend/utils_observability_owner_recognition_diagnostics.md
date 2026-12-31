# `utils.observability.owner_recognition_diagnostics`

<small>`utils/observability/owner_recognition_diagnostics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/owner_recognition_diagnostics.py)</small>

Observation only: bounded generation summaries, no scheduling or identity authority.

**`_LIVE_PROGRESS`** = `frozenset(('enqueued', 'published', 'profile_loaded', 'scores_generated', 'comparison'))`

**`_UNBOUND`** = `object()`

**`PROOF_REFUSALS`** = `_counter('omi_owner_recognition_proof_refusals_total', 'Resolver proof refusals by closed reason.', 'reason')`

**`FINAL_PASS_AVAILABILITY`** = `_counter('omi_owner_recognition_final_pass_availability_total', 'Final-pass admission and dependency availability per in`

**`BATCH_EMBEDDINGS`** = `_counter('omi_owner_recognition_batch_embeddings_total', 'Replacement batch-label embedding work, not GPU seconds.', 'ou`


## class `LiveGeneration`

### `__init__(self, **ids)`

### `add(self, key, amount = 1)`

### `observe(self, reason, scope = '')`

### `stop(self, reason, pending_queue, pending_tasks)`

## class `LiveDiagnostics`

### `__init__(self, host)`

### `begin(self, conversation, generation)`

### `observe(self, reason, scope = '')`

### `budget(self, cap)`

### `profile(self, row, eligible, failed, available, failures)`

### `snapshot(self, conversation)`

### `boundary_snapshot(self, conversation)`

Claim one optional standalone flush per generation, before any await.

Only closed generations can claim a boundary. Failed attempts are not
retried; existing identity/processing writes may still carry the summary.

### `flush_failed(self, snapshot)`

### `checkpoint(self, conversation, queue, tasks)`

### `stop(self, reason, queue, tasks)`

## Functions

### `log_summary(event, data)`

### `observe_match(fn)`

### `observe_query(fn)`

### `live_comparison(distances, evidence_seconds)`

### `resolver_reason(reason)`

### `resolver_counts(**counts)`

### `observe_resolver(fn)`

### `final_pass_availability(outcome)`

### `batch_embedding(outcome)`

## Internal functions

### `_live_row(default: 'LiveGeneration | None' = None) -> 'LiveGeneration | None'`

### `_counter(name, description, label) -> Counter`
