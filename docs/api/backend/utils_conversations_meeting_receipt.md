# `utils.conversations.meeting_receipt`

<small>`utils/conversations/meeting_receipt.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/meeting_receipt.py)</small>

Durable meeting-treatment receipt without automatic Chat delivery.

The finalization job is authoritative. Conversation fields are a read projection
for API and post-processing consumers. Chat is reserved for user turns.

## Functions

### `is_desktop_meeting_role(conversation: Any) -> bool`

### `projected_meeting_treatment_eligible(conversation: Any) -> bool`

Read the durable conversation projection without recomputing policy.

### `record_finalized_meeting_receipt(uid: str, conversation: Any, *, finalization_job_id: str | None = None, firestore_client: Any = None) -> dict[str, Any] | None`

Persist one auditable verdict for a finalized desktop meeting.

## Internal functions

### `_value(item: Any, name: str, default: Any = None) -> Any`
