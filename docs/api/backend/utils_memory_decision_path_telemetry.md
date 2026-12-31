# `utils.memory.decision_path_telemetry`

<small>`utils/memory/decision_path_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/decision_path_telemetry.py)</small>

Stable, text-free telemetry for canonical memory capture and promotion.

**`MEMORY_DECISION_PATH_EVENT`** = `'canonical_memory_decision_path.v1'`


## Functions

### `classify_model_about(about: str | None, *, user_name: str | None, speaker_label: str | None) -> str`

Reduce model-authored `about` to a non-PII aggregation token.

### `model_about_disagrees_with_attribution(model_about: str, attribution: SubjectAttribution) -> bool`

Compare directional model attribution with the grounded resolver verdict.

### `emit_memory_capture_decision(logger: logging.Logger, *, uid: str, memory_id: str, conversation_id: str, capture_regime: str, subject_attribution: SubjectAttribution, model_about: str, attribution_disagreed: bool, distinct_speaker_ids: int, owner_speaker_ids: int, owner_trust: OwnerTrust) -> None`

### `emit_memory_promotion_decision(logger: logging.Logger, *, uid: str, memory_id: str, route: str, reconciliation: str, relationship_to_user: str, aboutness: str, basis_for_memory: str, confidence: str, status: str) -> None`

### `emit_memory_sweep_decision(logger: logging.Logger, *, uid: str, local_date: str, dropped_subjectless: int, dropped_basis_proposed: int, demoted_owner_untrusted: int, skipped_duplicate_lookup: int) -> None`

Emit text-free candidate-gate counters for one completed-day sweep.

### `emit_memory_promotion_failure(logger: logging.Logger, *, uid: str, memory_id: str, status: str, reason_code: str, route: str = 'none') -> None`

Emit a text-free terminal for a decision stage that did not apply.

## Internal functions

### `_normalized_subject_label(value: str | None) -> str`

### `_emit(logger: logging.Logger, payload: dict[str, Any]) -> None`
