# `utils.billing_currency`

<small>`utils/billing_currency.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/billing_currency.py)</small>

Same-currency offers for managing an existing personal subscription.

The retained recognition ledger is not a purchase catalog. Only explicit
management bindings in the plan catalog may supplement the configured prices;
new Checkout cannot use these management targets. Stripe owns amounts.

## class `BillingCurrencyUnavailable(ValueError)`

## Functions

### `subscription_currency(subscription: dict) -> str`

### `management_binding(price_id: str) -> tuple[PlanType, str, str] | None`

### `price_for_currency(price: stripe.Price, currency: str | None) -> stripe.Price`

Resolve an explicit currency variant; never convert or invent an amount.
