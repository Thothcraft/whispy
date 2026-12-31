# `routers.chat_receipts`

<small>`routers/chat_receipts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/chat_receipts.py)</small>

Authenticated owner undo for shared chat edit receipts.

## Functions

### `async undo_chat_receipt(receipt_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/chat/receipts/{receipt_id}/undo', response_model=UndoChatReceiptResponse)`

Undo an owner-scoped chat write once and return its updated content block.
