# `utils.observability.billing_webhook`

<small>`utils/observability/billing_webhook.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/billing_webhook.py)</small>

Post-response, owner-confirmed Stripe billing projection. No entitlement writes.

## Functions

### `async schedule_billing_webhook_events(background_tasks, **projection)`

### `emit_billing_webhook_events(**kwargs) -> None`

Fail open even when payload normalization or either capture fails.
