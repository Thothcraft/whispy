# `database.conversation_merge_policy`

<small>`database/conversation_merge_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/conversation_merge_policy.py)</small>

Pure persisted-receipt admission policy shared by manual merge owners.

## Functions

### `source_has_merge_receipt(row: Mapping[str, Any]) -> bool`

A retained source already incorporated into a target is not fresh input.
