# `utils.sync.empty_recovery`

<small>`utils/sync/empty_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/empty_recovery.py)</small>

Strict local silence evidence and one multilingual attempt for legacy sync.

## Functions

### `inspect_strict(path: str | Path) -> tuple[bytes, float, list[dict]]`

Canonicalize the local segment and run the strict local VAD.

Shared by the paid multilingual recovery and the (free) empty-success guard.
Raises RuntimeError on any inspection failure; a failure is never silence
evidence.
