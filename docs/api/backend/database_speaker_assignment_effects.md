# `database.speaker_assignment_effects`

<small>`database/speaker_assignment_effects.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/speaker_assignment_effects.py)</small>

Transactional side effects of one manual speaker assignment.

Extracted from ``database.conversations.assign_conversation_speaker`` so the
label, person evidence, owner-profile retraction and the durable
speaker-learning ledger commit in one transaction without growing that module.
All document reads complete before the first staged write.

## class `AssignmentBookkeeping`

Decorators: `dataclass`

- **`enabled`** = `bool`
- **`involved`** = `bool`
- **`recurring_events`** = `tuple`

## Functions

### `run_assignment_transaction(client: Any, assign: Any, *, uid: str) -> Any`

### `persist_assignment_effects(transaction: Any, user_ref: Any, uid: str, conversation_id: str, before: Sequence[Mapping[str, Any]], segments: list, receipt: dict, resolved: list, previous: set, *, person_id: Optional[str], is_user: bool, use_for_speech_training: bool, evidence_source: str, rejection: Optional[dict], donor_ids: Sequence[str], bookkeeping: AssignmentBookkeeping, owner_segment_ids: Optional[list] = None) -> tuple[list[str], list[Mapping[str, Any]]]`

Return the removed sample paths and the relabeled previous segments.

### `owner_confirmation_updates(current, owner_confirmation, segment_only, selected_speaker_id, owner_segment_ids, selected_segment_ids, is_user)`

### `record_shadow_correction(current, resolved, logger)`

### `record_assignment_commit(uid, result, logger)`

Best-effort observation must never turn a committed label into a failed outcome.
