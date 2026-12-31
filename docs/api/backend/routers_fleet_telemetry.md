# `routers.fleet_telemetry`

<small>`routers/fleet_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/fleet_telemetry.py)</small>

Firebase-authenticated, bounded fleet summaries. No event-level persistence.

## Functions

### `deny(reason: str, status: int = 422, headers: dict[str, str] | None = None) -> NoReturn`

### `limiter_client()`

`@lru_cache(maxsize=1)`

### `enforce_limit(uid)`

### `async read_summary(request)`

### `validate_and_record(payload)`

### `async fleet_summary(request: Request, uid: str = Depends(get_current_user_uid))`

`@router.post('/v1/telemetry/fleet', tags=['telemetry'])`
