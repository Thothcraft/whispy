# `utils.subscription_state_machine`

<small>`utils/subscription_state_machine.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/subscription_state_machine.py)</small>

Pure legacy Stripe entitlement decisions; IO belongs to payment.py.

The adapter resolves prices, fetches replacement subscriptions and supplies the
clock. No delivery-order policy is introduced here: legacy last-delivery-wins,
trialing access and past_due→Basic are deliberately preserved.

**`SUBSCRIPTION_EVENTS`** = `frozenset({'customer.subscription.created', 'customer.subscription.updated', 'customer.subscription.deleted'})`


## class `ResolvedStripeEvent`

Stripe event plus IO-resolved projection and optional adoption candidate.

Decorators: `dataclass(frozen=True)`

- **`event_type`** = `str`
- **`subscription_id`** = `str | None`
- **`candidate`** = `Subscription | None`
- **`now`** = `int`
- **`active_paid`** = `Subscription | None`
- **`billing_owner_confirmed`** = `bool`
- **`schedule_status`** = `str | None`
- **`grace_paid`** = `bool`

## class `Transition`

Decorators: `dataclass(frozen=True)`

- **`next_state`** = `Subscription | None`
- **`effects`** = `tuple[str, ...]`
- **`outcome`** = `str`
- **`adopted_active_paid`** = `bool`

## Functions

### `project_subscription(obj: Mapping[str, Any], plan: PlanType | None, limits: PlanLimits | dict[str, Any]) -> Subscription | None`

Project a snapshot using a price binding resolved by the IO adapter.

Inactive snapshots never require a price binding. current_price_id remains
unset, matching the original webhook (read-path adoption may set it).

### `preserves_current_paid_subscription(current: Subscription | None, event_subscription_id: str | None, now: int) -> bool`

The original stale different-id downgrade guard, with an explicit clock.

### `transition(current: Subscription | None, event: ResolvedStripeEvent) -> Transition`

(current entitlement, resolved Stripe event) → (next entitlement, effects).

Effects preserve the lifecycle handler's exact ordering. The adapter
supplies a replacement candidate only after the stored-row preservation
check fails. No IO, mutation or telemetry happens here.

### `schedule_transition(event: Mapping[str, Any], candidate: Subscription, now: int) -> Transition`

Resolve the shared schedule projection with an adapter-supplied clock.
