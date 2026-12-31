# `utils.memory.memory_authority`

<small>`utils/memory/memory_authority.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/memory_authority.py)</small>

Dependency-free universal memory authority identity.

This module is intentionally safe for deployment/dev-harness resolvers that do
not install the backend's Firestore or Pydantic dependencies. Durable state
provisioning remains in :mod:`utils.memory.memory_system`.

## class `MemorySystem(str, Enum)`

- **`LEGACY`** = `'legacy'`
- **`CANONICAL`** = `'canonical'`

## Functions

### `validate_uid_for_memory_path(uid: object) -> str`

### `resolve_memory_system(uid: object, *, db_client: Any = None) -> MemorySystem`

Return canonical authority for every valid authenticated UID.
