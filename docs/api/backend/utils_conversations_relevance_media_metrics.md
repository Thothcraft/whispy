# `utils.conversations.relevance_media_metrics`

<small>`utils/conversations/relevance_media_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/relevance_media_metrics.py)</small>

Content-free, bounded media/noise observations.

**`_NAME`** = `'omi_media_noise_shadow_total'`

**`SHADOW`** = `getattr(REGISTRY, '_names_to_collectors', {}).get(_NAME) or Counter(_NAME, 'V2 media/noise comparisons and admission dec`

**`_CHECKS`** = `frozenset(('classification', 'conversation', 'media', 'noise', 'admission_live', 'admission_sync', 'notes', 'daily_summa`


## Functions

### `observe(check: str, outcome: str) -> None`

### `observe_owner_memory_admission(total_segments: int, admitted_segments: int) -> None`

Serving-cohort attempts, not unique memories or labeled speaker accuracy.

Reuse the exported bounded family. No account, conversation or voice ID is
a metric label. Retries count as attempts; compare equal lookback windows.
