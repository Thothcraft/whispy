# `utils.sync.lineage_frame_evidence`

<small>`utils/sync/lineage_frame_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/lineage_frame_evidence.py)</small>

Committed-proof frame ownership tiebreak for ambiguous lineage matches.

Pure functions only: no I/O, no imports beyond stdlib and the sibling
committed-coverage validator. When several generations strictly contain a
segment and neither uniqueness nor the phone's stamp decides, a validated
committed live run can still name the owner: it must cover the segment's exact
source-frame coordinates, or exactly adjoin them (the run ends at the
segment's first frame or starts at its last frame), and its receipt-wall
anchors must independently reproduce both segment wall endpoints. Ownership
selection never authorizes suppression — a segment merely adjoining proven
audio is still transcribed and saved. Anything missing, malformed or
multi-supported returns None; this module never raises into the fail-open
binding path.

## Functions

### `unique_committed_canonical(matches: Sequence, start: object, end: object, source_position_map: object) -> Optional[str]`

The single match canonical proven to own the segment's source frames, else None.

``matches`` are the caller's already-filtered generations; each carries a
``canonical`` id and an optional ``evidence`` (the row's stored live
``capture_evidence`` envelope). ``source_position_map`` is the pipeline's
``(frame_map, derivative_start_sample)`` pair for this segment. A
canonical qualifies when its attributed envelopes yield at least one
validated committed run that covers or exactly adjoins the segment's
source coordinates with independent clock agreement at both endpoints;
combined evidence is validated first so competing lifetimes abstain the
decision entirely. Two qualifying canonicals, malformed evidence or an
absent/invalid map all return None — never an ordering guess.

## Internal functions

### `_is_int(value: object) -> bool`

### `_valid_capture_root(root: object) -> bool`

### `_is_finite_seconds(value: object) -> TypeGuard[int | float]`

### `_claim_valid(claim: object) -> TypeGuard[Mapping]`

### `_offsets_valid(offsets: object, frame_count: int) -> TypeGuard[Sequence[int]]`

### `_coordinate(offsets: Sequence[int], domain_start: int, sample: int) -> tuple[int, int]`

(absolute source frame, sample offset inside it) for a decoded sample.

### `_uniform_segment_frames(offsets: Sequence[int], domain_start: int, first_frame: int, last_frame: int, spf: int) -> bool`

Every decoded frame the segment touches has exactly ``spf`` samples.

### `_clock_agrees(run: Mapping, frame: int, offset: int, wall_seconds: float, rate: int) -> bool`

Extrapolate the run's receipt clock to one segment coordinate.

### `_run_decides(run: Mapping, start_coord: tuple[int, int], end_coord: tuple[int, int], segment_start: float, segment_end: float, rate: int) -> bool`

The run covers or exactly adjoins the segment's source coordinates.
