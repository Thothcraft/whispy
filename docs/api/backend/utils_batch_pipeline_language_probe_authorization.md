# `utils.batch_pipeline.language_probe_authorization`

<small>`utils/batch_pipeline/language_probe_authorization.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/language_probe_authorization.py)</small>

Per-dispatch authority for serving intake's optional language probes.

## class `ProbeDecision(str, Enum)`

- **`ALLOWED`** = `'allowed'`
- **`PROBE_SKIPPED`** = `'probe_skipped'`
- **`REFUSED`** = `'refused'`

## class `LanguageProbeDenied(RuntimeError)`

No success acknowledgement: the caller retains its accepted source.

## class `ServingLanguageProbeGuard`

### `__init__(self, store, item, *, authorize)`

### `__call__(self)`

### `raise_if_denied(self)`
