# `database.chat_receipts`

<small>`database/chat_receipts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/chat_receipts.py)</small>

Owner-scoped message lookup for persisted chat receipt updates.

## Functions

### `message_receipt_snapshot(user_ref: Any, message_id: str, transaction: Any) -> Any | None`

Messages have auto document IDs; resolve their stored public ID in the owner scope.

Preserves input validation while allowing transactional contention errors to propagate.
