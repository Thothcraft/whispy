# `utils.yearly_switch`

<small>`utils/yearly_switch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/yearly_switch.py)</small>

Omi Pro monthly to Omi Pro yearly, at the existing yearly price.

Offered to monthly payers in Plans & Billing and on Home. The switch applies now: Stripe credits
the unused part of the current month against the first yearly invoice, charges it today, and the
yearly period starts today. POST /v1/payments/upgrade-subscription applies it (``switch_now``)
with ``payment_behavior='error_if_incomplete'``, so a declined charge changes nothing and the
reader stays on monthly (#23301).

Only an active, renewing, undiscounted USD monthly subscription on Omi Pro's configured monthly
price qualifies: no trial (#23298), no past_due, no scheduled cancellation or plan change, no
discount (a coupon would carry onto the yearly invoice). No new prices, coupons or discounts.

The charge is the one the reader saw: the switch re-runs the preview at the same proration date
and refuses unless the amount matches, and it carries an idempotency key bound to that preview.

**`SWITCH_PLAN_IDS`** = `frozenset({'unlimited_v2'})`

**`SWITCH_CURRENCIES`** = `frozenset({'usd'})`

**`FIRST_PERIOD_SECONDS`** = `7 * 86400`

**`PRORATION_DATE_MAX_AGE_SECONDS`** = `3600`


## class `YearlySwitch`

Decorators: `dataclass(frozen=True)`

- **`eligible`** = `bool`
- **`reason`** = `str`
- **`plan_id`** = `Optional[str]`
- **`price_id`** = `Optional[str]`
- **`currency`** = `Optional[str]`
- **`monthly_amount`** = `Optional[int]`
- **`yearly_amount`** = `Optional[int]`
- **`savings_amount`** = `Optional[int]`
- **`first_billing_period`** = `Optional[bool]`
- **`amount_due_today`** = `Optional[int]`
- **`renews_at`** = `Optional[int]`
- **`proration_date`** = `Optional[int]`

## class `_Refused(Exception)` *(internal)*

A preview that shows the switch must not run (``reason`` is the refusal).

### `__init__(self, reason: str)`

## Functions

### `refusal(sub: Any, now: Optional[int] = None) -> Optional[str]`

Why this subscription cannot switch to yearly now; None when it can.

### `evaluate(sub: Any, yearly_price: Any, now: Optional[int] = None) -> YearlySwitch`

Pure eligibility and savings over a retrieved subscription and the plan's yearly price.

### `switch_refusal(sub: Any, target_price_id: str, now: Optional[int] = None) -> Optional[str]`

The plan-change endpoint's guard for ``switch_now``: the same rules the offer uses.

### `request_refusal(sub: Any, target_price_id: str, promotion_code: Optional[str] = None, proration_date: Optional[int] = None, expected_amount_due: Optional[int] = None, now: Optional[int] = None) -> Optional[str]`

Why POST upgrade-subscription with ``switch_now`` must refuse, before any Stripe write.

### `charge_refusal(sub: Any, target_price_id: str, proration_date: Optional[int], expected_amount_due: Optional[int]) -> Optional[str]`

Re-runs the preview at the reader's proration date; refuses unless it charges what they saw.

### `upgrade_refusal(sub: Any, request: Any) -> Optional[str]`

POST upgrade-subscription ``switch_now`` guard: the offer's rules, then the re-run preview.

### `idempotency_key(subscription_id: str, proration_date: Optional[int]) -> str`

One charge per preview: a retried or doubled request replays Stripe's first result.

### `charge_params(subscription_id: str, proration_date: Optional[int]) -> dict[str, Any]`

Subscription.modify arguments that pin the switch to the preview upgrade_refusal accepted.

### `proration_date_refusal(sub: Any, proration_date: Optional[int], now: Optional[int] = None) -> Optional[str]`

A preview's proration date is honored only inside the current period and for an hour.

### `preview_invoice(sub: Any, price_id: str, proration_date: int) -> tuple[int, int, str]`

Stripe's own invoice for the switch at ``proration_date``: (amount due, renewal, currency).

The same items and proration behavior as the switch itself, so the amount is the charge.

### `get_offer(subscription_id: Optional[str], preview: bool = False, now: Optional[int] = None) -> YearlySwitch`

Never raises: a Stripe failure hides the offer instead of breaking Plans & Billing or Home.

## Internal functions

### `_ineligible(reason: str) -> YearlySwitch`

### `_get(obj: Any, key: str, default: Any = None) -> Any`

### `_plan_definitions() -> list[dict]`

### `_monthly_target(price_id: Optional[str]) -> Optional[tuple[str, str]]`

(plan_id, yearly price id) when price_id is a switchable plan's configured monthly price.

### `_target(sub: Any) -> tuple[str, str]`

(plan_id, yearly price id) of a subscription that passed refusal().

### `_preview(sub: Any, offer: YearlySwitch, now: int) -> YearlySwitch`
