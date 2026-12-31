# `utils.translation_core.providers`

<small>`utils/translation_core/providers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/translation_core/providers.py)</small>

Injected provider adapters and strict ordered fallback execution.

**`_LUNA_FALLBACK_REASONS`** = `frozenset({'timeout', 'provider_429', 'provider_5xx', 'other', 'config_incomplete'})`


## class `ProviderTranslation`

Decorators: `dataclass(frozen=True)`

- **`text`** = `str`
- **`detected_language`** = `str`

## class `ProviderBatch`

Decorators: `dataclass(frozen=True)`

- **`provider`** = `TranslationProvider`
- **`translations`** = `tuple[ProviderTranslation, ...]`

## class `TranslationProviderPort(Protocol)`

- **`provider`** = `TranslationProvider`

### `translate(self, contents: list[str], target_language: str, source_language: str, profile: TranslationProfile) -> list[ProviderTranslation]`

## class `TranslationProviderError(RuntimeError)`

### `__init__(self, provider: TranslationProvider, reason: str, message: str)`

## class `LunaTranslationItem(BaseModel)`

- **`text`** = `str`
- **`detected_language`** = `str`

## class `LunaTranslationBatch(BaseModel)`

- **`translations`** = `list[LunaTranslationItem]`

## class `LunaViewedTranslationItem(LunaTranslationItem)`

- **`ordinal`** = `int`

## class `LunaViewedTranslationBatch(BaseModel)`

- **`translations`** = `list[LunaViewedTranslationItem]`

## class `LunaTranslationProvider`

Structured translation through the company-paid Luna gateway lane.

- **`provider`** = `TranslationProvider.luna`
- **`model_name`** = `LUNA_MODEL`

### `__init__(self, client_factory: Callable[[], Any] | None = None) -> None`

### `translate(self, contents: list[str], target_language: str, source_language: str, profile: TranslationProfile) -> list[ProviderTranslation]`

**Internal methods**

### `_get_client(self) -> Any`

## class `NllbTranslationProvider`

- **`provider`** = `TranslationProvider.nllb`

### `__init__(self, client_factory: Callable[[TranslationProfile], Any] | None = None) -> None`

### `translate(self, contents: list[str], target_language: str, source_language: str, profile: TranslationProfile) -> list[ProviderTranslation]`

**Internal methods**

### `_parse_response(self, body: object) -> list[ProviderTranslation]`

### `_get_client(self, profile: TranslationProfile) -> Any`

## class `TranslationProviderChain`

### `__init__(self, providers: Mapping[TranslationProvider, TranslationProviderPort], metrics: TranslationMetrics, fallback_recorder: Callable[..., None] = record_fallback) -> None`

### `translate(self, contents: list[str], target_language: str, source_language: str, profile: TranslationProfile, method: str) -> ProviderBatch`

**Internal methods**

### `_try_provider(self, provider_name: TranslationProvider, contents: list[str], target_language: str, source_language: str, profile: TranslationProfile, method: str, first_failure: TranslationProviderError | None, first_failed_provider: TranslationProvider | None) -> tuple[TranslationProviderError, ProviderBatch | None]`

### `_record_fallback(self, from_provider: TranslationProvider, to_provider: TranslationProvider, reason: str, outcome: str) -> None`

## Functions

### `default_provider_chain(metrics: TranslationMetrics, fallback_recorder: Callable[..., None] = record_fallback) -> TranslationProviderChain`

### `get_default_provider_chain() -> TranslationProviderChain`

Return process-scoped lazy provider adapters shared by all sessions.

## Internal functions

### `_create_nllb_client(profile: TranslationProfile) -> httpx.Client`

### `_create_luna_translation_client() -> Any`

Return the translation feature's Luna gateway client.

### `_translation_prompt(contents: list[str], target_language: str, source_language: str) -> str`

### `_viewed_translation_prompt(contents: list[str], target_language: str, source_language: str) -> str`

### `_detect_nllb_source(contents: list[str]) -> str`

### `_validate_provider_output(provider: TranslationProvider, contents: list[str], translations: Sequence[object]) -> None`

### `_configuration_failure(profile: TranslationProfile) -> tuple[TranslationProviderError | None, TranslationProvider | None]`

Represent a filtered configured primary as the chain's first failure.

### `_is_string(value: object) -> bool`

### `_http_reason(status_code: int) -> str`

### `_should_continue_fallback(error: TranslationProviderError, next_provider: TranslationProvider) -> bool`

### `_metric_error(reason: str) -> str`
