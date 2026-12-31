# `utils.sync.committed_coverage`

<small>`utils/sync/committed_coverage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/committed_coverage.py)</small>

Committed-only lifetime validator for the WAL audio coverage consumer.

Pure functions only: no I/O, no imports beyond stdlib. A committed transcript
proof authorizes suppression only inside its validated capture lifetime, and
only where the actual decoded WAL geometry and basename wall clock independently
reproduce the proof's anchors. Anything missing, malformed or conflicting
abstains the whole batch — partial guesses never remove audio.

**`MAX_LIFETIME_HISTORY`** = `16`

**`MAX_COMMITTED_RUN_SECONDS`** = `30.0`

**`MAX_COMMITTED_RUNS`** = `32`

**`MAX_ENVELOPES`** = `13`

**`MAX_DECODED_FRAMES`** = `360000`

**`_PROOF_KIND`** = `'committed_transcript_v1'`

**`_LIVE_COVERAGE`** = `('mapped', 'incomplete')`


## Functions

### `validated_committed_runs(claim: Mapping, envelopes: Sequence[Mapping]) -> tuple[Mapping, ...] | None`

Validated committed runs for one claim, independent of observed WAL context.

Returns the runs whose proof, envelope and lifetime evidence hold under the
committed-transcript contract: receipt-only envelopes and foreign
roots/epochs contribute nothing, while malformed or conflicting matching
evidence returns None (the caller abstains). The runs carry their source
frame geometry and receipt-wall anchors; whether they cover the caller's
coordinates is the consumer's own decision.

### `validated_committed_ranges(claim: Mapping, envelopes: Sequence[Mapping], *, wal_start_seconds: object, frame_samples: Sequence[int] | None) -> tuple[tuple[int, int], ...] | None`

Committed-transcript source-frame intervals for one WAL file claim.

Returns () when no committed proof applies (caller keeps all audio), None
when relevant evidence or observed WAL context is malformed or conflicting
(caller abstains the whole batch). Receipt-only envelopes and foreign
roots/epochs contribute nothing; only validated committed runs clipped to
the observed WAL domain yield ranges.

## Internal functions

### `_is_int(value: object) -> bool`

### `_is_finite_seconds(value: object) -> TypeGuard[int | float]`

### `_valid_capture_root(root: object) -> bool`

### `_validate_claim(claim: Mapping) -> bool`

### `_run_matches(run: object, root: str, epoch: int) -> bool`

### `_validated_history_entry(entry: object) -> Mapping | None`

### `_validated_run(run: object, *, channel: object, rate: int) -> Mapping | None`

Return the validated matching run; None when malformed or rate/channel-mismatched.

### `_uniform_spans(frame_samples: Sequence[int]) -> list[tuple[int, int]] | None`

(start_index, samples_per_frame) boundaries of uniform-size frame runs.

### `_span_covers_uniform(spans: Sequence[tuple[int, int]], span_starts: Sequence[int], lo_index: int, hi_index: int, spf: int) -> bool`

Every frame in [lo_index, hi_index) has size spf.
