# `server.endpoints.stripe_endpoints`

<small>`server/endpoints/stripe_endpoints.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/endpoints/stripe_endpoints.py)</small>

Stripe webhook endpoints for payment processing.

**`WEBHOOK_SECRET`** = `os.getenv('STRIPE_WEBHOOK_SECRET')`

**`PRICE_IDS`** = `{f'{plan}_{period}': os.getenv(f'STRIPE_PRICE_ID_{plan.upper()}_{period.upper()}') for plan in ('pro', 'home', 'research`

**`_CATALOG_CACHE`** = `{'expires': 0.0, 'payload': None}`


## Functions

### `async get_catalog()`

`@router.get('/catalog')`

Return configured Stripe prices without exposing secret keys.

### `async stripe_webhook(request: Request)`

`@router.post('/webhook')`

Handle Stripe webhooks.

### `async handle_subscription_created(subscription)`

Handle new subscription creation.

### `async handle_subscription_updated(subscription)`

Handle subscription updates.

### `async handle_subscription_deleted(subscription)`

Handle subscription cancellation.

### `async handle_payment_succeeded(invoice)`

Handle successful payment.

### `async handle_payment_failed(invoice)`

Revoke paid entitlements when Stripe reports an unpaid subscription invoice.

### `async handle_hardware_checkout(session)`

Idempotently record paid hardware Checkout for admin fulfillment.

### `async handle_refund(refund_or_charge)`

Mark the matching payment refunded; repeated events are idempotent.

### `async create_checkout_session(plan: str, billing_period: str = 'monthly', current_user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.post('/create-checkout-session')`

Create a Stripe checkout session for plan upgrade.

### `async create_hardware_checkout_session(current_user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.post('/create-hardware-checkout-session')`

Create Stripe-hosted payment checkout for the separately sold Thoth SKU.

### `async create_billing_portal(current_user: User = Depends(get_current_user))`

`@router.post('/billing-portal')`

### `async sync_subscription(current_user: User = Depends(get_current_user), db: Session = Depends(get_db))`

`@router.post('/sync-subscription')`

Reconcile this account's plan with live Stripe subscription state.

Self-heals plans stuck on ``free`` when a webhook delivery was missed
(e.g. the webhook endpoint moved to api.thothcraft.com). Safe to call
repeatedly — it only upgrades when Stripe reports an active/trialing
subscription, and downgrades only when the stored subscription is gone.

## Internal functions

### `_plan_for_price(price_id: str) -> str | None`

Map a Stripe price id back to a canonical plan name.
