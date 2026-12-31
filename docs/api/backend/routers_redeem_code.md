# `routers.redeem_code`

<small>`routers/redeem_code.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/redeem_code.py)</small>

Promotion code redemption onto an existing subscription (see utils.promotion_redemption).

## class `RedeemCodeRequest(BaseModel)`

- **`code`** = `str`

## class `RedeemCodeResponse(BaseModel)`

- **`status`** = `str`
- **`percent_off`** = `Optional[float]`
- **`amount_off`** = `Optional[int]`
- **`currency`** = `Optional[str]`
- **`applies_at`** = `Optional[int]`

## Functions

### `redeem_code_endpoint(request: RedeemCodeRequest, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'payments:redeem_code')))`

`@router.post('/v1/payments/redeem-code', response_model=RedeemCodeResponse)`
