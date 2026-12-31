# `database.notes_quality_repair`

<small>`database/notes_quality_repair.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/notes_quality_repair.py)</small>

One quality-repair attempt per effective input, reserved before any paid call.

## Functions

### `visible(row: dict[str, Any]) -> bool`

Use the existing default-read admission predicates, never speaker identity.

### `claim(uid: str, conversation_id: str, key: str, *, expected_revision: Any, expected_input: str | None, expected_output: str | None, firestore_client: Any = None) -> bool`
