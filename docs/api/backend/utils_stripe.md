# `utils.stripe`

<small>`utils/stripe.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stripe.py)</small>

**`CHECKOUT_LOCALE`** = `'en-GB'`

**`PROMOTION_ISSUANCE_METADATA_KEYS`** = `('attribution_schema', 'attribution_source', 'shopify_shop', 'shopify_order_id', 'bundle_order_line_item_id', 'bundle_re`

**`PROMOTION_ATTRIBUTION_METADATA_KEYS`** = `PROMOTION_ISSUANCE_METADATA_KEYS + ('bundle_promotion_code_id',)`

**`_REQUIRED_ISSUANCE_METADATA_KEYS`** = `tuple((key for key in PROMOTION_ISSUANCE_METADATA_KEYS if key != 'bundle_order_line_item_id'))`

**`_PROMOTION_ID`** = `re.compile('^promo_[A-Za-z0-9_-]{1,246}$')`

**`_SHOPIFY_SHOP`** = `re.compile('^[A-Za-z0-9][A-Za-z0-9.-]{0,254}$')`

**`_SHOPIFY_ORDER_ID`** = `re.compile('^(?:[0-9]{1,32}|gid://shopify/Order/[0-9]{1,32})$')`

**`_SHOPIFY_LINE_ITEM_ID`** = `re.compile('^(?:[0-9]{1,32}|gid://shopify/LineItem/[0-9]{1,32})$')`

**`TERMINAL_SUBSCRIPTION_STATUSES`** = `frozenset({'canceled', 'incomplete_expired'})`


## Functions

### `create_product(name: str, description: str, image: str)`

Create a new product in Stripe.

### `create_app_monthly_recurring_price(product_id: str, amount_in_cents: int, currency: str = 'usd')`

Create a price for the given product.

### `promotion_code_attribution(promotion_code: Any) -> Dict[str, str]`

Validate optional, issuer-written Shopify provenance from a resolved PromotionCode.

No client fields, shared-coupon inference, or partially valid attribution are accepted. Invalid
or conflicting issuance metadata deliberately produces no attribution and never blocks billing.

### `checkout_promotion_code_ids(session: Any) -> list[str]`

Extract only Stripe server-provided PromotionCode IDs from a completed Session.

### `subscription_promotion_code_ids(subscription: Any) -> list[str]`

Extract PromotionCode references from expanded Subscription discounts only.

### `merge_promotion_attribution(metadata: Optional[Mapping[str, Any]], attribution: Optional[Mapping[str, str]]) -> Dict[str, Any]`

Merge deterministic provenance without ever replacing a conflicting historical order.

### `create_subscription_checkout_session(uid: str, price_id: str, idempotency_key: Optional[str] = None, customer_id: Optional[str] = None, promotion_code_id: Optional[str] = None, trial_period_days: Optional[int] = None, promotion_attribution: Optional[Mapping[str, str]] = None)`

Create a Stripe Checkout session for a subscription.

`trial_period_days` starts the subscription with a free trial; Checkout still collects the
card, and Stripe charges the first period when the trial ends unless the subscriber cancels.

### `cancel_subscription(subscription_id: str)`

Cancel a Stripe subscription at the end of the current period.

### `cancel_subscription_for_account_deletion(subscription_id: str) -> None`

Cancel now for erasure; absent/terminal subscriptions already satisfy it.

Unlike period-end cancellation, transport/rate-limit/server errors propagate
so the deletion task can retry without mistaking an outage for success.

### `is_subscription_terminal(subscription_id: str) -> bool`

Whether Stripe currently reports the subscription in a terminal, non-billing state.

Fails closed: an unreadable subscription or any non-terminal status returns False, so a
caller never mistakes a transport error for a subscription that is already canceled. A
subscription that does not exist at all (Stripe ``resource_missing``) is terminal: nothing
can bill through an id Stripe does not know.

### `find_billable_app_subscription_ids(uid: str) -> list[str]`

### `find_app_subscription_by_customer_id(customer_id: str, app_id: str, uid: str, status_filter: str = 'all') -> Optional[Dict[str, Any]]`

Find app subscription using customer ID (fast path).

### `find_app_subscription_by_metadata(app_id: str, uid: str, status_filter: str = 'all') -> Optional[Dict[str, Any]]`

Find app subscription by searching metadata (slow path).

### `modify_subscription(subscription_id: str, **kwargs: Any) -> Any`

Modify a Stripe subscription with given parameters.

### `create_app_payment_link(price_id: str, app_id: str, stripe_acc_id: str)`

Create a payment link for the specified price.

### `parse_event(payload: Any, sig_header: Any) -> Any`

Parse the Stripe event.

### `parse_connect_event(payload: Any, sig_header: Any) -> Any`

Parse the Stripe Connect event.

### `create_connect_account(uid: str, country: str)`

### `refresh_connect_account_link(account_id: str)`

### `is_onboarding_complete(account_id: str)`

### `get_supported_countries()`

## Internal functions

### `_object_dict(value: Any) -> Mapping[str, Any]`

### `_validated_issuance_metadata(metadata: Any, *, strict_optional_line: bool = False) -> Optional[Dict[str, str]]`

Return the complete issuer contract, or None for missing/invalid metadata.
