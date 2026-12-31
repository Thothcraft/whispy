# `chat_receipts.dart`

<small>`backend/http/api/chat_receipts.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/chat_receipts.dart)</small>

## class `EditReceiptUndoResult`

Outcome of undoing a chat edit receipt.

## class `ChatReceiptsApi`

`POST /v1/chat/receipts/{receiptId}/undo`. Owner-checked and idempotent on
the server; a second call reports `already_undone` and is still a success.

### `undo(String receiptId)`
