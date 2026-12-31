# `utils.stripe_webhook_ledger`

<small>`utils/stripe_webhook_ledger.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stripe_webhook_ledger.py)</small>

Default-off durable duplicate suppression around verified Stripe events.

**`LEDGER_RPC_WAIT_SECONDS`** = `2.0`

**`PROTECTED_EVENTS`** = `frozenset({'customer.subscription.created', 'customer.subscription.updated', 'customer.subscription.deleted', 'checkout.`


## class `RetryableBillingSkip(dict)`

HTTP success whose unresolved entitlement must remain replayable.

## Functions

### `async dispatch_with_ledger(event: dict, handler: Callable[[], Awaitable[dict]], run_db: Callable) -> dict`

## Internal functions

### `async _ledger_call(run_db: Callable, function: Callable, *args, **kwargs)`
