# `utils.sync.worker_client`

<small>`utils/sync/worker_client.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/worker_client.py)</small>

Bounded asynchronous OIDC client for the backfill control plane.

## class `ControlClient(Protocol)`

### `async call(self, operation: str, body: dict | None = None) -> dict`

## class `WorkerClient`

### `__init__(self, http: httpx.AsyncClient, base: str, audience: str)`

### `async call(self, operation: str, body: dict | None = None) -> dict`

## Functions

### `worker_endpoint() -> tuple[str, str]`

### `identity_token(audience: str) -> str`
