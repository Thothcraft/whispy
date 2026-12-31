# `utils.translation_core.metrics`

<small>`utils/translation_core/metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/translation_core/metrics.py)</small>

Lazy, bounded translation metrics.

## class `TranslationMetrics(Protocol)`

### `cache(self, layer: str, result: str) -> None`

### `batch(self, provider: str, target_language: str, size: int) -> None`

### `success(self, provider: str, target_language: str, method: str, characters: int, sentences: int, elapsed_seconds: float) -> None`

### `error(self, provider: str, error_type: str) -> None`

### `skip(self, target_language: str, reason: str) -> None`

### `decision(self, target_language: str, decision: str, reason: str) -> None`

### `demand(self, state: str, mode: str, platform: str) -> None`

### `deprecated_provider(self, token: str) -> None`

## class `NoopTranslationMetrics`

### `demand(self, state: str, mode: str, platform: str) -> None`

### `cache(self, layer: str, result: str) -> None`

### `batch(self, provider: str, target_language: str, size: int) -> None`

### `success(self, provider: str, target_language: str, method: str, characters: int, sentences: int, elapsed_seconds: float) -> None`

### `error(self, provider: str, error_type: str) -> None`

### `skip(self, target_language: str, reason: str) -> None`

### `decision(self, target_language: str, decision: str, reason: str) -> None`

### `deprecated_provider(self, token: str) -> None`

## class `PrometheusTranslationMetrics`

### `__init__(self) -> None`

### `demand(self, state: str, mode: str, platform: str) -> None`

### `deprecated_provider(self, token: str) -> None`

### `cache(self, layer: str, result: str) -> None`

### `batch(self, provider: str, target_language: str, size: int) -> None`

### `success(self, provider: str, target_language: str, method: str, characters: int, sentences: int, elapsed_seconds: float) -> None`

### `error(self, provider: str, error_type: str) -> None`

### `skip(self, target_language: str, reason: str) -> None`

### `decision(self, target_language: str, decision: str, reason: str) -> None`

## Functions

### `get_translation_metrics() -> TranslationMetrics`

## Internal functions

### `_counter(name: str, doc: str, labels: list[str]) -> Counter`

### `_histogram(name: str, doc: str, labels: list[str], buckets: list[float]) -> Histogram`

### `_bounded(value: str) -> str`

### `_bounded_provider(value: str) -> str`

### `_bounded_language(value: str) -> str`

### `_bounded_method(value: str) -> str`

### `_bounded_error(value: str) -> str`

### `_bounded_reason(value: str) -> str`
