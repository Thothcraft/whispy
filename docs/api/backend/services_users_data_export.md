# `services.users.data_export`

<small>`services/users/data_export.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/users/data_export.py)</small>

**`TASK_EXPORT_COLLECTIONS`** = `('candidates', 'goals', 'workstreams', 'staged_tasks', 'task_recurrence_inbox', 'task_feedback', 'task_outcomes', 'task_`

**`TASK_NESTED_EXPORT_COLLECTIONS`** = `(('goal_events', 'goals', 'events'), ('goal_history', 'goals', 'goal_history'), ('workstream_events', 'workstreams', 'ev`

**`MEMORY_SWEEP_EXPORT_COLLECTIONS`** = `('daily_memory_sweep_sources', 'daily_memory_sweep_daily_summary_staged', 'daily_memory_sweep_onboarding_staged', 'daily`

**`JIT_EXPORT_COLLECTIONS`** = `('jit_trigger_feedback', 'jit_proactivity_events', 'jit_proactivity_daily_budgets', 'jit_proactivity_candidate_turns')`

**`MEMORY_REVIEW_EXPORT_COLLECTIONS`** = `('memory_review_queue', 'memory_corrections')`

**`MEMORY_LEDGER_EXPORT_COLLECTIONS`** = `('memory_items', 'memory_operations', 'memory_commits', 'memory_deletion_receipts', 'memory_source_replacements', 'memor`


## class `PortabilityExportIncomplete(RuntimeError)`

A retained user-data object could not be included in the export.

## Functions

### `iter_user_data_export(uid: str, *, read_context: Optional[PortabilityReadContext] = None) -> Iterator[str]`

### `iter_user_data_export_streaming(uid: str, *, read_context: Optional[PortabilityReadContext] = None) -> Iterator[str]`

## Internal functions

### `_json_default(obj: object) -> str`

### `_dumps(obj: object, **kwargs: Any) -> str`

json.dumps that fails closed on NaN/Infinity instead of writing an invalid JSON token.

Firestore permits these non-finite float values, but the default json encoder
(allow_nan=True) writes them as bare NaN/Infinity/-Infinity tokens, which strict
JSON parsers reject -- silently corrupting the completed export.

### `_dump(obj: object, fp: IO[str], **kwargs: Any) -> None`

json.dump counterpart of `_dumps` for direct-to-spool writes.

### `_yield_json_array(items: Iterable[Mapping[str, Any]]) -> Iterator[str]`

### `_spool_export_memories_json(uid: str) -> IO[str]`

Materialize the memories JSON array before any bytes reach the client.

Spools to a bounded in-memory buffer with automatic disk spillover so large
exports stay scalable without emitting partial JSON when iteration fails.

### `_export_photo_manifest(uid: str, conversation_id: str, photo: Mapping[str, Any], *, require_bytes: bool = True) -> JsonRecord`

Return a portable photo manifest, including durable bytes when present.

``require_bytes`` controls the no-reference case: frame requests in a
retained state must abort (their bytes are known to exist, so omitting
them would silently drop durable data), while legacy conversation photo
rows can legitimately hold no bytes anywhere and must not permanently
deny the user their export.

### `_iter_user_data_export_from_spool(uid: str, memories_spool: IO[str] | None) -> Iterator[str]`
