# `database.review_memory_hygiene`

<small>`database/review_memory_hygiene.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/review_memory_hygiene.py)</small>

Atomic reversible canonical fact lifecycle edits, with Dream's Review journal.

Retirement closes a row as superseded history without deleting it. Replacement
links that history to an existing newer fact or a new ledger tail. Undo restores
all prior row fields and graph assertions; a new tail remains closed history.

## Functions

### `fact(uid, key, raw)`

### `commit_items(tx, uid, operation_id, items, **kwargs)`

### `record_change(uid, change, edit, edit_key, *, expected_records = None)`

### `set_undone(uid, change_id, undone)`

## Internal functions

### `_conversation_refs(edit)`

### `_supersede_evidence(uid, edit, edit_key, change)`

One evidence object per cited conversation, in deterministic order.

Conversation deletion/reprocessing discovers affected rows through
MemoryItem.source_ids, which is computed from each evidence object's
source_id/conversation_id alone; quote_refs are display-only. Binding
every cited conversation keeps the new active fact inside its sources'
cohort, so deleting or reprocessing the conversation reaches this row.

### `_effective_from(edit, now)`

### `_replacement_sensitivity_labels(text, inherited)`

Conservative labels for free-form replacement content.

Never drop the predecessor's restricted labels, and screen the new text
with the shared ingestion secret patterns: an inherited-unrestricted label
set would otherwise clear newly secret-shaped content for vector delivery.

### `_background_pass()`
