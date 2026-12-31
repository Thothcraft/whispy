# `routers.payment`

<small>`routers/payment.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/payment.py)</small>

Payments surface: plan catalog serving, checkout/upgrade/cancel, Stripe
webhooks and Connect onboarding, PayPal details, and the customer portal.

Prices come only from the generated plan catalog -- current Stripe amounts are
import-blocked and must never be published or rebound from a code-change
workflow -- and webhook handlers answer replays, so mutations stay idempotent
under event re-delivery (.github/agent-docs/plan-source-of-truth.md,
backend/docs/checkout-admission.md).

## class `CreateCheckoutRequest(BaseModel)`

- **`price_id`** = `str`
- **`promotion_code`** = `Optional[str]`
- **`trial_days`** = `Optional[int]`

## class `UpgradeSubscriptionRequest(BaseModel)`

- **`price_id`** = `str`
- **`promotion_code`** = `Optional[str]`
- **`switch_now`** = `bool`
- **`proration_date`** = `Optional[int]`
- **`expected_amount_due`** = `Optional[int]`

## class `PaymentMutationResponse(BaseModel)`

- **`status`** = `str`

## class `PaymentStatusMessageResponse(BaseModel)`

- **`status`** = `str`
- **`message`** = `str`

## class `PaymentCheckoutSessionResponse(BaseModel)`

- **`url`** = `Optional[str]`
- **`session_id`** = `Optional[str]`
- **`status`** = `Optional[str]`
- **`message`** = `Optional[str]`
- **`next_billing_date`** = `Optional[int]`

### `validate_success_shape(self)`

`@model_validator(mode='after')`

## class `PaymentSubscriptionResponse(BaseModel)`

- **`model_config`** = `ConfigDict(arbitrary_types_allowed=True)`
- **`plan`** = `str`
- **`status`** = `str`
- **`stripe_subscription_id`** = `Optional[str]`
- **`current_period_start`** = `Optional[int]`
- **`current_period_end`** = `Optional[int]`
- **`cancel_at_period_end`** = `bool`
- **`current_price_id`** = `Optional[str]`
- **`features`** = `List[str]`
- **`limits`** = `PlanLimits`
- **`deprecated`** = `bool`
- **`deprecation_message`** = `Optional[str]`

## class `AppSubscriptionDetails(BaseModel)`

- **`id`** = `Optional[str]`
- **`status`** = `Optional[str]`
- **`current_period_end`** = `Optional[int]`
- **`cancel_at_period_end`** = `Optional[bool]`
- **`price_id`** = `Optional[str]`
- **`customer_id`** = `Optional[str]`

## class `AppSubscriptionResponse(BaseModel)`

- **`subscription`** = `Optional[AppSubscriptionDetails]`

## class `AppSubscriptionCancelResponse(BaseModel)`

- **`status`** = `str`
- **`message`** = `str`
- **`cancel_at_period_end`** = `Optional[bool]`
- **`current_period_end`** = `Optional[int]`

## class `PaymentUpgradeSubscriptionResponse(BaseModel)`

- **`status`** = `str`
- **`message`** = `str`
- **`subscription`** = `PaymentSubscriptionResponse`
- **`days_remaining`** = `int`
- **`schedule_id`** = `Optional[str]`

## class `CustomerPortalSessionResponse(BaseModel)`

- **`url`** = `str`

## class `StripeConnectAccountResponse(BaseModel)`

- **`account_id`** = `str`
- **`url`** = `str`

## class `StripeOnboardingStatusResponse(BaseModel)`

- **`onboarding_complete`** = `bool`

## class `StripeSupportedCountryResponse(BaseModel)`

- **`id`** = `str`
- **`name`** = `str`

## class `PayPalPaymentDetailsResponse(BaseModel)`

- **`email`** = `str`
- **`paypalme_url`** = `str`

## class `SavePayPalPaymentDetailsRequest(BaseModel)`

- **`email`** = `str`
- **`paypalme_url`** = `str`

## class `PaymentMethodStatusResponse(BaseModel)`

- **`stripe`** = `str`
- **`paypal`** = `str`
- **`default`** = `Optional[str]`

## class `SetDefaultPaymentMethodRequest(BaseModel)`

- **`method`** = `str`

## class `PricingOption(BaseModel)`

- **`id`** = `str`
- **`plan_id`** = `str`
- **`title`** = `str`
- **`price_string`** = `str`
- **`description`** = `Optional[str]`
- **`subtitle`** = `Optional[str]`
- **`eyebrow`** = `Optional[str]`
- **`interval`** = `str`
- **`unit_amount`** = `int`
- **`currency`** = `str`
- **`billing_total`** = `Optional[str]`
- **`is_active`** = `bool`

## class `AvailablePlansResponse(BaseModel)`

- **`plans`** = `List[PricingOption]`

## class `OverageInfoResponse(BaseModel)`

- **`plan`** = `str`
- **`plan_type`** = `str`
- **`is_overage_plan`** = `bool`
- **`included_questions`** = `Optional[int]`
- **`included_cost_usd`** = `Optional[float]`
- **`used_questions`** = `int`
- **`excess_questions`** = `int`
- **`real_cost_usd`** = `float`
- **`overage_usd`** = `float`
- **`markup_multiplier`** = `float`
- **`markup_percent`** = `float`
- **`reset_at`** = `Optional[int]`
- **`explainer_title`** = `str`
- **`explainer_body`** = `str`
- **`provider_reference_rates`** = `dict`
- **`byok_available`** = `bool`

## class `CancelSubscriptionRequest(BaseModel)`

- **`reason`** = `Optional[str]`
- **`reason_details`** = `Optional[str]`

## Functions

### `get_available_plans_endpoint(uid: str = Depends(auth.get_current_user_uid_no_byok_validation), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'), x_app_version: Optional[str] = Header(None, alias='X-App-Version'), x_billing_currency: Optional[str] = Header(None, alias='X-Omi-Billing-Currency'))`

`@router.get('/v1/payments/available-plans', response_model=AvailablePlansResponse)`

Get available subscription plans with their price IDs and billing intervals.

### `get_overage_info_endpoint(uid: str = Depends(auth.get_current_user_uid_no_byok_validation))`

`@router.get('/v1/payments/overage-info', response_model=OverageInfoResponse)`

Explain overage billing + return the user's current accrued charge.

Powers the clickable "What happens past the limit?" text on the plan page.
Safe to call on any plan — non-overage plans just get a zero snapshot plus
the explainer copy.

### `create_checkout_session_endpoint(request: CreateCheckoutRequest, uid: str = Depends(auth.get_current_user_uid), x_app_platform: Optional[str] = Header(None, alias='X-App-Platform'))`

`@router.post('/v1/payments/checkout-session', response_model=PaymentCheckoutSessionResponse, response_model_exclude_none=True)` `@fresh_reader`

### `upgrade_subscription_endpoint(request: UpgradeSubscriptionRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/payments/upgrade-subscription', response_model=PaymentUpgradeSubscriptionResponse)` `@fresh_reader`

Upgrade or change a user's subscription plan.

- Cross-plan changes (e.g. Unlimited→Pro): immediate swap via Subscription.modify(),
  Stripe prorates automatically. User gets new features right away.
- Same plan, different interval (e.g. monthly→annual): scheduled via SubscriptionSchedule,
  takes effect at end of current billing period.

### `cancel_subscription_endpoint(request: CancelSubscriptionRequest = CancelSubscriptionRequest(), uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/payments/subscription', response_model=PaymentStatusMessageResponse)` `@fresh_reader`

### `async stripe_webhook(request: Request, stripe_signature: str = Header(None), background_tasks: BackgroundTasks = None)`

`@router.post('/v1/stripe/webhook', tags=['v1', 'stripe', 'webhook'], response_model=PaymentMutationResponse)`

### `async stripe_connect_webhook(request: Request, stripe_signature: str = Header(None))`

`@router.post('/v1/stripe/connect/webhook', tags=['v1', 'stripe', 'webhook'], response_model=PaymentMutationResponse)`

### `create_connect_account_endpoint(country: str | None = Query(default=None), uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/stripe/connect-accounts', response_model=StripeConnectAccountResponse)`

Create a Stripe Connect account and return the account creation response

### `get_supported_countries()`

`@router.get('/v1/stripe/supported-countries', response_model=List[StripeSupportedCountryResponse])`

### `check_onboarding_status(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/stripe/onboarded', response_model=StripeOnboardingStatusResponse, tags=['v1', 'stripe'])`

Check the onboarding status of a Connect account

### `refresh_account_link_endpoint(request: Request, account_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/stripe/refresh/{account_id}', response_model=StripeConnectAccountResponse)`

Generate a fresh account link if the previous one expired

### `stripe_return(account_id: str)`

`@router.get('/v1/stripe/return/{account_id}', response_class=HTMLResponse)`

Handle the return flow from Stripe Connect account creation.
Account onboarding status is updated via webhook and queried by authenticated
clients at /v1/stripe/onboarded. This landing page provides user feedback without
leaking account onboarding status to unauthenticated callers.

### `save_paypal_payment_details(data: SavePayPalPaymentDetailsRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/paypal/payment-details', response_model=PaymentMutationResponse)`

Save PayPal payment details (email and paypal.me link)

### `get_paypal_payment_details_endpoint(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/paypal/payment-details', response_model=Optional[PayPalPaymentDetailsResponse])`

Get the PayPal payment details for the user

### `stripe_success(session_id: str = Query(...))`

`@router.get('/v1/payments/success', response_class=HTMLResponse)`

### `stripe_cancel()`

`@router.get('/v1/payments/cancel', response_class=HTMLResponse)`

### `create_customer_portal_endpoint(uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/payments/customer-portal', response_model=CustomerPortalSessionResponse)`

Create a Stripe Customer Portal session for managing payment methods and subscriptions.

### `portal_return()`

`@router.get('/v1/payments/portal-return', response_class=HTMLResponse)`

### `get_payment_method_status(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/payment-methods/status', response_model=PaymentMethodStatusResponse)`

Get the statuses of the payment methods for the user

### `set_default_payment_method_endpoint(data: SetDefaultPaymentMethodRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/payment-methods/default', response_model=PaymentMutationResponse)`

Set the default payment method for the user

### `get_app_subscription(app_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/apps/{app_id}/subscription', response_model=AppSubscriptionResponse)`

Get user's subscription for a specific app

### `cancel_app_subscription(app_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/apps/{app_id}/subscription', response_model=AppSubscriptionCancelResponse)`

Cancel user's subscription for a specific app

## Internal functions

### `async _deletion_webhook_blocks_entitlement(uid: str, subscription_id: str | None) -> bool`

Keep late Stripe deliveries from reopening a fenced account.

### `_stripe_client_error_detail(e: stripe.error.StripeError, fallback: str) -> str`

User-safe detail for a Stripe error HTTP response.

Stripe's `user_message` is written to be shown to end users; anything else on
the exception (internal error text, account/customer/subscription IDs) is
diagnostic detail that belongs in server logs (via `sanitize()`), not the
response body.

### `_build_subscription_from_stripe_object(stripe_sub: dict, grant_cancel_grace: bool = False, now: int | None = None) -> Subscription | None`

Builds a Subscription object from a Stripe Subscription object.

### `_update_subscription_from_session(uid: str, session: stripe.checkout.Session) -> bool`

### `_try_reactivate_subscription(uid: str, target_price_id: str) -> dict | None`

`@fresh_reader`

Admit fresh checkout only after ruling out an existing Stripe subscription.

When the local Firestore row is missing or stale (no ``stripe_subscription_id``),
fall back to Stripe as the source of truth so a pending-cancellation
subscription Stripe still holds for this user can be reactivated instead of
dropping into a fresh-checkout flow.

Returns:
    Reactivation details, or None when fresh checkout is safe. An existing
    nonterminal subscription raises 409; an inconclusive check raises 503.

### `_validate_price_id(price_id: str) -> None`

Reject a blank/whitespace-only or non-purchasable price_id before any Stripe call.

A valid checkout or upgrade target must be a currently-purchasable plan price. Retained catalog
prices are intentionally rejected here: they exist for existing subscribers' renewals and
reconciliation, not as new purchase targets, so a caller cannot select a hidden or deprecated
price by posting its ID directly. This is the checkout and upgrade boundary check.

### `_release_attached_schedules(stripe_sub: dict) -> None`

Detach any active/not-started SubscriptionSchedule from this subscription.

Stripe rejects both Subscription.modify() and SubscriptionSchedule.create()
with "You cannot migrate a subscription that is already attached to a
schedule" once a schedule is attached — e.g. a user who earlier scheduled a
monthly→annual change. That left those users unable to change plans at all.
Releasing detaches the schedule without canceling the subscription (billing
continues on the current phase), which unblocks the new change. Mirrors the
release pattern already used by the cancel-subscription endpoint.

### `_unlock_paid_content(uid: str) -> None`

Idempotent unlock for a paid plan that is already stored.

``DestructiveOperationInProgress`` and data-plane read errors propagate.
Callers must not acknowledge the upgrade until this returns.

### `_store_modified_subscription(uid: str, price_id: str, current_subscription: Subscription, updated_sub_dict: dict) -> Optional[Subscription]`

Store an immediately modified subscription, or 402 if Stripe left it incomplete.

### `async _schedule_payment_recovery_notification(background_tasks: BackgroundTasks | None, uid: str, subscription_obj: Mapping, previous_attributes: Mapping | None, persisted_subscription: Subscription, billing_owner_confirmed: bool) -> None`

Claim and schedule only after persistence; pre-claim failures remain webhook-retryable.

### `async _schedule_trial_ending_notification(background_tasks: BackgroundTasks | None, subscription_obj: Mapping) -> None`

Remind a trialing reader before the first charge (`customer.subscription.trial_will_end`).

Only the account whose stored subscription is this one is reminded; a stale or foreign
subscription sends nothing. Pre-claim failures propagate so Stripe retries the event.

### `_update_checkout_subscription_metadata(uid: str, session: dict) -> None`

Converge account and optional order attribution from verified Stripe objects.

### `async _handle_stripe_event(event: dict, background_tasks: BackgroundTasks | None = None)`

`@fresh_reader`
