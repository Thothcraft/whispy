# `utils.observability.api_keys`

<small>`utils/observability/api_keys.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/api_keys.py)</small>

## Functions

### `record_api_key_repairs(*, key_kind: ApiKeyKind, operation: ApiKeyRepairOperation, repairs: Collection[object], log: logging.Logger) -> None`

Record one bounded event when a key operation repairs internal state.

### `record_api_key_revocation_exhausted(*, key_kind: ApiKeyKind, log: logging.Logger) -> None`

Record a revocation that stopped before deleting persistent state.
