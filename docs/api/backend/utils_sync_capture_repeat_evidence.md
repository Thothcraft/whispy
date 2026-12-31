# `utils.sync.capture_repeat_evidence`

<small>`utils/sync/capture_repeat_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/capture_repeat_evidence.py)</small>

Independent capture-proof helper for lexical WAL repeat drops.

A lexical repeat drop additionally requires full source-frame coverage proof:
each incoming sync segment's own ``sync_vad`` receipt must uniquely identify a
nonempty half-open frame span, and the canonical live row's ``origin=live`` S1
snapshot must carry validated committed transcript runs and lifetime evidence
positively proving every touched frame for the same capture root,
clock epoch, mono channel and rate. Missing, malformed, conflicting, partial or
mismatched evidence yields no proof; the segment is simply a normal candidate.

**`MAX_INCOMING_SEGMENTS`** = `64`

**`MAX_RECEIPTS`** = `64`


## Functions

### `incoming_receipts(envelope: Any) -> list | None`

Return the bounded receipt list of a well-formed sync_vad envelope.

### `receipt_span(receipt: Any) -> tuple[dict, int, int, int] | None`

(claim, start_frame, end_frame_exclusive, end_offset) or None.

The touched source-frame domain is ``[source_start_frame, source_end_frame +
(source_end_offset > 0))``: a zero end offset is an exclusive boundary, any
positive end offset touches one more frame.

### `offsets_fit(receipt: Mapping, live_evidence: Any, claim: Mapping, end_frame: int, end_offset: int) -> bool`

Start/end receipt offsets must fit the corresponding positive run's frame size.

### `capture_covered_indices(incoming_segments: list[dict], incoming_evidence: object, live_evidence: object) -> frozenset[int]`

Indices of incoming segments with independently proven full frame capture.

A segment index is returned only when its nonempty ``id`` uniquely matches
one well-formed ``sync_vad`` receipt, the id is unique across this intake,
and the live envelope's validated positive ranges cover every frame that
receipt touches. Anything else — absent receipts, id collisions, malformed
matching evidence, conflicting live runs, partial coverage — leaves the
segment unproven and kept by the caller's normal rules.

## Internal functions

### `_is_int(value: object) -> bool`

### `_valid_capture_root(root: object) -> bool`

### `_run_covers(run: Any, claim: Mapping, frame: int) -> int | None`

Return the matching positive run's samples_per_frame, else None.

### `_fully_covered(ranges: tuple[tuple[int, int], ...], start: int, end: int) -> bool`

The merged positive union must cover [start, end) contiguously.
