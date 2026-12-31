# `routers.client_telemetry`

<small>`routers/client_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/client_telemetry.py)</small>

Authenticated client telemetry ingest and admin aggregate reads.

POST /v1/telemetry/client/batches derives the owner from the Firebase bearer
token. GET /v1/telemetry/client/aggregates requires the backend admin key
(X-Admin-Key), the same gate the admin proxy uses after verifyAdmin. Ordinary
user tokens cannot read aggregates. Migration flags default off and do not
turn this collector on or off; parent activation is separate.

## Functions

### `async post_client_telemetry_batch(request: Request, uid: str = Depends(get_current_user_uid)) -> Any`

`@router.post('/v1/telemetry/client/batches', tags=['telemetry'])`

### `async post_home_rows(request: Request, uid: str = Depends(get_current_user_uid)) -> Any`

`@router.post('/v1/telemetry/home-rows', tags=['telemetry'])`

Record the visible Home row count. The daily peak is what the board averages.

### `async get_client_telemetry_aggregates(days: int = Query(..., ge=1, le=90), channel: str = Query(...), x_admin_key: str | None = Header(default=None, alias='X-Admin-Key'), x_admin_user: str | None = Header(default=None, alias='X-Admin-User')) -> Any`

`@router.get('/v1/telemetry/client/aggregates', tags=['telemetry'])`

### `note_roster_hint(owner: str) -> None`

Ingest path hints the query side which owners are active.

### `async post_seal_day(request: Request, x_admin_key: str | None = Header(default=None)) -> Any`

`@router.post('/v1/telemetry/client/ops/seal-day', tags=['telemetry'])`

Cron-invocable rollup sealing for settled UTC days. Admin key required.

### `async post_purge_expired(request: Request, x_admin_key: str | None = Header(default=None)) -> Any`

`@router.post('/v1/telemetry/client/ops/purge-expired', tags=['telemetry'])`

Cron-invocable durable retention cleanup. Admin key required.

### `async post_enroll_channel(request: Request, x_admin_key: str | None = Header(default=None)) -> Any`

`@router.post('/v1/telemetry/client/ops/enroll-channel', tags=['telemetry'])`

Seed the durable channel roster for one owner. Admin key required.

## Internal functions

### `_error(error: TelemetryContractError) -> HTTPException`

### `_verify_admin(presented: str | None) -> None`

### `async _raw_body(request: Request) -> bytes`

### `_query_aggregates_classified(days: int, channel: str) -> tuple[dict[str, Any], bool]`

Query with the durable channel roster when one has been seeded.

No roster documents yet -> behave exactly like the unclassified query
(feed stays `partial` honestly). With a roster -> unmatched actors are
excluded and classification completeness is enforced by the query layer.

### `_roster_owners() -> set[str]`

Owners worth a roster lookup: recent ingests plus explicitly enrolled ids.

### `_metric_for(error: TelemetryContractError) -> str`
