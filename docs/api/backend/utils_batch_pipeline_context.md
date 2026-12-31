# `utils.batch_pipeline.context`

<small>`utils/batch_pipeline/context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/context.py)</small>

Authenticated intake provenance projected with existing sync policies.

## class `ResolvedContext`

Decorators: `dataclass(frozen=True)`

- **`target_id`** = `str | None`
- **`binding_reason`** = `str | None`
- **`geolocation`** = `Geolocation | None`
- **`lineage_eligible`** = `bool`

## Functions

### `require_repair_manifest(item, binding, manifest, required)`

### `resolve_context(item: WorkItem, binding: ProjectionBinding, context: dict[str, Any], client: Any, *, projection_item: WorkItem | None = None, require_lineage_fence: bool = False) -> ResolvedContext`

## Internal functions

### `_blocked(message: str, reason: ProjectionBlockReason) -> ProjectionBlocked`

Keep the refusal message/type while attaching a closed log-safe reason.
