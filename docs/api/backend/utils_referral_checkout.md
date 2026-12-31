# `utils.referral_checkout`

<small>`utils/referral_checkout.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/referral_checkout.py)</small>

Fail-closed trusted checkout bridge and Shopify raw-body verification.

The bridge must verify Firebase UID -> Shopify customer ownership server-side,
apply an approved hardware-only 10% discount, and return a signed receipt. Merely
putting a UID/referral token in cart attributes is never an ownership proof.

## class `CheckoutError(ValueError)`

## class `CheckoutSettings`

Decorators: `dataclass(frozen=True)`

- **`endpoint`** = `str`
- **`bridge_secret`** = `str`
- **`webhook_secret`** = `str`
- **`shop`** = `str`
- **`discount_code`** = `str`
- **`variant_ids`** = `tuple[str, ...]`
- **`currency`** = `str`
- **`discount_reviewed`** = `bool`

### `ready(self)`

`@property`

## class `TrustedCheckoutAdapter`

### `__init__(self, settings: CheckoutSettings | None = None)`

### `ready(self)`

`@property`

### `create(self, attribution: dict, policy: CampaignPolicy) -> dict`

## Functions

### `signature(body: bytes, secret: str) -> str`

### `checkout_settings() -> CheckoutSettings`

### `validate_checkout_receipt(data: dict, attribution: dict, settings: CheckoutSettings, policy: CampaignPolicy) -> dict`

### `verified_shopify_event(raw: bytes, headers, settings: CheckoutSettings, policy: CampaignPolicy) -> dict`

## Internal functions

### `_usd_amount(value) -> Decimal`

### `_retained_hardware_value(payload, line, application_index, discount, settings)`
