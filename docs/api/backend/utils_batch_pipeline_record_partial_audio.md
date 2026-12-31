# `utils.batch_pipeline.record_partial_audio`

<small>`utils/batch_pipeline/record_partial_audio.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_partial_audio.py)</small>

Sample-exact retained coverage: late runs recognize only new stored audio.

**`RATE`** = `16000`


## Functions

### `digest(value)`

### `inventory_digest(chunks)`

### `union(ranges)`

### `missing_units(units, coverage)`

Subtract *actual reference frames*, never padded unit wall-clock spans.

All coordinates are integer 16kHz frames, including coverage persisted
between runs. Sources and digests stay pinned; only slice offsets change.
