# `utils.other.account_gate_http`

<small>`utils/other/account_gate_http.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/account_gate_http.py)</small>

HTTP mapping for the per-account destructive-operation gate.

User-facing delete routes must not let ``DestructiveOperationInProgress``
escape as a 500. The gate stays exclusive; callers retry after a short wait.

**`ACCOUNT_GATE_BUSY_DETAIL`** = `'account_gate_busy'`

**`ACCOUNT_GATE_BUSY_RETRY_AFTER_SECONDS`** = `2`


## Functions

### `account_gate_busy_http_exception() -> HTTPException`

409 Conflict so clients back off instead of treating contention as a fault.
