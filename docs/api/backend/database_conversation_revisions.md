# `database.conversation_revisions`

<small>`database/conversation_revisions.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_revisions.py)</small>

Firestore revision normalization shared by conversation persistence paths.

## Functions

### `ensure_timezone_aware(value: datetime) -> datetime`

Return an aware datetime, treating legacy naive values as UTC.

### `firestore_revision_datetime(value: Any) -> Optional[datetime]`

Normalize Firestore snapshot metadata to an aware API datetime.
