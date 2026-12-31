# `utils.capture.frame_proof`

<small>`utils/capture/frame_proof.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/capture/frame_proof.py)</small>

Committed S1 frame coverage shared by sync, batch and bridge dedupe.

Only committed transcript evidence suppresses speech. Full source-frame unions
use the established S1 interval algebra; partial receipt edges contribute only
when their exact source position matches the incoming edge.

**`MAX_ROWS`** = `128`


## Functions

### `evaluate(incoming: list[dict], incoming_row: dict, reference_rows: Sequence[dict]) -> tuple[frozenset[int], frozenset[int]]`

### `covered_indices(incoming: list[dict], incoming_row: dict, reference_rows: Sequence[dict]) -> frozenset[int]`

## Internal functions

### `_same_track(left: Mapping, right: Mapping) -> bool`

### `_stored_receipt_ranges(row: Mapping, incoming: Mapping, claim: Mapping) -> tuple[list[Span], bool]`
