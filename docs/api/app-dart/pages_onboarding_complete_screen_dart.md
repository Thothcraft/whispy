# `complete_screen.dart`

<small>`pages/onboarding/complete_screen.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/complete_screen.dart)</small>

## class `OnboardingCompleteScreen extends StatefulWidget`

The last onboarding step puts the device first: pair an Omi (the one main action), get one if
the reader has none (the store, in-app), or skip and go straight to Home without waiting.
Keeps completion at persisted index 9; pairing never marks onboarding complete until it
succeeds or the reader explicitly skips.

## class `_OnboardingCompleteScreenState extends State<OnboardingCompleteScreen>`

### `initState()`

### `_choose(OnboardingFirstCaptureChoiceSelectedChoice choice)`

### `_complete()`

### `_skip()`

### `_omi()`

### `_shop()`

No device yet: the store opens in-app and the reader lands back here, where Skip is one tap.

### `build(BuildContext context)`
