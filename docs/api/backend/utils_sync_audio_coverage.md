# `utils.sync.audio_coverage`

<small>`utils/sync/audio_coverage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/audio_coverage.py)</small>

Source-frame audio coverage planner for the WAL sync consumer.

Pure functions only: no I/O, no imports beyond stdlib. Every output is either
validated absolute source-frame intervals or an abstention; missing, malformed,
conflicting, or out-of-bounds evidence never removes audio.

**`MAX_DECODED_FRAMES`** = `360000`

**`MAX_RECEIVED_INTERVALS`** = `32`

**`MAX_OUTPUT_INTERVALS`** = `32`

**`MAX_RUNS_PER_ENVELOPE`** = `32`

**`MAX_ENVELOPES`** = `13`

**`MAX_CONTEXT_SECONDS`** = `0.25`

**`_CLAIM_CODECS`** = `('pcm16', 'opus')`

**`_LIVE_COVERAGE`** = `('mapped', 'incomplete')`


## Functions

### `validated_live_ranges(claim: Mapping, envelopes: Sequence[Mapping], *, wal_start_seconds: object = None, frame_samples: Sequence[int] | None = None) -> tuple[tuple[int, int], ...] | None`

### `plan_unreceived_frames(frame_samples: Sequence[int], live_received_ranges: Sequence[tuple[int, int]], *, frame_start: int = 0, sample_rate: int = 16000, context_seconds: float = 0.25) -> tuple[tuple[int, int], ...] | None`

Absolute source-frame intervals to KEEP after subtracting live receipts.

Returns () when every decoded frame is positively proven live-received, None
to abstain (caller keeps the original file untouched). Kept intervals never
concatenate covered gaps: each may expand only into adjacent covered frames,
whole frames only, capped per side by context_seconds of sample budget.

## Internal functions

### `_is_int(value: object) -> bool`

### `_valid_capture_root(root: object) -> bool`

### `_validate_claim(claim: Mapping) -> bool`

### `_run_matches_claim(run: Mapping, root: str, epoch: int) -> bool`

### `_validated_received_ranges(claim: Mapping, envelopes: Sequence[Mapping]) -> tuple[tuple[int, int], ...] | None`

Positive live-received source-frame intervals for one WAL file claim.

Returns () when no envelope proves any received frame (caller keeps all
audio), None when matching evidence exists but is malformed or conflicting
(caller abstains from the coverage consumer entirely). Envelopes for other
roots/epochs, unknown capabilities, or non-live origins contribute nothing.
