# `utils.rollout.runtime_percent`

<small>`utils/rollout/runtime_percent.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/rollout/runtime_percent.py)</small>

Runtime cohort percents and the legacy_sync mode from `rollout_cohorts/_ramp` (contract (f)).

One process-wide cache entry with a 30s TTL. Reads run on the rollout executor, never on the
event loop, with a 1s timeout and SDK retries off. On a read error or a malformed document the
last-known-good value is served indefinitely (source="lkg"). A cold start serves zero while
its first read is pending; after a confirmed read error or missing config, it may use the
caller's env_default. A value is never raised above LKG on error. The bucket functions in
config/ are untouched; only the percent source moves here.

Legacy retirement is stricter: a read error serves mode on until a successful
read, while the other admission percents retain their last-known-good values.

**`RAMP_NAMES`** = `store.RAMP_NAMES`

**`RAMP_DOC_ID`** = `store.RAMP_DOC_ID`

**`RAMP_ENVS`** = `store.RAMP_ENVS`

**`LEGACY_SYNC_MODES`** = `store.LEGACY_SYNC_MODES`

**`TTL_SECONDS`** = `30.0`

**`COLD_READ_WAIT_SECONDS`** = `1.25`

**`LKG_ALERT_SECONDS`** = `300.0`

**`SOURCES`** = `('firestore', 'lkg', 'env_default', 'pending')`

**`RUNTIME_PERCENT_SOURCE`** = `Gauge('omi_runtime_percent_source', 'Current source of runtime percents (1 for the active source): firestore, lkg, env_d`

**`RUNTIME_PERCENT_ERROR_SECONDS`** = `Gauge('omi_runtime_percent_read_error_seconds', 'Seconds since `_ramp` reads started failing; 0 while reads succeed. Ale`

**`RUNTIME_PERCENT_VALUE`** = `Gauge('omi_runtime_percent', 'Effective runtime rollout percent after the TTL read and nesting clamp, including environm`


## class `RampSnapshot`

Frozen view of one environment's `_ramp` entry as this process currently serves it.

Decorators: `dataclass(frozen=True)`

- **`revision`** = `int`
- **`percents`** = `Mapping[str, float]`
- **`legacy_sync`** = `LegacySyncMode`
- **`locked_by`** = `str | None`
- **`source`** = `Literal['firestore', 'lkg', 'env_default', 'pending']`
- **`env`** = `str | None`
- **`updated_at`** = `str | None`
- **`updated_by`** = `str | None`
- **`reason`** = `str | None`
- **`error_seconds`** = `float`

## class `RampEnvironmentError(ValueError)`

The process identity does not map to a `_ramp` environment.

## class `_Loaded` *(internal)*

Decorators: `dataclass`

- **`env`** = `str`
- **`revision`** = `int`
- **`env_doc`** = `dict[str, Any] | None`

## class `_RampCache` *(internal)*

### `__init__(self, reader: Callable[[], dict[str, Any] | None])`

### `start_refresh(self) -> Future | None`

Start at most one read; returns the in-flight future.

### `snapshot(self) -> RampSnapshot`

### `snapshot_now(self) -> RampSnapshot`

### `invalidate(self) -> None`

**Internal methods**

### `_refresh(self, done: Future) -> None`

## class `RuntimePercentCollector(Collector)`

Refresh via the serving TTL on scrape, including idle processes.

Describe is deliberately IO-free: registering the exporter must not read
Firestore. Private worker registries use this same collector as Cloud Run.

### `describe(self) -> Iterable[Metric]`

### `collect(self) -> Iterable[Metric]`

## Functions

### `deployment_env() -> str`

`OMI_DEPLOYMENT` when set (staging), else rollout_environment().

### `clamp_nesting(percents: Mapping[str, float]) -> dict[str, float]`

Batch-nested names and legacy retirement never exceed batch admission at read time.

### `runtime_revision() -> str`

Immutable serving artifact identity; never use the mutable ramp document revision.

### `effective_percents(snapshot: RampSnapshot) -> dict[str, float]`

The same runtime read and env parsers as the consuming config predicates.

Export the numeric controls even when a UID cohort/enable switch prevents a
particular request from using them. Invalid summary config stays NaN so a
guard cannot mistake it for a qualified zero.

### `register_runtime_percent(registry: CollectorRegistry = REGISTRY) -> None`

Idempotent, IO-free wiring for every serving registry.

### `ramp_snapshot() -> RampSnapshot`

### `runtime_percent(name: str, *, env_default: float) -> float`

The `_ramp` percent for this environment, else env_default. Never raises on a serving path.

### `legacy_sync_mode(uid: str | None = None) -> LegacySyncMode`

Retire only the stable cohort; absent/invalid scope keeps legacy on.

Ownerless maintenance may stop globally only at an explicit 100%. The mode
and percent come from one snapshot, so rollback remains one mode write.

### `async warm_ramp() -> None`

Await the first read from async code without blocking the loop (bounded).

### `write_ramp(env: str, change: Mapping[str, Any], *, expected_revision: int, actor: str, reason: str, gate_verdict: Mapping[str, Any] | None = None, firestore_client: Any | None = None) -> int`

CAS write of one environment's entry plus its history row; used only by the controller and ramp_set.

Raises store.RampRevisionConflict when the revision moved and store.RampDocumentError on a change
that violates the schema (range, unknown names, nesting).

### `configure_runtime_percent() -> None`

Bind the config-layer percent and legacy_sync seams to this runtime reader.

## Internal functions

### `_submit_read(fn: Callable[[], None]) -> Future`

### `_on_event_loop() -> bool`

### `_export(snapshot: RampSnapshot) -> bool`

### `_export_values(snapshot: RampSnapshot) -> None`

### `_read_ramp_document() -> dict[str, Any] | None`

### `_snapshot_percent(snapshot: RampSnapshot, name: str, env_default: float) -> float`

### `_utc_now_iso() -> str`

### `_log_value(field_name: str, value: Any) -> str`
