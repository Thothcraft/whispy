# `connect_omi_step.dart`

<small>`pages/onboarding/variants/yinka/connect_omi_step.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/variants/yinka/connect_omi_step.dart)</small>

## enum `OnboardingDeviceChoice`

What the reader told the connect step about their Omi. Sent as `choice` on
`Onboarding Device Choice`.

## class `ConnectOmiStep extends StatefulWidget`

First-run "Connect your Omi" step.

The search started in the background right after sign-in, so a reader whose Omi is on and nearby
sees it revealed as the step opens. Otherwise the step searches with instructions, and readers
without their Omi say whether it is on its way or not ordered yet.

## class `_ConnectOmiStepState extends State<ConnectOmiStep> with TickerProviderStateMixin`

### `initState()`

### `dispose()`

### `_scan()`

A missing permission goes through the shared Bluetooth guidance prompt, like the pairing page.

### `publishGuidance()`

### `_scanAgain()`

### `setState(()`

### `_notOrdered()`

### `_trackDeviceChoice(String choice)`

How the reader left the step: `connected`, `ordered` or `not_ordered`. Also kept on the person,
so buyers who say they ordered can be matched to Shopify orders later.

### `_finish(OnboardingDeviceChoice choice)`

### `_connected()`

Connected: hold the step for the celebration (long enough to read "Connected"), then move on.

### `_showConnectionGuide()`

### `build(BuildContext context)`

## class `_ConnectedHalo extends StatelessWidget`

Around the connected Omi: a ring that draws itself, a ✓ that lands where the ring closes, and
one pulse outward. Nothing shows until [active].

### `build(BuildContext context)`

## class `_RingPainter extends CustomPainter`

### `paint(Canvas canvas, Size size)`
