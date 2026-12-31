# `database.stripe_event_ledger`

<small>`database/stripe_event_ledger.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/stripe_event_ledger.py)</small>

Durable delivery receipts and leases using the existing Firestore transaction pattern.

No client is constructed at import. Completion means the legacy handler returned,
not that every ancillary effect succeeded. Only explicitly safe event types are
eligible for suppression; handlers with swallowed persistence errors stay out.

**`RETENTION_DAYS`** = `90`

**`LEASE_SECONDS`** = `300`

**`EVENT_COLLECTION`** = `'stripe_webhook_events'`

**`ORDER_COLLECTION`** = `'stripe_webhook_subscription_order'`


## class `Claim`

Decorators: `dataclass(frozen=True)`

- **`outcome`** = `str`
- **`token`** = `str`
- **`out_of_order`** = `bool`

## Functions

### `claim_event(event: dict[str, Any], token: str, *, now: datetime | None = None, client = None) -> Claim`

### `finish_event(event: dict[str, Any], token: str, *, succeeded: bool, now: datetime | None = None, client = None) -> bool`

Fence completion to the lease owner; return whether newer events were seen.

Crash recovery is at-least-once: effects outside this transaction may replay
after an expired lease. The token prevents an old worker completing a new
worker's receipt, but cannot fence unrelated legacy writes.

### `observe_event(event: dict[str, Any], *, now: datetime | None = None, client = None) -> None`

Best-effort receipt for legacy handlers whose return cannot prove success.

These receipts are deliberately ineligible for duplicate suppression.
No full payload, customer, UID, signature or exception text is retained.

## Internal functions

### `_key(value: str) -> str`

### `_refs(client, event)`

### `_client(client)`
