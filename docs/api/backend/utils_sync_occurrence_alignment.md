# `utils.sync.occurrence_alignment`

<small>`utils/sync/occurrence_alignment.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/occurrence_alignment.py)</small>

Bound lexical candidates to one occurrence; this never proves audio custody.

**`MAX_CLOCK_OFFSET_SECONDS`** = `30.0`

**`PLACEMENT_TOLERANCE_SECONDS`** = `2.0`

**`EXACT_PLACEMENT_SECONDS`** = `0.01`

**`OCCURRENCE_WINDOW_SECONDS`** = `90.0`


## class `OccurrenceMatch`

Decorators: `dataclass(frozen=True)`

- **`incoming_start`** = `float`
- **`incoming_end`** = `float`
- **`reference_start`** = `float`
- **`reference_end`** = `float`
- **`reference_parts`** = `frozenset[int]`
- **`duration_consistent`** = `bool`
- **`exact_text`** = `bool`

## Functions

### `aligned_occurrence_indices(options: dict[int, list[OccurrenceMatch]], signatures: dict[int, tuple[tuple[str, ...], float | None]]) -> frozenset[int]`

Abstain on repeated phrases and competing or non-monotonic matches.

An exact phrase repeated in either input within the discovery window is
ambiguous, even if one occurrence fails the duration test. Overlapping
alternative windows may describe one reference occurrence; disjoint ones
cannot. No reference segment may certify two incoming segments.
