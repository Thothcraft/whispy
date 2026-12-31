# `utils.capture.identity`

<small>`utils/capture/identity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/capture/identity.py)</small>

Read explicit capture identities without treating missing values as wildcards.

## Functions

### `capture_keys(row: Mapping) -> frozenset[tuple[str, str, str, str | None, str | None]]`

S1 live runs and sync receipts encode the same stream in different envelopes.

### `recording_session(row: Mapping) -> str | None`

### `compatible_keys(left: Mapping, right: Mapping) -> bool`

An explicit key on either side requires equality, never temporal inference.

### `same_explicit_key(left: Mapping, right: Mapping) -> bool`

### `assignment_keys_compatible(left: Mapping, right: Mapping, uid: str | None) -> bool`

Keep legacy partition decisions in shadow while reporting key conflicts.

### `persist_identity(uid: str, result: dict, incoming: Mapping, canonical: Mapping | None) -> None`

Keep a served stream's session identity after legacy receipt compaction.
