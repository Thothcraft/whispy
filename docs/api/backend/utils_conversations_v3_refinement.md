# `utils.conversations.v3.refinement`

<small>`utils/conversations/v3/refinement.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/refinement.py)</small>

Conservative merge-only refinement over already published v3 claims.

## Functions

### `candidate(windows, existing, recordings)`

Return one fully covered refinement, or leave the ordinary projection intact.

## Internal functions

### `_eligible(row)`

### `_segment_key(segment, start, end)`

### `_offset(seconds)`

### `_absolute(row, segment)`

### `_owned_claims(rows, recordings)`

### `_union_claims(claims)`

### `_merged_row(rows, claims)`
