# `database.record_wal_sample`

<small>`database/record_wal_sample.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/record_wal_sample.py)</small>

A global, create-only sample slot and point-read-limited privacy snapshots.

## Functions

### `claim_slot(store: FirestoreStore, slot: int, budget: ArtifactReadBudget) -> bool`

### `authority(store: FirestoreStore, uid: str, cid: str, source: str, device: str, budget: ArtifactReadBudget, reads: Any, *, expected_generation: int | None = None) -> tuple[int, dict[str, Any]]`
