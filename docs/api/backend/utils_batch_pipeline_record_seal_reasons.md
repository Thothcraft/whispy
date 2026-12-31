# `utils.batch_pipeline.record_seal_reasons`

<small>`utils/batch_pipeline/record_seal_reasons.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_seal_reasons.py)</small>

Closed, counts-only proof diagnostics. Never retain exception text.

**`TAIL_GAP_BUCKETS`** = `frozenset({'under_1s', '1_to_5s', '5_to_30s', '30_to_120s', 'over_120s', 'negative_or_unknown'})`

**`PROOF_REASONS`** = `frozenset({'tail_lagging', 'tail_lost_or_unproven', 'overlap_conflict', 'decode_or_checksum', 'budget_limit', 'finish_mi`

**`_MESSAGES`** = `{'retained capture tail not durable yet': 'tail_lagging', 'retained capture not durable yet': 'tail_lost_or_unproven', '`


## class `TailGapRefusal(ValueError)`

### `__init__(self, bucket)`

## Functions

### `tail_gap_bucket(finished_at, end)`

Diagnostic only: no timestamps or exact gaps leave the proof process.

Boundaries are [0, 1), [1, 5), [5, 30), [30, 120], (120, infinity).

### `proof_reason(error)`

### `proof_diagnostics(error)`
