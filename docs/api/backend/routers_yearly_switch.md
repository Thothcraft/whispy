# `routers.yearly_switch`

<small>`routers/yearly_switch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/yearly_switch.py)</small>

Monthly to yearly switch offer (see utils.yearly_switch). The switch itself is
POST /v1/payments/upgrade-subscription with ``switch_now``.

## class `YearlySwitchResponse(BaseModel)`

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

## Functions

### `get_yearly_switch_endpoint(preview: bool = Query(False, description="Include Stripe's invoice preview: the charge today and the renewal date."), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/payments/yearly-switch', response_model=YearlySwitchResponse)`

Whether this monthly payer can switch to yearly now, and (with preview) exactly what it costs.
