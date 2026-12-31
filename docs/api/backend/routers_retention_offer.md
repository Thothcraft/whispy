# `routers.retention_offer`

<small>`routers/retention_offer.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/retention_offer.py)</small>

Cancel-flow stay offer endpoints (see utils.retention_offer).

## class `RetentionOfferResponse(BaseModel)`

- **`eligible`** = `bool`
- **`percent_off`** = `int`
- **`duration_months`** = `int`
- **`regular_amount`** = `Optional[int]`
- **`discounted_amount`** = `Optional[int]`
- **`currency`** = `Optional[str]`

## Functions

### `get_retention_offer_endpoint(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/payments/retention-offer', response_model=RetentionOfferResponse)`

The stay offer shown on the last cancel step; ineligible readers get eligible=false.

### `accept_retention_offer_endpoint(uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/payments/retention-offer', response_model=RetentionOfferResponse)`

Apply the stay offer and keep the subscription renewing.

## Internal functions

### `_response(offer: retention_offer.RetentionOffer) -> RetentionOfferResponse`
