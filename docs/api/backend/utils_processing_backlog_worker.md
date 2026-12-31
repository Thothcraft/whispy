# `utils.processing_backlog_worker`

<small>`utils/processing_backlog_worker.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/processing_backlog_worker.py)</small>

Bounded, fenced explicit-choice worker; reuses the held-audio receipt machinery.

**`PAGE`** = `10`


## class `AttemptOutcome(Enum)`

- **`COMPLETE`** = `'complete'`
- **`DEFERRED`** = `'deferred'`
- **`RETRY`** = `'retry'`

## Functions

### `async run(uid: str, *, continuation: bool = False, max_items: int = PAGE, time_budget: float | None = None) -> bool | None`

True permits another round; false/None parks a blocked or inactive owner.

### `upgrade(uid: str, request_key: str, *, intent_at, subscription_id = None, status = None)`

Only payment intent calls this; monthly renewal/reset never creates intent.

A conversion releases only on a real charge (``active``). A trialing subscription is
covered by its 25h grant, and its own trialing->active update converts later, so a
trial's checkout or creation can never release past the grant. Unknown status waits.

### `async upgrade_async(uid: str, request_key: str, *, intent_at, subscription_id = None, status = None)`

### `plan_changed(uid: str, price_id: str, previous, current, status: str | None) -> None`

An immediate plan change that raises the allowance releases within it.

status is the modified subscription's own Stripe status, so no second lookup can fail.

### `async checkout_completed_async(uid: str, event: dict, session: dict, previous, current) -> None`

A completed checkout that raises the allowance releases within it, once the charge is real.

### `async subscription_changed_async(uid: str, event: dict, stripe_subscription: dict, previous, current) -> None`

A Stripe subscription event's automatic releases, for an owner whose funded processing is on.

A trial's conversion to a real charge, or an allowance increase on an active subscription,
releases within the plan's allowance. So does a new paid subscription created active (a
purchase): its status rides in the payload, so this retries a checkout whose Stripe lookup
failed, and creation happens once per subscription, never at renewal. Only the creation of a
trialing subscription grants the trial; a later update such as a plan change never does.

### `async trial_started_async(uid: str, stripe_subscription: dict) -> None`

One grant per account, from the trial's start (David, 2026-11-02).

Keyed to the subscription, so a redelivery or restart finds the receipt, and
the account ledger refuses any later trial. The trial's own start dates the
intent: a late first delivery in a later month is stale, not consent.

## Internal functions

### `_cursor_problem(cursor) -> str | None`

Why a stored cursor cannot seed ``start_after``; None when absent or usable.

Firestore rejects some cursor shapes with ``InvalidArgument`` on every visit
(an empty ``id`` builds a document name with a trailing slash), and a null
``at`` compares below every number, permanently hiding the whole queue.

### `_page(uid, kind, cursor)`

### `_timestamp(value)`

### `_legacy_started(row) -> bool`

Legacy recovery already spent on this hold, so it can only finish on the legacy route.

### `_candidate(kind, snap) -> dict[str, Any]`

### `_process_text(uid, identity) -> AttemptOutcome`

### `async _selected(uid, item) -> bool | None`

Skips are counted here: they never reach a recovery attempt, so recovery_total cannot see them.

### `async _release_excluded(uid, token, lease, period, item)`

### `async _process(uid, item) -> AttemptOutcome`

### `async _roll(uid: str, job: dict) -> dict`

An Unlimited owner's earlier-month tap continues on its own; anything else stays parked.

### `_stripe_status(subscription_id, *, attempts: int = 3) -> str | None`

The subscription's live Stripe status; None when Stripe can't say after a short retry.

A persistent failure is counted as a conversion error, so a skipped release is visible.
