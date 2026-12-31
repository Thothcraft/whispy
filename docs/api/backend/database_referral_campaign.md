# `database.referral_campaign`

<small>`database/referral_campaign.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/referral_campaign.py)</small>

Customer-plane referral authority. Every transition is a Firestore transaction.

No checkout redirect, share, client purchase assertion, or analytics event reaches
qualification. Only the verified Shopify adapter calls settle_order.

## class `CampaignError(ValueError)`

## Functions

### `key(*parts: str) -> str`

### `read_campaign(uid: str, *, client = None, policy = None, preview: bool = False) -> dict`

### `attribute(uid: str, referrer_uid: str, *, client = None, policy = None, now = None) -> dict`

### `bind_checkout(uid: str, receipt: dict, *, client = None, policy = None, now = None) -> dict`

Persist a receipt from the trusted checkout provider, never from a request body.

### `settle_order(evidence: dict, *, client = None, policy = None, now = None) -> dict`

Atomic business dedupe, refund tombstone, distinct buyer and five-slot cap.

Evidence is produced only after raw-body Shopify HMAC and merchant checks.
Refunds release unclaimed slots; already claimed access is not clawed back
(an Omi choice). Claimed months are lifetime capped even after reversals.

### `claim_months(uid: str, *, client = None, policy = None, now = None) -> tuple[dict, str | None]`

### `write_commercial_subscription(uid: str, subscription: dict, *, client = None, policy = None, now = None)`

Serialize billing installation with claims and preserve paid-overlap promo time.

## Internal functions

### `_ref(client: Any, collection: str, policy: CampaignPolicy, *parts: str) -> Any`

### `_client(injected: Any | None = None) -> Any`

### `_data(ref, transaction = None)`

### `_require_enabled(policy, now)`

### `_read_policy(client, transaction, policy)`

### `_write_policy(transaction, pinned, policy)`

### `_user(client, transaction, uid)`
