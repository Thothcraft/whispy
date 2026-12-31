# `app_review_policy.dart`

<small>`services/app_review_policy.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/app_review_policy.dart)</small>

## enum `AppReviewMoment`

The moments at which a reading surface may ask the operating system for a
review. The caller admits only loaded, valid reading content.

## enum `AppReviewDecision`

Closed decisions emitted by the review opportunity telemetry.

## extension `AppReviewMomentName on AppReviewMoment`

## extension `AppReviewDecisionName on AppReviewDecision`

## class `AppReviewAttempt`

Internal value passed to [AppReviewPolicy]. It intentionally contains only
timestamps and the app version, never a conversation or user identifier.
