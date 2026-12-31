# `services.home_health_review`

<small>`services/home_health_review.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/home_health_review.py)</small>

Reduce a bounded Home cohort to content-free observations and review prompts.

**`STATUSES`** = `('completed', 'in_progress', 'processing', 'merging', 'failed')`

**`LANES`** = `('batch_live_v1', 'batch_sync_v1')`

**`CARD_FIELDS`** = `('user_title', 'user_overview', 'structured.title', 'structured.gist', 'structured.overview', 'structured.emoji', 'struc`

**`METADATA_FIELDS`** = `tuple(dict.fromkeys((*(name for name in transcribing_hold.READ_FIELDS if name != 'user_title'), 'started_at', 'finished_`

**`MIN_REPORT_OWNERS`** = `5`

**`REPEATED_CARDS`** = `3`

**`ROW_CATEGORIES`** = `('terminal_without_derivatives', 'protected_or_unknown', 'hidden_by_design', 'in_progress', 'display_unknown', 'processi`

**`SYMPTOMS`** = `{'capture_not_completed': Symptom('in_progress', 'capture_seal', 'A finished capture still appears unfinished after two `


## class `Symptom`

Decorators: `dataclass(frozen=True)`

- **`denominator`** = `str`
- **`stage`** = `str`
- **`description`** = `str`
- **`drill_down`** = `str`

## class `Review`

Hold transient owner counts solely to suppress small and repeated-symptom cells.

Decorators: `dataclass`

- **`counts`** = `Counter`
- **`owners`** = `set`
- **`affected`** = `dict`
- **`denominators`** = `dict`

### `observe(self, owner, row, *, now)`

### `receipt(self)`

## Functions

### `positive_revision(value)`

### `hidden_by_metadata(row)`

### `needs_title_for_visibility(row)`

### `hidden_for_review(row, *, show_held = False)`

### `protected_for_review(row)`

### `inspect_row(row, *, now: datetime) -> tuple[set[str], set[str]]`

Return fixed enums only. Receipt absence and observed display gaps are distinct.

## Internal functions

### `_has_text(value)`

### `_presented(row, step, now)`

### `_hidden_by_rules(row)`
