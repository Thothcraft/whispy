# `utils.batch_pipeline.record_seal_cluster_repair`

<small>`utils/batch_pipeline/record_seal_cluster_repair.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_seal_cluster_repair.py)</small>

Independent repair coordinator; private row inputs, aggregate outputs only.

Each row uses a disposable process. A stuck SDK/native call cannot consume a
slot indefinitely or share cloud clients with another row. Only an encrypted
maintenance frontier persists; no planner/apply semantics are reimplemented here.

**`MAX_ROWS`** = `1024`

**`MAX_SCAN`** = `10000`

**`CUSTODY_MAINTENANCE_SECONDS`** = `30`

**`NEAR_DEAD_LETTER_SECONDS`** = `86400`

**`DISPOSITIONS`** = `frozenset({'eligible', 'sealed', 'sealed_registered', 'already_registered', 'already_closed', 'not_pending', 'not_batch_`

**`BLOCKERS`** = `frozenset({'partial_barrier', 'producer_pending_tokens', 'upload_failed', 'already_closed_job_pending', 'conversation_mi`


## class `DiscoveryProgress`

One content-free malformed-row count across all polls/legs in a run.

### `__init__(self, progress)`

### `__call__(self, event)`

### `refuse_malformed(self, document_id)`

### `flush(self)`

## class `FreshLane`

Always probe the live newest page; separately walk its bounded recent tail.

No persisted sweep horizon and no writes. Two pages per poll bound read cost;
a retry exclusion set prevents chronic refusals consuming every fresh poll.

### `__init__(self, client, *, shard = 0, shards = 1, progress = lambda _: None)`

### `__call__(self, exclude)`

## class `RowProcess(subprocess.Popen)`

Own the row's session, including any ffmpeg decoder descendants.

### `kill(self) -> None`

## class `RowOutput`

Drain bounded JSON lines without waiting for a live child to close stdout.

### `__init__(self, process)`

### `accept(self, line)`

### `drain(self, finished = False)`

## Functions

### `valid_metric_clock(started)`

Finite positive clock for metrics and stored urgent-deadline validation.

### `silent_dependencies()`

`@contextmanager`

Also suppress native SDK output; never store provider errors or inputs.

### `repair_one(store, storage, artifacts, path, *, flags, inventory, budget, mode = 'apply', reason_out = None)`

Fresh proof for every row, singleton canonical plan and same-digest apply.

### `settled(data)`

Rows a repair attempt can only refuse until their state changes.

A recent valid partial barrier is repair's `already_partial`; a deleted, discarded
or sync-disabled row is `privacy_refused`. Both used to take a worker slot
on every pass (207 of 208 attempts in prod 2026-11-04), so the cursor
crawled while recent stuck captures waited. Any change to the mark, upload
revision or privacy fields makes the row eligible again on the next pass.

### `discover(client, *, budget, after = None, max_rows = MAX_ROWS, max_scan = MAX_SCAN, advance_rows = MAX_ROWS, selected_cursors = None, shard = 0, shards = 1)`

Page past closed rows; newest finished first within each bounded pass.

Both owners use the canonical record identity. Sync rows without a job are
refused by the existing no-job planner (which only registers batch_live).
Projection excludes transcript/content. Bounds are reported, never treated
as an empty-backlog proof.

### `pending_blocker(row)`

### `discover_jobs(client, *, budget, after = None, max_rows = 8, max_scan = 128, selected_cursors = None, progress = lambda _: None, metric_ages = None, urgent = False, invalid_clock_counts = None, fresh = False, exclude = frozenset(), newest = False, shard = 0, shards = 1)`

`@read_origin('job:record_seal_cluster_repair:discover_jobs')`

Newest pending jobs, or earliest near-dead-letter deadline, with bounded cursors.

Missing/non-finite/non-numeric enqueue clocks were already ineligible in
the name scan; the age query does not remove any eligible record. Keep the
local age/identity filters in both modes. Never use mutable available_at.

### `launch_row(path, seconds, mode)`

### `stop(process)`

### `coordinate(rows, *, workers, row_seconds, run_seconds, mode, launch = launch_row, clock = time.monotonic, pause = time.sleep, progress = lambda _: None, attempted = lambda _: None, fresh = None, fresh_workers = 0, bootstrap_rows = 0, backlog = None)`

Bound total concurrency and wall time; reap every child, including on failure.

### `row_main(payload, *, progress = lambda _: None)`

### `validate_partition(shard, shards)`

### `owns_record(uid, cid, *, shard, shards)`

### `run(*, progress = lambda _: None, shard = 0, shards = 1, deadline = None, before = lambda: None, phase_progress = None)`

## Internal functions

### `_run(*, progress, shard, shards, deadline = None, phase_progress = lambda _: None)`
