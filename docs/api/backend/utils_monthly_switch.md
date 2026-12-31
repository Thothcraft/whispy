# `utils.monthly_switch`

<small>`utils/monthly_switch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/monthly_switch.py)</small>

A declined yearly renewal can move to the same plan's monthly price instead.

The declined-renewal Home row (utils/billing_recovery.py) offers it as ``payment_issue.monthly_switch``
next to Update. POST /v1/payments/payment-issue/monthly-switch applies it:

1. Charge the plan's configured monthly price now (``billing_cycle_anchor='now'``,
   ``proration_behavior='none'``: the unpaid yearly period earns no credit) with
   ``payment_behavior='error_if_incomplete'``, so a declined card changes nothing and the reader
   stays past_due on yearly with the same open invoice.
   Before that charge, the unpaid yearly invoice's automatic collection is paused
   (``auto_advance=False``) so a Stripe retry cannot collect it while the switch runs or while a
   failed void is retried. Any failure that did not switch restores it, so dunning and Update work
   exactly as before.
2. Only after that charge succeeds, void the unpaid yearly invoice. The invoice id rides the
   subscription's metadata; a void that fails here is retried by the ``invoice.paid`` webhook and
   by a repeated request. A yearly invoice found paid after the switch means the reader paid both:
   it is logged and reported for a refund, never refunded automatically.

Only a past_due, undiscounted USD subscription on the configured yearly price of a consumer plan
qualifies, with an open renewal invoice. The price is the plan's catalog monthly price as Stripe
returns it, and the charge must equal what the reader saw. No new prices, coupons or discounts.
PAYMENT_ISSUE_MONTHLY_SWITCH_ENABLED=false turns the offer and the switch off.

**`SWITCH_PLAN_IDS`** = `frozenset({'unlimited', 'unlimited_v2', 'plus'})`

**`SWITCH_CURRENCIES`** = `frozenset({'usd'})`

**`SUPERSEDED_INVOICE_KEY`** = `'omi_monthly_switch_from_invoice'`


## class `Refused(Exception)`

The switch must not run (``reason`` names the rule).

### `__init__(self, reason: str)`

## class `Incomplete(Exception)`

Stripe accepted the change but did not leave an active subscription.

## class `Target`

Decorators: `dataclass(frozen=True)`

- **`plan_id`** = `str`
- **`price_id`** = `str`

## Functions

### `target_for(yearly_price_id: Optional[str]) -> Optional[Target]`

The plan's monthly price when ``yearly_price_id`` is a switchable plan's configured yearly price.

### `refusal(sub: Any, invoice: Any, now: Optional[int] = None) -> Optional[str]`

Why this declined yearly renewal cannot move to monthly; None when it can.

### `monthly_amount(price: Any, target: Target) -> Optional[int]`

The monthly price's amount in minor units when it is a plain monthly USD price, else None.

### `offer(sub: Any, invoice: Any, now: Optional[int] = None) -> Optional[PaymentIssueMonthlySwitch]`

The row's offer for a payable declined renewal. Never raises: no offer is the safe answer.

### `preview_amount(sub: Any, price_id: str) -> int`

Stripe's own amount due for the switch: the same items, anchor and proration as the charge.

### `already_switched(sub: Any, uid: str) -> bool`

This subscription was moved to monthly by an earlier request (a replay must not charge again).

### `void_superseded(sub: Any) -> bool`

Void the unpaid yearly invoice this subscription's switch replaced. True once it is not collectible.

Idempotent: a voided or uncollectible invoice is left alone; a paid one is reported for a refund.
Raises on a Stripe failure so a webhook retry can try again.

### `switch(uid: str, subscription_id: str, price_id: str, expected_amount: int, attempt: str) -> dict`

Move a declined yearly renewal to monthly. Returns the updated Stripe subscription.

Raises Refused (nothing changed), stripe.CardError (declined, nothing changed), Incomplete,
or another Stripe error (unknown: a repeated request replays or refuses, it never charges twice).
The yearly invoice's automatic collection is paused for the charge and restored unless it switched.

## Internal functions

### `_get(obj: Any, key: str, default: Any = None) -> Any`

### `_item(sub: Any) -> Any`

### `_price_id(sub: Any) -> Optional[str]`

### `_plan_definitions() -> list[dict]`

### `_is_target_monthly(price_id: Optional[str]) -> bool`

### `_discounted(obj: Any) -> bool`

### `_set_collection(invoice_id: str, paused: bool) -> None`

### `_restore_collection(invoice_id: str) -> None`

Resume Stripe's automatic collection of the yearly invoice after a switch that did not happen.

### `_switch_landed(subscription_id: str, invoice_id: str) -> bool`

After an unclear failure: did Stripe apply the switch? An unreadable answer counts as no.
