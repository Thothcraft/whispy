# `utils.sync.recovery_source`

<small>`utils/sync/recovery_source.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/recovery_source.py)</small>

Same-owner deletion authority for an ignored recovery target; no chronology proof.

## Functions

### `recovery_source_conversation(uid: str, conversation_id: str | None) -> str | None`

Return only a live same-account source, preserving all existing privacy denials.
