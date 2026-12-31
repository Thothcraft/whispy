# `utils.observability.renewal_observations`

<small>`utils/observability/renewal_observations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/renewal_observations.py)</small>

Minimal provider billing observations; no entitlement or notification effects.

Immutable attempt/outcome facts avoid last-arrival-wins status regressions.
Only verified webhook payload fields are used: no Stripe reads or user lookups.

**`COLLECTION`** = `'billing_renewal_observations'`

**`RETENTION_DAYS`** = `90`

**`INVOICE_OUTCOMES`** = `{'invoice.finalized': 'finalized', 'invoice.payment_failed': 'failed', 'invoice.paid': 'paid', 'invoice.payment_succeede`

**`STATUSES`** = `{'draft', 'open', 'paid', 'void', 'uncollectible', 'active', 'trialing', 'past_due', 'unpaid', 'canceled'}`


## Functions

### `enabled() -> bool`

### `project_event(event: Mapping, *, now: datetime | None = None)`

Return (semantic key, allowlisted fields), or None; never retain payloads.

### `persist_observation(observation, *, client = None)`

### `async observe_verified_event(event: Mapping) -> None`

Best effort after signature validation; failures cannot change webhook result.

## Internal functions

### `_reference(value)`

### `_hash(value)`

### `_period(value)`

### `_dimensions(items, *, truncated = False) -> dict[str, str]`

### `_record_outcome(outcome: str) -> None`
