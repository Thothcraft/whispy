# `utils.batch_pipeline.projection_parts`

<small>`utils/batch_pipeline/projection_parts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_parts.py)</small>

Partition encrypted output with the exact legacy sync VAD grouping policy.

## Functions

### `stamp_speaker(segment, item, payload, authoritative, batch_segment_id)`

Keep source timing alongside the provider partition through re-scoping.

### `bounded_projection_words(words, duration)`

Intersect validated model clocks with PCM before deriving part geometry.

### `align_projection_words(words, payload, segment_id)`

Preserve provider grouping while keeping point words out of voice evidence.

### `split_result(item, payload)`

## Internal functions

### `_recovery_part_id(item, index)`
