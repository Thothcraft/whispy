# `utils.capture.batch_coverage`

<small>`utils/capture/batch_coverage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/capture/batch_coverage.py)</small>

Source-frame provenance across batch packing, without capture-clock inference.

**`MAX_RUNS`** = `32`


## Functions

### `prepare(uid, wavs, frames, context)`

### `piece_runs(mapping, source_start, count, unit_start, context)`

Only full source frames in canonical mono 16k audio have a projection.

### `provenance_unit(unit, runs)`

### `decode_for_intake(paths, max_seconds, uid, context, *, decoder)`

### `covered_response()`

### `claims_for_segments(incoming, manifest, *, capture_at)`

Receipts for frame interiors actually represented by projected words.

### `admit_projection(uid, incoming, manifest, *, capture_at)`

Projection race recheck. Never drops a partially covered segment.

### `record_projection(uid, incoming, assigned, manifest, *, capture_at, survivors = None)`

### `optional_manifest(projector, item, hint)`

Provider units carry the same authenticated context as GPU units.
