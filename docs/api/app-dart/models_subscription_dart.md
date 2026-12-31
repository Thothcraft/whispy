# `subscription.dart`

<small>`models/subscription.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/models/subscription.dart)</small>

## enum `SubscriptionStatus`

## class `PlanType`

A subscription plan identity received from the backend.

This is intentionally a class rather than an enum. The backend can deploy
a new plan before this app is updated, and decoding that value must not
silently turn a paying subscriber into [PlanType.basic]. Known plan values
retain the enum-shaped API used by the app (`PlanType.values`, `.name`, and
the static plan constants), while unknown values retain their raw wire ID.

## class `PlanLimits`

## class `Subscription`

## class `PricingOption`

## class `SubscriptionPlan`

## class `PhoneCallQuota`

## class `HeldAudioRecording`

## class `HeldAudioSummary`

## class `ProcessingBacklog`

Server-owned processing estimate and choice. Never infer a reset/upgrade
decision from the legacy held_audio recovery state or a client clock.

## class `PaymentIssue`

A declined renewal the user can still pay (backend `payment_issue`). Present only while the
plan's Stripe subscription is past_due or unpaid with an open invoice; the entitlement itself
already reads as Free.

## class `MonthlySwitchOffer`

The plan's catalog monthly price, charged today if the reader switches (backend
`payment_issue.monthly_switch`). Amounts are minor units of [currency]; [yearlyAmount] is the
unpaid yearly charge the switch cancels.

## class `UserSubscriptionResponse`

## Functions

### `_subscriptionStatusFromWire(String? value)`
