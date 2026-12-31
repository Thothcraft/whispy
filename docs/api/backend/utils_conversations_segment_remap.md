# `utils.conversations.segment_remap`

<small>`utils/conversations/segment_remap.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/segment_remap.py)</small>

Pure, fail-closed mapping of transcript annotations across segment boundaries.

Times are seconds relative to each transcript's own origin.  Callers may supply
an offset or let matching text estimate live-to-batch clock drift.  No text is
returned in diagnostics, and no annotation is silently assigned across an
ambiguous overlap.

Safe annotation mappings require ordered token coverage in both directions:
at least 65% of source tokens must occur in the mapped targets, and unmatched
target tokens may occupy at most 10% of each target (rounded down). Fillers
count as speech. This tolerates limited ASR differences without requiring
identical transcripts and gives short targets no extra-speech allowance.

**`_MAX_OVERLAPS_PER_SOURCE`** = `512`


## class `RemapPlan`

Decorators: `dataclass(frozen=True)`

- **`offset_seconds`** = `float`
- **`ids`** = `dict[str, tuple[str, ...]]`
- **`unresolved`** = `tuple[str, ...]`
- **`ambiguous`** = `tuple[str, ...]`
- **`offset_verified`** = `bool`

### `success_rate(self) -> float`

`@property`

### `safe(self) -> bool`

`@property`

## class `_IntervalNode` *(internal)*

Decorators: `dataclass`

- **`center`** = `float`
- **`by_start`** = `list[tuple[int, str, float, float, str]]`
- **`by_end`** = `list[tuple[int, str, float, float, str]]`
- **`left`** = `'_IntervalNode | None'`
- **`right`** = `'_IntervalNode | None'`

## Functions

### `estimate_offset(old: Sequence[Mapping[str, Any]], new: Sequence[Mapping[str, Any]]) -> float`

### `plan_segment_remap(old: Sequence[Mapping[str, Any]], new: Sequence[Mapping[str, Any]], *, offset_seconds: float | None = None) -> RemapPlan`

### `remap_receipt(receipt: Mapping[str, Any], old: Sequence[Mapping[str, Any]], new: Sequence[Mapping[str, Any]], plan: RemapPlan) -> dict[str, Any]`

Carry explicit segment and speaker receipts; reject conflicting merges.

Speaker-wide receipts are expanded through the old speaker's segments and
then attached to target segment ids.  A new diarization's numeric speaker
ids cannot inherit old numeric ids safely.

### `remap_translations(old: Sequence[Mapping[str, Any]], plan: RemapPlan) -> dict[str, list[dict[str, Any]]]`

Preserve translations only across one-to-one intervals.

A whole translated sentence cannot be split into words or merged with
another translation by time overlap.  Such a case blocks record promotion.

### `remap_source_ids(source_ids: Sequence[str], plan: RemapPlan) -> list[str]`

## Internal functions

### `_tokens(segment: Mapping[str, Any]) -> str`

### `_bounds(segment: Mapping[str, Any]) -> tuple[float, float]`

### `_midpoint(segment: Mapping[str, Any]) -> float`

### `_unique_offset(old: Sequence[Mapping[str, Any]], new: Sequence[Mapping[str, Any]]) -> tuple[float, bool]`

Only phrases occurring once on each side can verify a shared clock.

### `_align(old: Sequence[Mapping[str, Any]], new: Sequence[Mapping[str, Any]], offset: float | None) -> tuple[list[tuple[int, int]], set[str]]`

Global monotone alignment; forward/backward scores expose competing placements.

### `_text_agreement(old: Sequence[Mapping[str, Any]], new: Sequence[Mapping[str, Any]], plan: 'RemapPlan') -> float`

### `_interval_index(targets: list[tuple[int, str, float, float, str]]) -> _IntervalNode | None`

### `_overlaps(node: _IntervalNode | None, start: float, end: float)`

Yield only intervals intersecting the query, in index time plus output size.

### `_shared_tokens(source: list[str], target: list[str]) -> int`

### `_targets_explained(source_text: str, choices: list[tuple[int, str, float, float, str]]) -> bool`

Require ordered source coverage and bound extra speech in every target.

### `_plan_at_offset(old: Sequence[Mapping[str, Any]], new: Sequence[Mapping[str, Any]], shift: float) -> RemapPlan`
