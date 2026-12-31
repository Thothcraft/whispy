# `utils.translation_core.engine`

<small>`utils/translation_core/engine.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/translation_core/engine.py)</small>

One canonical translation execution engine.

## class `TranslationStatus(str, Enum)`

- **`translated`** = `'translated'`
- **`unchanged`** = `'unchanged'`
- **`failed`** = `'failed'`

## class `TranslationOutcome`

Decorators: `dataclass(frozen=True)`

- **`ordinal`** = `int`
- **`unit_id`** = `str`
- **`source_text`** = `str`
- **`text`** = `str`
- **`detected_language`** = `str`
- **`status`** = `TranslationStatus`
- **`error_reason`** = `str | None`

## class `TranslationEngine`

### `__init__(self, cache: TranslationCache, providers: TranslationProviderChain, profile_resolver: Callable[[], TranslationProfile] = resolve_translation_profile) -> None`

### `primary_provider(self) -> TranslationProvider`

Primary provider this engine will dispatch to (the viewed policy is Luna-only).

### `translate(self, units: list[TranslationUnit], target_language: str, source_language: str = '', mode: TranslationMode = TranslationMode.sentence, profile: TranslationProfile | None = None) -> list[TranslationOutcome]`

**Internal methods**

### `_report_config_diagnostics(profile: TranslationProfile) -> None`

`@staticmethod`

## Internal functions

### `_guard_value(source: str, value: CachedTranslation, target: str) -> CachedTranslation`

### `_reconstruct(planned_unit: PlannedUnit, values: dict[str, CachedTranslation], segment_text: dict[str, str]) -> TranslationOutcome`

### `_outcome_from_value(unit: TranslationUnit, value: CachedTranslation) -> TranslationOutcome`

### `_unchanged(unit: TranslationUnit, detected_language: str) -> TranslationOutcome`

### `_failed(unit: TranslationUnit, reason: str) -> TranslationOutcome`

### `_ordered(units: list[TranslationUnit], outcomes: dict[int, TranslationOutcome]) -> list[TranslationOutcome]`

### `_normalize_text(text: str) -> str`

### `_base_language(language: str) -> str`
