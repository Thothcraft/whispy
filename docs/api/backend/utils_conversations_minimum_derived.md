# `utils.conversations.minimum_derived`

<small>`utils/conversations/minimum_derived.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/minimum_derived.py)</small>

Server minimums retain capture/webhooks but never request derived intelligence.

Use the persisted output marker rather than re-evaluating flags or thresholds:
deferred consumers must agree with the notes decision that actually served.
A later enriched replacement naturally removes this restriction.

## Functions

### `is_server_minimum(conversation: Any) -> bool`

### `intentional_short_clip_minimum(row: Mapping[str, Any]) -> bool`

Only the server's floor decision waives a summary; provider faults still owe one.

### `waive_short_clip_summary_debt(write: dict[str, Any], context: dict[str, Any] | None) -> None`

Retire summary debt without the terminal marker that suppresses creation delivery.
