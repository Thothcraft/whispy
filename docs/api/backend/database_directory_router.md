# `database.directory.router`

<small>`database/directory/router.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/directory/router.py)</small>

Serving directory authority: sticky enrollment and bounded, IO-free probe cache.

Every routing flip must call invalidate, including W6's operator ceremony. The
process cache transports sync-dependency resolution to handlers across contexts.

**`PROCESS_TTL_SECONDS`** = `300`

**`PROCESS_MAX_ENTRIES`** = `10000`

**`REDIS_TTL_SECONDS`** = `3600`


## class `DirectoryRoutingUnavailable(RuntimeError)`

No authoritative route; callers must retry rather than fork an account.

## Functions

### `directory_store(*, for_wipe: bool = False) -> DirectoryStore`

### `cached_plane(uid: str) -> Plane`

No IO, locks or exceptions: safe inside the Firestore probes.

### `invalidate(uid: str) -> None`

Publish a new epoch after every routing flip/purge; failures must retry.

A flip is not complete until this succeeds. Already-admitted requests still
need the cutover writer drain; all subsequent resolutions check this epoch.

### `resolve(uid: str, *, signup_platform: str | None = None, signup_os: str | None = None) -> Plane`

## Internal functions

### `_cached(uid: str) -> Plane | None`

### `_remember(uid: str, plane: Plane, epoch: str | None = None) -> None`

### `_plane_of(space: Space) -> Plane`

### `_epoch_key(uid: str) -> str`

### `_route_epoch(uid: str) -> str`
