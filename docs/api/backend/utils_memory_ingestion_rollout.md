# `utils.memory_ingestion.rollout`

<small>`utils/memory_ingestion/rollout.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory_ingestion/rollout.py)</small>

**`LEGACY_MIGRATION_VERSION`** = `'genesis_ledger_backfill.v1'`

**`LEGACY_EVIDENCE_KIND`** = `'legacy_memory_without_raw_artifact'`

**`LEGACY_CAPTURE_CONFIDENCE`** = `0.5`


## class `MemoryGraphRolloutFlags`

Decorators: `dataclass(frozen=True)`

- **`write_mode`** = `WriteMode`
- **`read_mode`** = `ReadMode`
- **`parity_status`** = `GateStatus`
- **`shadow_eval_status`** = `GateStatus`
- **`benchmark_compare_status`** = `GateStatus`
- **`force_graph_read`** = `bool`

## class `MemoryGraphRolloutDecision`

Decorators: `dataclass(frozen=True)`

- **`write_legacy`** = `bool`
- **`write_graph`** = `bool`
- **`read_source`** = `ReadMode`
- **`shadow_eval`** = `bool`
- **`benchmark_compare`** = `bool`
- **`rollback_read_source`** = `ReadMode`

## Functions

### `decide_rollout(flags: MemoryGraphRolloutFlags) -> MemoryGraphRolloutDecision`

### `legacy_memory_to_migrated_fact(memory: dict[str, Any], *, migration_time: datetime, migration_version: str = LEGACY_MIGRATION_VERSION) -> dict[str, Any]`

### `build_genesis_ledger_backfill(uid: str, legacy_memories: list[dict[str, Any]], *, migration_time: datetime | None = None, migration_version: str = LEGACY_MIGRATION_VERSION) -> dict[str, Any]`

### `project_graph_head_to_legacy_view(head_facts: dict[str, dict[str, Any]] | list[dict[str, Any]]) -> list[dict[str, Any]]`

### `diff_legacy_vs_graph_projection(legacy_rows: list[dict[str, Any]], graph_head_facts: dict[str, dict[str, Any]] | list[dict[str, Any]]) -> dict[str, Any]`

### `benchmark_rows_from_pipeline_outputs(outputs: list[dict[str, Any]], *, example_id_by_run_id: dict[str, str] | None = None) -> list[dict[str, Any]]`

### `compare_benchmark_summaries(legacy_summary: dict[str, Any], graph_summary: dict[str, Any]) -> dict[str, Any]`

## Internal functions

### `_legacy_comparable(memory: dict[str, Any]) -> dict[str, Any]`

### `_legacy_epistemic_status_and_veracity(memory: dict[str, Any]) -> tuple[str, float]`

### `_add_fact(fact: dict[str, Any]) -> dict[str, Any]`

### `_supersede_fact(fact_id: str, *, by: str, kind: str, valid_interval: dict[str, Any]) -> dict[str, Any]`

### `_retract_fact(fact_id: str, *, reason: str) -> dict[str, Any]`

### `_build_commit(parent_commit_id: str | None, mutations: list[dict[str, Any]], *, run_id: str, commit_time: datetime) -> dict[str, Any]`

### `_first_present(memory: dict[str, Any], *keys: str) -> Any`

### `_parse_datetime(value: Any) -> datetime | None`
