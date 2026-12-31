# `utils.messaging.undo`

<small>`utils/messaging/undo.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/undo.py)</small>

Five-minute surface-scoped inverse receipts. Never replay ambiguous inverses.

**`UNDO_MINUTES`** = `5`

**`APP_RECEIPT_SCOPE`** = `'__app_receipts__'`


## class `UndoStore`

### `__init__(self, store = None)`

### `ref(self, uid, session, receipt_id = 'last')`

### `undo_for_owner(self, uid, receipt_id)`

### `bind_message(self, uid, receipt_id, message_id)`

### `update_message_block(self, uid, receipt_id, undone_at)`

### `record(self, uid, session, kind, object_id, before, after) -> ActionReceipt`

### `prune_expired(self, uid, session, *, now = None)`

### `fenced_set(self, uid, session, payload, *, receipt_id = 'last', turn_id = None)`

### `reserve_selection(self, uid, session, turn_id)`

### `bind_bubble(self, uid, session, receipt_id, bubble_id)`

### `mark_edited(self, uid, session, receipt_id)`

### `select_receipt(self, uid, session)`

### `undo(self, uid, session, receipt_id = None)`

## Functions

### `state_hash(value)`

### `edit_receipt_block(receipt_id, kind, object_id, before, after)`

### `action_receipt(receipt_id, kind, object_id, before, after)`

### `record_write(uid, kind, object_id, before, after)`

### `record_created_memory(uid, memory_id)`

### `apply_inverse(uid, payload)`

### `async prepare_channel_write(uid, tool_name)`

## Internal functions

### `_date(value)`
