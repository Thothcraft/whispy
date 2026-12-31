# `utils.billing_flags`

<small>`utils/billing_flags.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/billing_flags.py)</small>

Operational gates for billing ingestion and payment recovery.

## Functions

### `webhook_ledger_enabled() -> bool`

### `payment_recovery_notification_enabled() -> bool`

On unless set off; gates only the failed-renewal push scheduler.

### `payment_issue_monthly_switch_enabled() -> bool`

On unless set off; off hides payment_issue.monthly_switch and refuses the switch endpoint.
