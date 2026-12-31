# `routers.monthly_switch`

<small>`routers/monthly_switch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/monthly_switch.py)</small>

A declined yearly renewal moves to the same plan's monthly price (see utils.monthly_switch).

The offer rides GET /v1/users/me/subscription as ``payment_issue.monthly_switch``.

**`UNAVAILABLE`** = `'Switching to monthly is not available for this subscription.'`

**`LOCK_TTL_SECONDS`** = `120`


## class `MonthlySwitchRequest(BaseModel)`

- **`price_id`** = `str`
- **`expected_amount`** = `int`

## Functions

### `try_acquire_lock(uid: str, token: str) -> bool`

One switch per user at a time: two taps never charge twice. Redis errors propagate (no lock, no charge).

### `release_lock(uid: str, token: str) -> None`

### `payment_issue_monthly_switch_endpoint(request: MonthlySwitchRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/payments/payment-issue/monthly-switch', response_model=PaymentStatusMessageResponse)` `@fresh_reader`

Move a declined yearly renewal to the same plan's monthly price (utils/monthly_switch.py).

Charges the monthly price now, then voids the unpaid yearly invoice. 402: declined, nothing
changed. 409: not offered for this subscription, or a switch is already running. 503: billing
unreachable; a repeat replays the finished switch or refuses, it never charges twice.

## Internal functions

### `_lock_key(uid: str) -> str`

### `_store(uid: str, price_id: str, previous, updated: dict) -> None`

Store the switched plan now and restore paid access, as the upgrade path does; the webhook converges later.
