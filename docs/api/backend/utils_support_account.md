# `utils.support.account`

<small>`utils/support/account.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/support/account.py)</small>

``account`` commands: allowlisted, ticket-scoped account operations.

v1 ships only the read-only ``summary``. Write operations are added one at a
time after review; deletes and refunds are never offered here.

**`_SUMMARY_FIELDS`** = `('created_at', 'language', 'time_zone', 'last_active_at', 'last_active_platform', 'signup_platform', 'platforms_used')`


## Functions

### `summary(args: argparse.Namespace, ctx: ActionContext, record: ActionRecord) -> dict[str, Any]`

### `register(groups: Any) -> None`

## Internal functions

### `_firestore_client() -> Any`
