# `utils.conversations.paid_lock_recovery`

<small>`utils/conversations/paid_lock_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/paid_lock_recovery.py)</small>

Restore historical paid access without processing, billing or account sweeps.

**`_AVAILABLE`** = `{'plan_within_allowance', 'plan_unlimited', 'usage_budget_available'}`

**`_UNKNOWN`** = `{'allowance_unavailable', 'usage_invalid'}`


## class `RecoveryUnavailable(RuntimeError)`

A dependency failure must offer retry rather than another purchase.

## class `PaidLockRecovery`

One request's fresh authority, shared by candidate selection and page writes.

Selection may admit eligible locked matches without mutating the scan. Only
``heal`` persists the selected response page, never skipped pages or lookahead.

### `__init__(self, uid: str)`

### `can_recover(self, row: dict[str, Any]) -> bool`

### `heal(self, rows: list[dict[str, Any]]) -> None`

## Functions

### `eligible(uid: str) -> bool`

### `heal_conversations(uid: str, rows: list[dict[str, Any]]) -> None`
