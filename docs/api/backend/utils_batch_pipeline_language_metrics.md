# `utils.batch_pipeline.language_metrics`

<small>`utils/batch_pipeline/language_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/language_metrics.py)</small>

Bounded routing evidence, independent of transcript/nonempty success.

**`ROUTES`** = `Counter('omi_batch_pipeline_language_route_total', 'Batch speech routing by declared language capability, never transcri`

**`SAMPLE_WINDOWS`** = `Counter('omi_batch_admission_sample_window_total', "Speech after a vendor-admitted sample, by the self gate's top-1 capa`


## Functions

### `record_sample_window(capability: str) -> None`

### `record_route(surface: str, language: str | None, route: str, *, segment_id: str | None = None) -> None`

### `record_admission_exclusion(language, reason, *, legacy_available: bool) -> None`

One bounded decision, whether intake or the earlier owner claim excludes it.
