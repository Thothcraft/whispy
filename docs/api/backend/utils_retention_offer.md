# `utils.retention_offer`

<small>`utils/retention_offer.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retention_offer.py)</small>

Cancel-flow retention offer: 50% off the next 3 monthly invoices, once per Stripe customer.

Offered on the last step of the in-app cancel flow. Accepting applies the coupon to the
live subscription and clears any scheduled cancellation, so the reader stays subscribed.

**`COUPON_ID`** = `'omi-retention-50off-3mo'`

**`PERCENT_OFF`** = `50`

**`DURATION_MONTHS`** = `3`

**`USED_METADATA_KEY`** = `'omi_retention_offer_subscription'`

**`APPLIED_METADATA_KEY`** = `'omi_retention_offer_applied'`

**`LOCK_TTL_SECONDS`** = `120`

**`_ELIGIBLE_STATUSES`** = `frozenset({'active', 'past_due'})`

**`_RELEASE_IF_OWNER`** = `"if redis.call('get', KEYS[1]) == ARGV[1] then return redis.call('del', KEYS[1]) else return 0 end"`

**`_RENEW_IF_OWNER`** = `"if redis.call('get', KEYS[1]) == ARGV[1] then return redis.call('expire', KEYS[1], ARGV[2]) else return 0 end"`


## class `RetentionOffer`

Decorators: `dataclass(frozen=True)`

- **`eligible`** = `bool`
- **`reason`** = `str`
- **`percent_off`** = `int`
- **`duration_months`** = `int`
- **`regular_amount`** = `Optional[int]`
- **`discounted_amount`** = `Optional[int]`
- **`currency`** = `Optional[str]`

## Functions

### `evaluate(sub: Any, customer: Any) -> RetentionOffer`

Pure eligibility check over a retrieved Stripe subscription (with price) and its customer.

### `get_offer(subscription_id: Optional[str]) -> RetentionOffer`

Never raises: a Stripe failure hides the offer instead of breaking the cancel flow.

### `accept(subscription_id: str) -> RetentionOffer`

Claim the offer for this customer, then discount the subscription and keep it renewing.

One redemption per Stripe customer, ever:
- a per-customer lease serializes workers in the normal case;
- the claim (customer metadata naming this subscription) uses a per-customer Stripe
  idempotency key, so even a worker that outlived its lease cannot claim for a second
  subscription (Stripe rejects the same key with different parameters);
- the discount write uses a fixed per-subscription idempotency key, so a worker that
  resumes after its lease replays the earlier result instead of writing again (and cannot
  undo a cancellation made since); it also stamps the subscription as applied, so the
  offer never returns after the 3 discounted months end.
A retry after any partial failure finishes the same redemption. Raises ValueError(reason).

## Internal functions

### `_ineligible(reason: str) -> RetentionOffer`

### `_get(obj: Any, key: str, default: Any = None) -> Any`

### `_has_retention_coupon(sub: Any) -> bool`

Whether our stay coupon is already on the subscription (needs ``discounts`` expanded).

### `_has_discount(sub: Any) -> bool`

### `_retrieve(subscription_id: str)`

### `_ensure_coupon() -> None`

### `_hold_lock(customer_id: str, token: str) -> None`

Renews the lease right before a Stripe write; a worker that lost it stops without writing.

### `_acquire_lock(customer_id: str) -> Optional[str]`

Per-customer lease; returns the owner token, or None when another worker holds it.

### `_release_lock(customer_id: str, token: str) -> None`

Deletes the lease only if this worker still owns it.

### `_apply(subscription_id: str) -> None`

Discount the subscription and keep it renewing, at most once per subscription.

The key is fixed per subscription, so a worker that resumes after its lease expired sends
the same key and parameters as the request that already redeemed: Stripe replays that
result instead of executing again, and a cancellation made since then stays intact. A
failure is never retried blind: the subscription is re-read, and a discount that landed
counts as success. A cached failure leaves nothing applied; the reader can retry later.

### `_claim(customer_id: str, subscription_id: str) -> None`

Record this subscription as the customer's one redemption.

The per-customer idempotency key blocks a stale worker from claiming for a second
subscription. Stripe also caches a 5xx under that key for 24h, so a failure is never retried
blind: the customer is re-read and the saved claim decides.
