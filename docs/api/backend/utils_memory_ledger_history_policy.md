# `utils.memory.ledger_history_policy`

<small>`utils/memory/ledger_history_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/ledger_history_policy.py)</small>

Admission policy for the retained canonical-ledger history API.

**`LEDGER_SCHEMA_VERSION`** = `'knowledge_ledger.v1'`


## Functions

### `is_ledger_history_item(item: MemoryItem, row: MemoryDB) -> bool`

Return whether one canonical row belongs to the explicit history view.
