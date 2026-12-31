# `utils.episodes.home_processing`

<small>`utils/episodes/home_processing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/home_processing.py)</small>

Read-only live ownership for Home; never changes episode membership.

**`OWNERSHIP_HEADER`** = `'X-Omi-Home-Ownership'`


## Functions

### `live_owner(uid: str, *, firestore_client = None, use_cache: bool = False) -> dict | None`

### `live_owner_for_home(uid: str) -> dict | None`

Only callers retaining the per-recording client acknowledgement may cache.

### `owns_recording(owner: Mapping | None, row: Mapping) -> bool`

### `suppress_owned_syncs(uid: str, items: list[dict], owner: dict | None, represented: set[str]) -> list[dict]`

Resolve unlinked targets outside processing status without changing writer leases.
