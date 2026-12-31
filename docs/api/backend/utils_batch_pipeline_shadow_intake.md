# `utils.batch_pipeline.shadow_intake`

<small>`utils/batch_pipeline/shadow_intake.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/shadow_intake.py)</small>

Copy selected legacy upload bytes into a bounded, disposable shadow handoff.

## class `_LanguageProbeGuard` *(internal)*

Fresh, fail-closed authorization for each model/vendor classification.

### `__init__(self, store, item)`

### `__call__(self)`

## Functions

### `copy_paths(paths)`

### `repository_for_stage()`

### `async offer_upload(*, uid, content_id, paths, lane, age, conversation_id, source, device_id, byok, policy, should_lock = False)`

### `async drop_late_reservation(repository, task)`

### `async stage_upload(repository, first, uid, content_id, paths, directory, class_name, conversation_id, source, device_id, should_lock = False)`

## Internal functions

### `_next_unit(iterator)`
