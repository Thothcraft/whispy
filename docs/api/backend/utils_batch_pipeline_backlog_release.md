# `utils.batch_pipeline.backlog_release`

<small>`utils/batch_pipeline/backlog_release.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/backlog_release.py)</small>

Uncached, fail-closed hourly provider backlog budget; called inside merge's transaction.

**`COMMITTED`** = `Counter('omi_batch_pipeline_backlog_committed_total', 'Observed metered backlog commits')`

**`REFUSED`** = `Counter('omi_batch_pipeline_backlog_refused_total', 'Backlog gate refusals', ['reason'])`

**`FIELDS`** = `('state', 'rate_per_hour', 'reach_seconds', 'window', 'tokens_used', 'updated_at')`

**`POLICY_FIELDS`** = `('schema_version', 'mode', 'owner_keys')`

**`HEARTBEAT_AGE`** = `Gauge('omi_batch_pipeline_backlog_heartbeat_age_seconds', 'Age at last gate observation')`

**`TOKENS_GRANTED`** = `Counter('omi_batch_pipeline_backlog_tokens_granted_total', 'Observed durable token grants')`

**`ALLOWLIST_HITS`** = `Counter('omi_batch_pipeline_backlog_allowlist_hits_total', 'Observed commits for allowlisted owners')`

**`TOKENS_USED`** = `Gauge('omi_batch_pipeline_backlog_window_tokens_used', 'Durable usage at last heartbeat or commit')`

**`WINDOW`** = `Gauge('omi_batch_pipeline_backlog_token_window', 'Epoch hour of observed durable usage')`


## class `Gate`

Decorators: `dataclass(frozen=True)`

- **`state`** = `str`
- **`rate_per_hour`** = `int`
- **`reach_seconds`** = `int`
- **`window`** = `int`
- **`tokens_used`** = `int`
- **`updated_at`** = `float`
- **`schema_version`** = `int`
- **`mode`** = `str`
- **`owner_keys`** = `tuple[str, ...]`

### `parse(cls, row: dict) -> 'Gate | None'`

`@classmethod`

Every field is required and nothing else is allowed: a partial document must not reset the budget.

### `refusal(self, job: dict, now: float) -> str | None`

### `hour(self) -> int`

The heartbeat is the one clock for the budget hour, so a committer's fast or slow clock cannot roll it.

### `used(self) -> int`

## Functions

### `read(tx, job: dict, now: Callable[[], float], source: str) -> tuple[dict | None, str | None]`

Return the token write, or a bounded refusal. Never refresh the operator heartbeat.

### `projection_refusal(tx, owner: dict, depth: int, *, owner_key: str, owner_id: str) -> str | None`

Reuse the owner log/projection watermark, but uncertainty cannot grant backlog headroom.

## Internal functions

### `_number(value: object) -> TypeGuard[float]`
