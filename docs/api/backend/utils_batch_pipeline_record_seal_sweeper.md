# `utils.batch_pipeline.record_seal_sweeper`

<small>`utils/batch_pipeline/record_seal_sweeper.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_seal_sweeper.py)</small>

Bounded CronJob coordinator. No inventory, plans, IDs or errors are logged.

**`DISCOVERY_LIMIT`** = `128`

**`SEAL_LIMIT`** = `64`

**`POD_LIST_PATH`** = `f'/api/v1/namespaces/{NAMESPACE}/pods?labelSelector=app.kubernetes.io%2Fname%3Dpusher'`

**`SERVICE_ACCOUNT_PATH`** = `Path('/var/run/secrets/kubernetes.io/serviceaccount')`

**`MAX_INVENTORY_BYTES`** = `8 * 1024 * 1024`


## class `SweepReport(TypedDict)`

- **`event`** = `str`
- **`outcome`** = `str`
- **`mode`** = `str`
- **`discovered`** = `int`
- **`backlog`** = `int`
- **`omi_record_seal_refused_age_seconds`** = `int`
- **`omi_record_seal_refused_count`** = `int`
- **`oldest_unsealed_seconds`** = `int`
- **`oldest_unsealed_over_four_hours`** = `bool`
- **`bare_token_skips`** = `int`
- **`discovery_saturated`** = `bool`
- **`dispositions`** = `dict[str, int]`
- **`classified`** = `int`
- **`candidates`** = `int`

## class `SweepReadStore`

Read-only view: no Begin/Commit RPCs for single-document classification.

Planning reads need no transaction: apply_seals rechecks the exact job and
row plus privacy and producer proof inside its original write transaction.
No cache: planning must reread rows after classification.

### `__init__(self, store, budget)`

### `run(self, body)`

### `get(self, table, key)`

## Functions

### `read_pusher_pod_proof()`

One TLS-verified, consistent PodList. Partial lists never prove absence.

### `discover_pending(client, namespace, *, budget = None, limit = DISCOVERY_LIMIT)`

Reuse the drainer's state/available_at index, with a hard read bound.

### `require_fresh_proof(proof)`

### `sweep(store, storage_client, artifacts, *, inventory = read_pusher_pod_proof, discover = discover_pending, mode: str = 'apply', budget = None, progress = lambda _: None, interrupt_io = False, runtime_reads = False, discovery_limit = DISCOVERY_LIMIT, seal_limit = SEAL_LIMIT) -> SweepReport`

Fail closed before writes on any discovery, inventory or planning IO error.

### `run(*, progress = lambda _: None)`
