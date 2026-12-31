# `utils.translation_core.planner`

<small>`utils/translation_core/planner.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/translation_core/planner.py)</small>

Pure ordinal-preserving translation planning.

## class `TranslationMode(str, Enum)`

- **`whole_text`** = `'whole_text'`
- **`sentence`** = `'sentence'`

## class `TranslationUnit`

Decorators: `dataclass(frozen=True)`

- **`ordinal`** = `int`
- **`unit_id`** = `str`
- **`text`** = `str`

## class `PlannedUnit`

Decorators: `dataclass(frozen=True)`

- **`unit`** = `TranslationUnit`
- **`full_fingerprint`** = `str`
- **`segment_fingerprints`** = `tuple[str, ...]`

## class `PlannedSegment`

Decorators: `dataclass(frozen=True)`

- **`fingerprint`** = `str`
- **`text`** = `str`

## class `TranslationPlan`

Decorators: `dataclass(frozen=True)`

- **`units`** = `tuple[PlannedUnit, ...]`
- **`unique_segments`** = `tuple[PlannedSegment, ...]`

## Functions

### `build_translation_plan(units: list[TranslationUnit], mode: TranslationMode) -> TranslationPlan`

### `fingerprint_text(text: str) -> str`

Keep the existing MD5 cache identity; this is not a security digest.

## Internal functions

### `_parts(text: str, mode: TranslationMode) -> list[str]`
