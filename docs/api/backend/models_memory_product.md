# `models.memory_product`

<small>`models/memory_product.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memory_product.py)</small>

Memory product response models.

Wire shapes for ``/memory/*`` product search routes. Source of truth for the
product memory search response schema; routers/utils construct dicts matching
these fields.

## class `ProductMemorySearchItem(BaseModel)`

One product memory search result row.

This is the projection the read seam emits (``_product_memory_result`` in
``utils.memory.memory_read_api`` and the equivalent universal projection in
``MemoryService.default_product_search``) — not a raw ``MemoryItem``.
Unknown keys are preserved so a projection gaining a field does not silently
drop it from the wire.

- **`model_config`** = `ConfigDict(extra='allow')`
- **`memory_id`** = `str`
- **`memory_layer`** = `str`
- **`tier`** = `str`
- **`content`** = `str`
- **`lifecycle_status`** = `str`
- **`processing_state`** = `str`
- **`confidence`** = `Optional[float]`
- **`visibility`** = `Optional[str]`
- **`visibility_source`** = `str`
- **`source`** = `Optional[str]`
- **`date`** = `str`
- **`evidence`** = `List[Dict[str, Any]]`
- **`agent_use`** = `str`
- **`access_reason`** = `str`
- **`superseded_by`** = `Optional[str]`

## class `MemorySearchPolicyPayload(BaseModel)`

Access-policy snapshot attached to product memory search responses.

- **`consumer`** = `str`
- **`app_has_default_memory_grant`** = `bool`
- **`archive_capability`** = `bool`
- **`raw_provenance_capability`** = `bool`

## class `MemoryGlobalReadGateObservability(BaseModel)`

Global memory read kill-switch observability attached to search responses.

- **`source_path`** = `str`
- **`read_decision`** = `str`
- **`fallback_reason`** = `Optional[str]`
- **`reason`** = `str`

## class `ProductRolloutObservability(ReadRolloutConsumerObservability)`

Per-route default-read rollout observability for product memory routes.

Extends the base per-consumer observability with the product-route context
fields added by the shared authorization seam.

- **`surface`** = `str`
- **`archive_capability_required`** = `bool`
- **`archive_capability_granted`** = `bool`
- **`explicit_archive_request`** = `bool`
- **`app_context`** = `Dict[str, Any]`
- **`vector_repair_outbox_enabled`** = `Optional[bool]`

## class `ProductMemorySearchResponse(BaseModel)`

Default-visible product memory search response.

Returned by ``GET /memory/search``.

- **`uid`** = `str`
- **`query`** = `str`
- **`items`** = `List[ProductMemorySearchItem]`
- **`total_count`** = `int`
- **`returned_count`** = `int`
- **`limit`** = `int`
- **`offset`** = `int`
- **`archive_default_visible`** = `bool`
- **`policy`** = `MemorySearchPolicyPayload`
- **`global_read_gate`** = `MemoryGlobalReadGateObservability`
- **`rollout`** = `ProductRolloutObservability`

## class `ArchiveProductMemorySearchResponse(ProductMemorySearchResponse)`

Explicit Archive product memory search response.

Returned by ``GET /memory/archive/search``. Adds the Archive capability
accounting fields on top of the default search response.

- **`archive_capability_required`** = `bool`
- **`archive_capability_granted`** = `bool`

## class `VectorMemorySearchResponse(BaseModel)`

Default-visible vector memory search response.

Returned by ``GET /memory/vector/search``. Vector hits are hydrated through
authoritative ``memory_items`` before returning; the budget/exhaustion and
repair-purge fields describe that hydration process.

- **`uid`** = `str`
- **`query`** = `str`
- **`items`** = `List[MemoryItem]`
- **`scores_by_memory_id`** = `Dict[str, float]`
- **`projection_commit_ids_by_memory_id`** = `Dict[str, str]`
- **`decisions`** = `Dict[str, str]`
- **`total_count`** = `int`
- **`returned_count`** = `int`
- **`limit`** = `int`
- **`overfetch_factor`** = `int`
- **`candidate_budget`** = `int`
- **`max_vector_queries`** = `int`
- **`max_candidate_hydration_reads`** = `int`
- **`timeout_seconds`** = `Optional[float]`
- **`candidate_request_limit`** = `int`
- **`candidate_budget_exhausted`** = `bool`
- **`vector_query_budget_exhausted`** = `bool`
- **`hydration_read_budget_exhausted`** = `bool`
- **`timeout_exhausted`** = `bool`
- **`search_status`** = `str`
- **`legacy_fallback_used`** = `bool`
- **`vector_query_count`** = `int`
- **`queried_candidate_count`** = `int`
- **`hydrated_candidate_count`** = `int`
- **`candidate_hydration_read_count`** = `int`
- **`hydration_rejected_missing_count`** = `int`
- **`hydration_rejected_stale_projection_count`** = `int`
- **`hydration_rejected_stale_vector_count`** = `int`
- **`hydration_rejected_access_denied_count`** = `int`
- **`vector_rejected_count`** = `int`
- **`repair_purge_candidate_count`** = `int`
- **`repair_purge_candidates`** = `List[Dict[str, Any]]`
- **`repair_purge_outbox_record_count`** = `int`
- **`repair_purge_outbox_records`** = `List[Dict[str, Any]]`
- **`archive_default_visible`** = `bool`
- **`telemetry`** = `Dict[str, Any]`
- **`policy`** = `MemorySearchPolicyPayload`
- **`global_read_gate`** = `MemoryGlobalReadGateObservability`
- **`rollout`** = `ProductRolloutObservability`
