# `interactive_device_onboarding_wrapper.dart`

<small>`pages/onboarding/interactive_device_onboarding/interactive_device_onboarding_wrapper.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/interactive_device_onboarding/interactive_device_onboarding_wrapper.dart)</small>

## class `InteractiveDeviceOnboardingWrapper extends StatefulWidget`

## class `_InteractiveDeviceOnboardingWrapperState extends State<InteractiveDeviceOnboardingWrapper>`

### `initState()`

### `_startTutorial()`

### `_startDemoRecordingIfNeeded()`

### `_syncDemoRecording()`

### `_stopDemoRecordingIfOwned()`

### `dispose()`

### `_onStepComplete(String stepName)`

### `_buildStep(int step)`

### `_saveCompletion()`

### `_completeOnboarding()`

### `_skipOnboarding()`

Leave the tutorial from any point. Persists completion so the forced
first-run never re-fires (redo anytime via Settings → Device Tutorial);
dispose() records the abandoned step for analytics.

### `build(BuildContext context)`
