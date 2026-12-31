# `server.plans`

<small>`server/plans.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/plans.py)</small>

omi-style plan catalog, allocations and usage ledger for Thothcraft.

Mirrors omi's ``backend/config/plan_catalog.json`` model (D-09):

* ``basic`` (display "Free"): transcription 18 000 s/month, chat 30
  questions/month (hard cap).
* ``pro`` (display "Thothcraft Pro"): unlimited transcription, chat 1 000
  questions/month (hard cap). The only plan sold; monthly + annual Stripe
  prices from ``STRIPE_PRICE_ID_PRO_MONTHLY`` / ``STRIPE_PRICE_ID_PRO_ANNUAL``.
* ``home`` / ``research``: deprecated, existing subscribers only, treated as
  Pro-equivalent allocations (grandfathered).

Processing happens on Room1; Brain only stores **counters** reported by
the user's devices (``usage_counter``), never content. Caps reset at the
start of each UTC month.

**`METRICS`** = `('transcription_seconds', 'chat_questions', 'words_transcribed', 'memories_created')`


## Functions

### `plan_type(user: Any) -> str`

Catalog id for a user's stored plan (``free`` → ``basic``).

### `current_period(now: Optional[datetime] = None) -> str`

### `period_reset_at(now: Optional[datetime] = None) -> int`

### `price_ids(plan_id: str) -> List[Dict[str, str]]`

### `plan_for_price(price_id: Optional[str]) -> Optional[str]`

### `sellable_price_ids() -> set`

### `available_plans(user: Any) -> List[Dict[str, Any]]`

omi audience rule: sell Pro; show a retired plan only to its subscriber.

Entries satisfy both wire models: GeneratedSubscriptionPlan (id, title)
and GeneratedPaymentPricingOption (id, title, interval, price_string,
unit_amount — all required). When no Stripe price is configured the
option stays listed but ``is_active: False`` so the client shows the
catalog without offering a dead checkout.

### `usage(db: Session, user_id: int, period: Optional[str] = None) -> Dict[str, float]`

### `allocations(db: Session, user: Any, period: Optional[str] = None) -> Dict[str, Dict[str, Any]]`

### `add_usage(db: Session, user_id: int, deltas: Dict[str, float], period: Optional[str] = None) -> None`

Increment counters (caller commits).

### `record_report(db: Session, user_id: int, device_uuid: str, period: str, seq: int, deltas: Dict[str, float]) -> bool`

Apply a device usage report once. Returns False for a duplicate.

### `entitlement_snapshot(db: Session, user: Any) -> Dict[str, Any]`

What Room1 caches to enforce caps offline.
