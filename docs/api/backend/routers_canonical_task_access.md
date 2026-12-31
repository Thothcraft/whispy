# `routers.canonical_task_access`

<small>`routers/canonical_task_access.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/canonical_task_access.py)</small>

Shared FastAPI dependency for the universal task-system routes.

## Functions

### `require_canonical_task_user(uid: str = Depends(auth.get_current_user_uid)) -> str`

Authorize task-system access by authenticated ownership only.

Generation, idempotency, ownership, device, and malformed-control fences
remain at each store boundary. Memory enrollment is not an entitlement.
The function keeps its released name as a compatibility import for routes
and clients while no longer selecting a memory rollout group.
