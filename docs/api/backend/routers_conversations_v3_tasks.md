# `routers.conversations_v3_tasks`

<small>`routers/conversations_v3_tasks.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/conversations_v3_tasks.py)</small>

Authenticated internal builder/sweep routes; no public or client control plane.

## class `ReconcileRequest(BaseModel)`

- **`uid`** = `str`

## class `BackfillRequest(BaseModel)`

- **`uid`** = `str`
- **`run_id`** = `str`
- **`partition`** = `int`
- **`phase`** = `Literal['derive', 'drain']`

## Functions

### `async reconcile(body: ReconcileRequest, _retry: int = Depends(verify_cloud_tasks_oidc))`

`@router.post('/v1/conversations-v3/reconcile', include_in_schema=False)`

### `async sweep(_retry: int = Depends(verify_cloud_tasks_oidc))`

`@router.post('/v1/conversations-v3/sweep', include_in_schema=False)`

### `async run_backfill(body: BackfillRequest, _retry: int = Depends(verify_cloud_tasks_oidc))`

`@router.post('/v1/conversations-v3/backfill', include_in_schema=False)`

One step of an operator-planned per-owner run; nothing reaches this without a ledger entry.

### `async legacy_users(_retry: int = Depends(verify_cloud_tasks_oidc))`

`@router.post('/v1/conversations-v3/legacy-users', include_in_schema=False)`
