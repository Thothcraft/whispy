# `models.memory_admin`

<small>`models/memory_admin.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memory_admin.py)</small>

Memory admin response models.

Wire shapes for ``/memory/admin/*`` routes. Source of truth for the memory
admin response schema; routers/utils construct dicts matching these fields.

## class `ReadRolloutCapabilities(BaseModel)`

Raw memory default-read rollout capability flags for one consumer.

- **`legacy_only`** = `bool`
- **`shadow_artifacts_enabled`** = `bool`
- **`memory_writes_enabled`** = `bool`
- **`memory_reads_enabled`** = `bool`
- **`legacy_reads_authoritative`** = `bool`

## class `ReadRolloutConsumerObservability(BaseModel)`

Per-consumer default-read rollout decision observability.

Produced by ``build_default_read_rollout_observability``. Shared between the
admin rollout report (``consumers`` map values) and the product-route
``rollout`` field (extended by ``ProductRolloutObservability``).

- **`consumer`** = `str`
- **`enabled`** = `bool`
- **`reason`** = `str`
- **`read_decision`** = `str`
- **`mode`** = `str`
- **`memory_reads_enabled`** = `bool`
- **`legacy_reads_authoritative`** = `bool`
- **`default_memory_grant`** = `bool`
- **`archive_default_visible`** = `bool`
- **`archive_capability`** = `bool`
- **`fallback_reason`** = `Optional[str]`
- **`capabilities`** = `ReadRolloutCapabilities`

## class `ShortTermLifecycleRunResponse(BaseModel)`

Counts and outcome of a Short-term lifecycle worker run for one user.

Returned by ``POST /memory/admin/users/{uid}/short-term-lifecycle/run``.

- **`uid`** = `str`
- **`run_id`** = `str`
- **`evaluated_at`** = `str`
- **`evaluated_count`** = `int`
- **`created_count`** = `int`
- **`existing_count`** = `int`
- **`skipped_count`** = `int`
- **`transition_count`** = `int`
- **`skipped_memory_ids`** = `List[str]`
- **`default_access_allowed`** = `bool`
- **`archive_default_visible`** = `bool`
