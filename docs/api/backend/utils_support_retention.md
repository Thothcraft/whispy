# `utils.support.retention`

<small>`utils/support/retention.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/support/retention.py)</small>

``retention check``: what Omi still holds for one account's conversations.

Read-only. For the selected conversations it reports the Firestore document
shape (never decrypted content), every GCS object under the conversation's
audio prefixes (live, noncurrent and soft-deleted), the account's legal hold
and deletion state, and best-effort Firestore backup coverage. It never scans a
whole account: a ``--conversation`` or ``--month`` filter is required, and the
month query is capped at ``CONVERSATION_CAP``.

**`CONVERSATION_CAP`** = `200`

**`DEFAULT_MEMORIES_RECORDINGS_BUCKET`** = `'memories-recordings'`


## class `RetentionCheckError(ValueError)`

The command was asked for something it refuses to do.

## class `_Counters` *(internal)*

### `__init__(self) -> None`

### `as_dict(self) -> dict[str, int]`

## Functions

### `register(groups: Any) -> None`

### `check(args: argparse.Namespace, ctx: Any, record: Any) -> dict[str, Any]`

Read-only; ``ctx.apply`` is ignored.

## Internal functions

### `_firestore_client() -> Any`

### `_storage_client() -> Any`

### `_firestore_admin_client() -> Any`

### `_private_cloud_sync_bucket() -> str`

### `_memories_recordings_bucket() -> str`

### `_parse_month(value: str) -> tuple[datetime, datetime]`

### `_get(doc_ref: Any, counters: _Counters) -> Any`

### `_snapshot_dict(snapshot: Any) -> dict[str, Any] | None`

### `_select_conversations(client: Any, uid: str, conversation_id: str | None, month: tuple[datetime, datetime] | None, counters: _Counters) -> tuple[list[tuple[str, dict[str, Any] | None]], bool]`

### `_segment_shape(data: dict[str, Any]) -> tuple[bool, int | str | None]`

(transcript present, segment count | 'encrypted' | None) without decrypting.

### `_conversation_report(conversation_id: str, data: dict[str, Any] | None) -> dict[str, Any]`

### `_storage_prefixes(uid: str, conversation_id: str) -> list[tuple[str, str]]`

### `_iso(value: Any) -> str | None`

### `_list_prefix(storage: Any, bucket: str, prefix: str, counters: _Counters) -> dict[str, Any]`

### `_account_state(client: Any, uid: str, counters: _Counters) -> dict[str, Any]`

### `_duration_seconds(value: Any) -> float | None`

### `_backup_coverage(firestore_client: Any) -> dict[str, Any]`
