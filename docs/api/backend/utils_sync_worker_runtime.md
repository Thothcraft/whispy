# `utils.sync.worker_runtime`

<small>`utils/sync/worker_runtime.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/worker_runtime.py)</small>

Dedicated CPU pull entrypoint; never imports main, routers or serving pumps.

Each lease executes in its own process group so lease loss kills executor
leaves before the Cloud Tasks fallback can run the same job.

**`POLL_SECONDS`** = `5`

**`HEARTBEAT_SECONDS`** = `120`

**`WORK_DEADLINE_SECONDS`** = `1380`

**`EMPTY_POLL_MAX_SECONDS`** = `60`


## class `Runtime`

### `__init__(self, client: WorkerClient)`

### `async tick(self) -> None`

### `async execute(self, lease: dict) -> None`

### `async run(self) -> None`

## Functions

### `async launch_job(env: dict[str, str])`

### `create_app() -> FastAPI`

### `main() -> None`
