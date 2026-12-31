# `utils.batch_pipeline.no_speech_coverage`

<small>`utils/batch_pipeline/no_speech_coverage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/no_speech_coverage.py)</small>

Prove retained PCM coverage before a no-speech classification can hide a row.

Coordinates use the retained-unit 16 kHz sample grid. Only byte-identical
intersection frames may be deduplicated; conflicting overlaps refuse proof.

**`RATE`** = `16000`

**`TOLERANCE_FRAMES`** = `320`


## class `CoverageIncomplete(ValueError)`

Content-free refusal: no complete, unambiguous capture coverage.

## Functions

### `capture_bounds(row, max_seconds)`

### `source_start(ref, pcm)`

### `covered_pcm(row, sources, max_seconds)`

## Internal functions

### `_number(value)`
