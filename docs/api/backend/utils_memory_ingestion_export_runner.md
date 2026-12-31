# `utils.memory_ingestion.export_runner`

<small>`utils/memory_ingestion/export_runner.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory_ingestion/export_runner.py)</small>

**`DEFAULT_EXPORT_ROOT`** = `'omi-export-bigbeeme33-30day-20260608-1611/'`


## class `ExportDataset`

Decorators: `dataclass`

- **`segments`** = `list[dict[str, Any]]`
- **`memories`** = `list[dict[str, Any]]`
- **`sessions`** = `list[dict[str, Any]]`

## Functions

### `async run_export(args: argparse.Namespace) -> None`

### `main() -> None`

## Internal functions

### `_read_export(zip_path: str, export_root: str) -> ExportDataset`

### `_build_user_state(memories: list[dict[str, Any]], limit: int) -> UserStateSnapshot`

### `_group_segments_by_session(segments: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]`

### `_build_pipeline_input(*, run_id: str, session_id: str, session_segments: list[dict[str, Any]], user_state: UserStateSnapshot, actor_id: str, actor_name: str, routing_profile: str) -> MemoryPipelineInput`

### `_routing_config(profile: str) -> RoutingConfig`

### `_run_config(args: argparse.Namespace) -> dict[str, Any]`

### `_assert_resume_config_compatible(manifest: dict[str, Any], run_config: dict[str, Any], allow_legacy_resume: bool) -> None`

### `_output_summary(output: dict[str, Any]) -> dict[str, Any]`

### `_combine_outputs(run_dir: Path) -> None`

### `_write_debug_trace(run_dir: Path) -> dict[str, Any]`

### `_debug_trace_row(output: dict[str, Any], frame: dict[str, Any], decision: dict[str, Any], review_item: dict[str, Any] | None) -> dict[str, Any]`

### `_trace_arguments(arguments: dict[str, Any]) -> dict[str, Any]`

### `_object_value(value: Any) -> Any`

### `_entity_name(value: Any) -> str | None`

### `_summarize_manifest(manifest: dict[str, Any]) -> dict[str, Any]`

### `_load_env_file(path: str | None) -> None`

### `_load_manifest(run_dir: Path) -> dict[str, Any]`

### `_write_json(path: Path, value: Any) -> None`

### `_fingerprint(value: Any) -> str`

### `_print_progress(index: int, total: int, run_id: str, status: str, summary: dict[str, Any]) -> None`

### `_event_sort_key(segment: dict[str, Any]) -> tuple[float, int, str]`

### `_parse_dt(value: Any) -> datetime | None`

### `_safe_id(value: str) -> str`

### `_now_iso() -> str`
