# `database.capture_group_notes`

<small>`database/capture_group_notes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/capture_group_notes.py)</small>

Durable, group-scoped budget and idempotency state for notes refreshes.

**`STATE_COLLECTION`** = `'capture_group_notes_refresh_state'`

**`REFRESH_LEASE_SECONDS`** = `1800`


## Functions

### `state_ref(uid: str, group_id: str, *, firestore_client: Any = None) -> Any`

### `get_state(uid: str, group_id: str, *, firestore_client: Any = None) -> Mapping[str, Any]`

### `claim_refresh(uid: str, group_id: str, primary_id: str, revision: int, member_fingerprints: Mapping[str, Optional[str]], *, max_refreshes: int, firestore_client: Any = None) -> Optional[dict[str, Any]]`

Reserve one paid refresh iff new, unconsumed member evidence is present.

The primary's live membership and the group budget are checked in the same
transaction. A reservation counts as an attempt, including a failed model
call, and expires with the existing conversation-processing lease window.

### `read_success_write(transaction: Any, uid: str, group_id: str, reservation_id: str, *, firestore_client: Any = None) -> Optional[tuple[Any, dict[str, Any]]]`

Read and stage the exact state update to commit with the primary notes.

### `release_refresh(uid: str, group_id: str, reservation_id: str, *, firestore_client: Any = None) -> bool`

Release a failed or stale reservation without consuming its evidence.

## Internal functions

### `_clean_fingerprints(values: Mapping[str, Optional[str]]) -> dict[str, str]`
