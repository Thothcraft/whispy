# `database.action_item_refresh_policy`

<small>`database/action_item_refresh_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/action_item_refresh_policy.py)</small>

Pure add-only task reconciliation. Receipts remember exact identities after hard deletion.

No anchor matching. An edited task is never overwritten; its prior normalized key
remains an alias once enrolled. Missing receipt targets are deletion intent, not
permission to recreate. Pre-enrollment hard deletes/edits cannot be reconstructed.

**`LIMIT`** = `200`

**`RECEIPT`** = `'action_item_refresh'`


## Functions

### `key(value: object) -> str`

### `enroll(ledger: dict[str, list[str]], rows: dict[str, dict]) -> None`

### `protected_donor(row: dict, aliases: list[str]) -> bool`

Keep manual, edited, linked or curated rows. Uncertain historical edits stay kept.

### `plan(conversation_id: str, rows: dict[str, dict], items: list[dict], receipt: dict, generation: int, *, donor_rows: dict[str, dict] | None = None, donor_receipt: dict | None = None) -> tuple[dict, dict[str, dict], dict[str, dict], dict[str, int]]`

Return receipt, creates, partial updates and bounded counters (all reads supplied).
