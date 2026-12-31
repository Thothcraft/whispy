# `cancel_subscription_sheet.dart`

<small>`pages/settings/widgets/cancel_subscription_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/widgets/cancel_subscription_sheet.dart)</small>

## class `CancelSubscriptionFlow extends StatefulWidget`

Subscription cancellation: reason → feedback → consequences. A pushed page, not a sheet; each
step is its own route, so the iOS edge swipe and system back step back one step. This widget
is step 1 and owns the flow; [show] resolves `true` when the subscription was cancelled.

### `show(BuildContext context)`

## class `_CancelFlow`

What the reader has entered so far, shared by the three steps.

## class `_CancelSubscriptionFlowState extends State<CancelSubscriptionFlow>`

### `initState()`

### `didChangeDependencies()`

### `dispose()`

### `_label(String key) => switch (key)`

### `build(BuildContext context)`

## class `_CancelFeedbackStep extends StatelessWidget`

### `build(BuildContext context)`

## class `_CancelConfirmStep extends StatefulWidget`

## class `_CancelConfirmStepState extends State<_CancelConfirmStep>`

### `initState()`

### `_loadOffer()`

### `_acceptOffer()`

### `_confirmCancel()`

### `build(BuildContext context)`

## class `_Reason`
