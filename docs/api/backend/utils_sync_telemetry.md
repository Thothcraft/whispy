# `utils.sync.telemetry`

<small>`utils/sync/telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/telemetry.py)</small>

**`_SYNC_STT_MODELS`** = `{'nova-3', 'velma-2', 'parakeet', 'stt-async-v5'}`

**`_SYNC_RETRY_LANGUAGES`** = `frozenset({'multi', 'en', 'es', 'fr', 'de', 'pt', 'it', 'nl', 'ja', 'ko', 'zh', 'hi', 'ru', 'ar', 'tr'})`

**`_SDK_COMMIT_EXHAUSTED_PREFIX`** = `'failed to commit transaction'`

**`_SDK_NO_TRANSACTION_ID`** = `'the transaction has no transaction id'`

**`_FINALIZE_SITES`** = `{'database/action_item_refresh.py': 'action_item_refresh', 'database/sync_bridges.py': 'bridge_receipt', 'database/conve`


## Functions

### `bounded_sync_model(model: str | None) -> str`

### `bounded_sync_lane(lane: str | None) -> str`

### `bounded_sync_language(language: str | None) -> str`

### `bounded_exception_type(error: BaseException) -> str`

### `value_error_reason(error: BaseException) -> str`

Closed diagnostic tokens only; never copy exception text into telemetry.

### `bounded_exception_reason(error: BaseException) -> str`

Log-safe exception text so a bare ``assert`` is visible as ``empty``.

### `finalize_exception_site(error: BaseException) -> str`

Deepest known code boundary, without emitting paths, locals or exception text.
