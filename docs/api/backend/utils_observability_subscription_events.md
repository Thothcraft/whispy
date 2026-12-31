# `utils.observability.subscription_events`

<small>`utils/observability/subscription_events.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/subscription_events.py)</small>

Bounded, privacy-safe counters for Stripe subscription lifecycle events.

Cancellations are otherwise invisible in real time: subscription and MRR state
lives only on a separate Grafana that queries Stripe live, and cancellations
are not tracked anywhere. This module turns the ``customer.subscription.*``
webhook deliveries already handled in ``routers.payment`` into one bounded
counter so a cancellation trend is visible next to feature health.

Recording must never break the webhook it observes: every public entry point
here swallows unexpected errors and logs at warning instead of raising.

**`_EVENTS`** = `frozenset({'created', 'cancellation_requested', 'cancellation_reverted', 'ended', 'payment_failed'})`

**`_PLANS`** = `frozenset({plan.value for plan in PlanType}) | {'unknown'}`

**`_INTERVALS`** = `frozenset({'month', 'year', 'unknown'})`

**`_REASONS`** = `frozenset({'cancellation_requested', 'payment_failure', 'payment_disputed', 'none'})`

**`_PAYMENT_FAILED_STATUSES`** = `frozenset({'past_due', 'unpaid'})`

**`_REASON_BEARING_EVENT`** = `'ended'`


## Functions

### `price_catalog_generation(price_id: str | None) -> str`

Return ``legacy``, ``ladder_v1``, or ``unknown`` from the Stripe price id.

### `emit_billing_product_event(*, uid: str, stripe_event_id: str | None, stripe_event_created: int | float | None, stripe_event_type: str, subscription_obj: Mapping[str, Any] | None, previous_paid_subscription_id: str | None, resulting_paid_subscription_id: str | None, previous_attributes: Mapping[str, Any] | None = None) -> None`

Emit an owner-bound billing lifecycle event after webhook resolution.

Stripe remains authoritative. This is a bounded PostHog projection used by
product scorecards. Scheduled cancellation is not churn. The event carries
the catalog price id, currency, a USD list-price ``mrr_cents`` when that
amount is defined, and a legacy-versus-ladder-v1 marker derived from that
price id. It does not carry a customer, card, email, or subscription
identifier. ``mrr_cents`` is not the ARPMAU numerator: that is the Stripe
book snapshot. These events measure movement.

### `record_subscription_event(*, stripe_event_type: str, subscription_obj: Mapping[str, Any] | None, previous_attributes: Mapping[str, Any] | None = None) -> None`

Record one bounded subscription lifecycle event from a webhook delivery.

Never raises. A payload this cannot make sense of is recorded as nothing
rather than guessed at, and any unexpected failure is logged at warning
and swallowed so instrumentation can never break the webhook path.

### `emit_billing_plan_changed(*, uid: str, stripe_event_id: str | None, stripe_event_created: int | float | None, stripe_event_type: str, subscription_obj: Mapping[str, Any] | None, previous_paid_subscription_id: str | None, resulting_paid_subscription_id: str | None, previous_attributes: Mapping[str, Any] | None = None) -> None`

Project a confirmed same-subscription paid price change; no writes.

## Internal functions

### `_currency_wire(price: Mapping[str, Any]) -> str`

### `_monthly_mrr_cents(price: Mapping[str, Any], interval: str, status: object) -> int | None`

USD catalog list price in monthly cents, or None when it is not that.

Emitted only for ``currency == "usd"`` and a subscription that is not
``trialing``. A trial has not been invoiced, and a non-USD ``unit_amount``
is not cents (JPY 4800 is ¥4800, not $48). Yearly prices use round-half-up
of ``unit_amount / 12`` (``19990`` becomes ``1666``, not ``1665``).
Discounts and promotion codes are not applied: this is list price, not
the amount Stripe will charge.

### `_cancellation_just_scheduled(subscription_obj: Mapping[str, Any], previous_attributes: Mapping[str, Any] | None) -> bool`

### `_billing_insert_id(event: str, subscription_id: Any, stripe_event_id: str, *, initial_activation: bool = False) -> str`

### `_reachable_reasons(event: str) -> tuple[str, ...]`

### `_zero_initialize_label_children() -> None`

Create every reachable label child so each series is born at 0, not at 1.

A prometheus_client Counter child does not exist until its first ``.inc()``,
so a labelled series is first scraped already holding 1 and is never observed
at 0. ``increase()`` and ``rate()`` measure movement inside the query window,
and a series that appears at 1 and stays there has not moved — so the first
event for a label combination contributes exactly nothing to every panel and
rule built on them. Subscription events are rare and the labels are wide
enough (``plan`` x ``interval``, one process per Cloud Run instance) that
almost every event is the first for its combination, which is how a real
cancellation renders as a confident 0.

The reachable space is 4 non-``ended`` events x plans x intervals, plus
``ended`` x plans x intervals x reasons — bounded and closed by construction,
which is the property the label sets above exist to guarantee.

### `_determine_event(stripe_event_type: str, subscription_obj: Mapping[str, Any], previous_attributes: Mapping[str, Any]) -> str | None`

Map one Stripe subscription event to a bounded lifecycle event, or None.

``previous_attributes`` is populated by Stripe with the *prior* value of
only the fields that changed on ``customer.subscription.updated``. A plain
update whose changed fields are not one of the tracked transitions below
records nothing — that is deliberate noise suppression, not a bug.

### `_first_item_price(subscription_obj: Mapping[str, Any]) -> Mapping[str, Any]`

### `_resolve_plan(subscription_obj: Mapping[str, Any]) -> str`

### `_resolve_interval(subscription_obj: Mapping[str, Any]) -> str`

### `_resolve_cancellation_reason(subscription_obj: Mapping[str, Any]) -> str`

### `_record(stripe_event_type: str, subscription_obj: Mapping[str, Any], previous_attributes: Mapping[str, Any]) -> None`
