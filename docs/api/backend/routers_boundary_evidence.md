# `routers.boundary_evidence`

<small>`routers/boundary_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/boundary_evidence.py)</small>

Authenticated, idempotent capture boundary evidence intake.

## Functions

### `async store_boundary_evidence(signals: Annotated[list[BoundarySignal], Body(max_length=64)], uid: str = Depends(with_rate_limit(get_current_user_uid, 'episodes:write'))) -> dict[str, int]`

`@router.post('/v1/capture/boundary-evidence', tags=['capture'])`
