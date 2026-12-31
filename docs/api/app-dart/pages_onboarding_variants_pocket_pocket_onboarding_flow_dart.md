# `pocket_onboarding_flow.dart`

<small>`pages/onboarding/variants/pocket/pocket_onboarding_flow.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/variants/pocket/pocket_onboarding_flow.dart)</small>

## class `PocketOnboardingFlow extends StatefulWidget`

The `pocket` arm of `onboarding-variant`: the native steps in Pocket's order. After the sign-up
paywall (and its 30-day upsell, both owned by the wrapper): permissions, pairing that starts by
itself, the device walkthrough when an Omi connected, how did you find us, language, and the
name only when sign-in did not provide one. No voice intro, no capture-choice screen. The
wrapper still owns completion through [onComplete].

## class `_PocketOnboardingFlowState extends State<PocketOnboardingFlow>`

### `initState()`

### `_show(int index)`

### `_step(String name, int next)`

### `_needsDeviceTutorial()`

### `_leavePairing(bool connected)`

### `_finish()`

### `_background(int index)`

### `_page(int index)`

### `_systemBack()`

System back and the iOS swipe step back one page and never leave the flow. Pairing owns its
own back (the same guarded skip as its visible button); permissions has nowhere to go.

### `build(BuildContext context)`

### `_stepPage(BuildContext context)`
