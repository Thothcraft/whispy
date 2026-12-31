# `utils.screen_vector_entitlements`

<small>`utils/screen_vector_entitlements.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/screen_vector_entitlements.py)</small>

Read-only screen-vector authority shared by API signal, proxy and persistence.

With mixed ladder configuration, Stripe-backed records require billed identity
even when their stored price is a known legacy price. Legacy-only configuration
hot paths and non-Stripe records retain catalog grandfathering without a provider read. Async
callers sequence DB and Stripe executors; synchronous HTTP handlers may call
refresh_subscription directly. No executor waits or account writes occur here.

**`SUCCESS_TTL_SECONDS`** = `60`

**`FAILURE_TTL_SECONDS`** = `5`

**`MAX_CACHE_ENTRIES`** = `2048`


## class `ScreenVectorAuthorityUnavailable(RuntimeError)`

The billed identity is unknown; neither a grant nor an upsell is justified.

## Functions

### `read_stripe_subscription(subscription_id: str) -> dict[str, Any]`

### `read_subscription(uid: str) -> Any`

### `clear(uid: str) -> None`

### `refresh_subscription(uid: str, subscription: Any, *, force_refresh: bool = False) -> Any`

Copy only billed price identity, preserving real plan/period and input ownership.

### `resolve_subscription(uid: str, subscription: Any, *, already_fresh: bool = False) -> dict[str, Any]`

### `async resolve_for_uid(uid: str) -> dict[str, Any]`

## Internal functions

### `_stripe_client(api_key: str) -> stripe.StripeClient`

`@lru_cache(maxsize=2)`

### `_stripe_api_key() -> str | None`

### `_field(subscription: Any, name: str, default: Any = None) -> Any`

### `_cached_price(key: CacheKey) -> tuple[bool, str | None]`

### `_store_price(key: CacheKey, price: str | None) -> None`

### `_billed_price(uid: str, subscription: Any, *, force_refresh: bool) -> str`
