# `utils.batch_pipeline.record_provider`

<small>`utils/batch_pipeline/record_provider.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_provider.py)</small>

Native record units use C8 provider STT for declared unsupported languages.

Durable capture admission outlives an allowlist rollback. Routing uses its
recorded language, never the current env or a learned primary-language hint.

## Functions

### `admit_record_units(store, items, binding, now, *, policy, provider_outbox_factory = None, **kwargs)`
