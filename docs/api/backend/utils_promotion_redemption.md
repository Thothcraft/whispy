# `utils.promotion_redemption`

<small>`utils/promotion_redemption.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/promotion_redemption.py)</small>

Redeem a promotion code onto the caller's existing subscription.

Stripe checks a promotion code's minimum amount against what is due today, which is
zero during a free trial, so a code with a minimum can never be entered at a trial
checkout. Stripe also refuses such codes on subscription updates. Omi checks the
code's restrictions against the plan price itself and attaches the code's coupon to
the subscription, so the discount lands on the first invoice after the trial.

**`REDEEMABLE_STATUSES`** = `('trialing', 'active')`


## class `RedemptionError(Exception)`

### `__init__(self, status_code: int, detail: str)`

## Functions

### `redeem_promotion_code(uid: str, code: str) -> dict`

## Internal functions

### `_invalid() -> RedemptionError`

### `_find_promotion_code(code: str) -> dict`

### `_coupon_id(promo: dict) -> str`

### `_check_eligible(promo: dict, coupon: dict, subscription: dict) -> None`

### `_undo_claim(promotion_code_id: str) -> None`
