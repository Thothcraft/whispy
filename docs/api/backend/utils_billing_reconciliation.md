# `utils.billing_reconciliation`

<small>`utils/billing_reconciliation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/billing_reconciliation.py)</small>

Read-only subscription drift classification; no provider/storage dependencies.

**`DRIFT_CATEGORIES`** = `('paid_in_stripe_basic_in_firestore', 'trial_in_stripe_basic_in_firestore', 'paid_in_firestore_no_stripe_entitlement', '`


## class `DriftReport`

Decorators: `dataclass(frozen=True)`

- **`counts`** = `dict[str, int]`
- **`compared_users`** = `int`
- **`stripe_subscriptions`** = `int`

## Functions

### `reconcile(subscriptions: list[dict], users: list[dict], price_plans: Mapping[str, str], *, as_of: int) -> DriftReport`

Compare complete snapshots; keep ambiguous matches visible, never repair.

active and trialing are entitlements, but trials are reported separately
from paid-plan drift. An active Stripe status is not proof of collected cash.
No amount/currency arithmetic is used. Caller must certify complete input.

## Internal functions

### `_price_id(sub: Mapping[str, Any]) -> str | None`
