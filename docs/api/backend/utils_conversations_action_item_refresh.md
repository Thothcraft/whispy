# `utils.conversations.action_item_refresh`

<small>`utils/conversations/action_item_refresh.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/action_item_refresh.py)</small>

Automatic refresh orchestration. Persistence precedes vectors, claim, and delivery.

Existing rows never enter task-app delivery or reminder rescheduling. This includes
Apple-linked tasks: preserving their original IDs and fields avoids replacement's
last-writer-wins problem. Delivery of newly added rows is claimed once, not retried
on an ambiguous provider outcome. The legacy writer handles all other triggers.

**`OUTCOMES`** = `('kept_existing', 'added_new', 'transferred_from_donor', 'skipped_duplicate', 'disabled')`


## Functions

### `preserve(uid: str, conversation: Any, items: list[dict], trigger: Any, vectors: Callable) -> bool`

### `transfer_donor(uid: str, donor_id: str, survivor_id: str) -> None`

## Internal functions

### `_emit(counts: dict[str, int]) -> None`

### `_deliver(uid: str, conversation_id: str, rows: list[dict]) -> None`
