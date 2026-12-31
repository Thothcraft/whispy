# `utils.billing_recovery`

<small>`utils/billing_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/billing_recovery.py)</small>

Tell the client that a declined renewal can still be paid (read-only Stripe).

The webhook deliberately projects a past_due subscription to Basic
(utils/subscription_state_machine.py), so the stored plan alone cannot say why a
payer is on Free. This module reads Stripe for that one case and reports a
PaymentIssue only when the stored subscription is past_due or unpaid, the user
did not choose to cancel, it is not a trial's first charge, and its latest
renewal invoice is open with money due. It never writes, never charges and never returns
a payment URL: the client opens a Stripe-hosted page through
POST /v1/payments/customer-portal. A declined yearly renewal also carries the plan's
monthly price as ``monthly_switch`` (utils/monthly_switch.py), applied by
POST /v1/payments/payment-issue/monthly-switch.

**`RECOVERABLE_STATUSES`** = `frozenset({'past_due', 'unpaid'})`

**`PAYMENT_RECOVERY_NOTIFICATION_TITLE`** = `'Payment declined'`

**`PAYMENT_RECOVERY_NOTIFICATION_BODY`** = `'Update your payment method to restore your subscription benefits.'`


## Functions

### `payment_recovery_transition(subscription: Mapping[str, Any], previous_attributes: Optional[Mapping[str, Any]]) -> bool`

A verified status transition, not a later recovery-state update.

### `payment_recovery_notification_eligible(uid: str, subscription: Mapping[str, Any], previous_attributes: Optional[Mapping[str, Any]], invoice: Optional[Mapping[str, Any]]) -> bool`

Fail closed unless a first lapse has a payable first-party renewal.

### `payment_issue_from_stripe(uid: str, subscription: Mapping[str, Any], invoice: Optional[Mapping[str, Any]]) -> Optional[PaymentIssue]`

Pure decision over a retrieved Stripe subscription and its latest invoice.

### `payment_issue_for(uid: str, stored: Optional[Subscription], stripe_subscription: Optional[Mapping[str, Any]]) -> Optional[PaymentIssue]`

The user's payable failed renewal, or None.

Reuses reconciliation's subscription snapshot and only reads its invoice for
a stored Basic plan. A failed reconciliation lookup never triggers a retry here.
