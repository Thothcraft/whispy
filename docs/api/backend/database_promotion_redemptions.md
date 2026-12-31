# `database.promotion_redemptions`

<small>`database/promotion_redemptions.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/promotion_redemptions.py)</small>

Promotion codes redeemed by Omi onto an existing subscription.

Stripe counts a redemption only when a code goes through its own checkout or API
validation. A code Omi applies as a coupon is not counted there, so one row per
promotion code id here is what keeps that code single-use.

**`COLLECTION`** = `'promotion_code_redemptions'`


## Functions

### `claim(promotion_code_id: str, *, uid: str, subscription_id: str, coupon_id: str, attribution: Optional[Mapping[str, str]] = None, firestore_client: Optional[Any] = None) -> bool`

### `release(promotion_code_id: str, *, firestore_client: Optional[Any] = None) -> None`
