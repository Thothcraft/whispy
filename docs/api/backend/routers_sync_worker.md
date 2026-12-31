# `routers.sync_worker`

<small>`routers/sync_worker.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/sync_worker.py)</small>

Private OIDC backfill worker RPC; intake is dark until explicit cohort rollout.

## class `WorkerRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`stage`** = `Literal['prod']`

### `check_stage(self) -> None`

## class `LeaseRequest(WorkerRequest)`

- **`uid`** = `str`
- **`job_id`** = `str`
- **`epoch`** = `int`
- **`token`** = `str`

### `identity(self) -> tuple[str, str, int, str]`

## Functions

### `verify_worker(request: Request) -> int`

### `async claim(body: WorkerRequest)`

`@router.post('/claim', include_in_schema=False)`

### `async heartbeat(body: LeaseRequest)`

`@router.post('/heartbeat', include_in_schema=False)`

### `async complete(body: LeaseRequest)`

`@router.post('/complete', include_in_schema=False)`

### `async fail(body: LeaseRequest)`

`@router.post('/fail', include_in_schema=False)`
