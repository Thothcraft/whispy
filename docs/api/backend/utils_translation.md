# `utils.translation`

<small>`utils/translation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/translation.py)</small>

Public translation façade backed by one canonical planner/executor.

Callers keep importing ``utils.translation``. Provider selection, cache policy,
planning, strict response validation, and reconstruction live in focused,
injectable modules under ``utils.translation_core``.

**`VIEWED_PROVIDER_CAPACITY`** = `BoundedSemaphore(8)`

**`VIEWED_REST_CAPACITY`** = `BoundedSemaphore(6)`


## class `TranslationService`

Compatible outer API over typed translation outcomes.

### `__init__(self, *, engine: TranslationEngine | None = None, cache: TranslationCache | None = None, provider_chain: TranslationProviderChain | None = None, profile_resolver: Callable[[], TranslationProfile] = resolve_translation_profile, metrics: TranslationMetrics | None = None, fallback_recorder: Callable[..., None] = record_fallback) -> None`

### `primary_provider(self) -> TranslationProvider`

Primary provider the engine will dispatch to (the viewed policy is Luna-only).

### `translate_outcomes(self, dest_language: str, units: list[tuple[str, str]], source_language: str = '', *, mode: TranslationMode = TranslationMode.sentence, profile: TranslationProfile | None = None) -> list[TranslationOutcome]`

### `translate_units_batch(self, dest_language: str, units: list[tuple[str, str]], source_language: str = '') -> list[tuple[str, str, str]]`

### `translate_text_by_sentence(self, dest_language: str, text: str, source_language: str = '') -> tuple[str, str]`

### `translate_text(self, dest_language: str, text: str, source_language: str = '') -> tuple[str, str]`

### `get_cached_translation(self, fingerprint: str, target_language: str) -> dict[str, str] | None`

### `cache_translation(self, fingerprint: str, target_language: str, translated_text: str, detected_language: str) -> None`

### `get_negative_cache(self, fingerprint: str, target_language: str) -> bool`

### `set_negative_cache(self, fingerprint: str, target_language: str, *, profile: TranslationProfile | None = None, source_language: str = '', mode: TranslationMode = TranslationMode.whole_text) -> None`

### `clear_session_cache(self) -> None`

Release per-session translation state while retaining shared Redis data.
