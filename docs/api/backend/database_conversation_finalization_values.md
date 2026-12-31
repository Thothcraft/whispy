# `database.conversation_finalization_values`

<small>`database/conversation_finalization_values.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_finalization_values.py)</small>

Pure timestamp and document-path values shared by finalization and recovery.

## Functions

### `parse_timestamp(value: Any) -> datetime | None`

Parse aware/naive datetimes, ISO-8601 strings, and numeric epoch timestamps to UTC.

### `uid_from_conversation_path(path: str) -> str | None`

Return the uid from a ``users/{uid}/conversations/{conversation_id}`` path.
