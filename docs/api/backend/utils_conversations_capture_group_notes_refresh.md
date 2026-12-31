# `utils.conversations.capture_group_notes_refresh`

<small>`utils/conversations/capture_group_notes_refresh.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/capture_group_notes_refresh.py)</small>

Bounded notes refreshes when a shared-speech group gains meeting evidence.

**`MAX_REFRESHES_PER_GROUP`** = `3`

**`_PRIMARY_META_FIELDS`** = `['id', 'capture_group', 'external_data', 'deleted', 'discarded', 'status', ENGINE_FIELD, EPOCH_FIELD]`


## Functions

### `refresh_primary_notes(uid: str, conversation_id: str) -> bool`

Regenerate a primary's notes once for new, shareable meeting evidence.

The group-state reservation deduplicates evidence fingerprints and caps paid
attempts. The conversation claim still coordinates against user reprocess
and ordinary writers, while the final Firestore transaction fences both
the current group revision and the reservation receipt with the notes write.

## Internal functions

### `_meta_row(uid: str, conversation_id: str) -> Optional[Mapping[str, Any]]`

### `_eligible_primary_row(row: Any) -> bool`

### `_meeting_evidence_fingerprints(uid: str, primary_row: Mapping[str, Any], member_rows: Mapping[str, Mapping[str, Any]]) -> dict[str, str]`

Stable digests for shareable desktop meeting evidence in this group.

### `_has_new_evidence(state: Mapping[str, Any], member_fingerprints: Mapping[str, str]) -> bool`

### `_group_revision_moved(uid: str, conversation_id: str, gap) -> bool`
