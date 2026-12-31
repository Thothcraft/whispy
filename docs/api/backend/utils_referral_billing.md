# `utils.referral_billing`

<small>`utils/referral_billing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/referral_billing.py)</small>

Read-only billing fence for promotional claims. No provider IO inside a transaction.

## class `BillingAuthorityUnavailable(RuntimeError)`

## Functions

### `billing_identity(user: Mapping[str, Any]) -> dict[str, Any]`

### `billing_allows_claim(uid: str, user: Mapping[str, Any], now: datetime) -> bool`
