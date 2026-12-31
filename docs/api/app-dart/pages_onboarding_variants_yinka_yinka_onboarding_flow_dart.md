# `yinka_onboarding_flow.dart`

<small>`pages/onboarding/variants/yinka/yinka_onboarding_flow.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/variants/yinka/yinka_onboarding_flow.dart)</small>

## class `YinkaOnboardingFlow extends StatefulWidget`

Yinka's first-run onboarding (PR #21445) as the `yinka` arm of `onboarding-variant`: Name →
Permissions → Language → Connect Omi → the activation (a first real conversation, its summary
and to-dos, the paywall, the rating ask). Runs after sign-in and consent, like the web
onboarding page; the native wrapper still owns completion through [onComplete], which saves,
routes home and answers false when the save failed (the activation then stays, so the reader
can tap again).

## class `_YinkaOnboardingFlowState extends State<YinkaOnboardingFlow>`

### `initState()`

### `_show(int index)`

### `setState(()`

### `_goBack()`

### `_leaveConnectOmi(OnboardingDeviceChoice choice)`

### `_needsDeviceTutorial()`

### `_showPaywall()`

The paywall inside the activation, between the celebration and the rating ask: the paywall
experiment's arm when the reader is in one; control keeps the onboarding sheet.

### `_finish()`

### `_page(int index)`

### `build(BuildContext context)`

## class `_StepTransition extends StatelessWidget`

Moves between steps: the new step slides in from the side the reader is heading and fades up,
the old one drifts the other way and fades out. Instant under Reduce Motion.

### `build(BuildContext context)`

## class `OnboardingProgressLine extends StatelessWidget`

The first-run progress: one thin line that fills as the reader moves through the real steps,
with a spoken "Step N of M".

### `build(BuildContext context)`
