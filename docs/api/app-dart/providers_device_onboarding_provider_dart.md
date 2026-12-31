# `device_onboarding_provider.dart`

<small>`providers/device_onboarding_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/device_onboarding_provider.dart)</small>

## enum `PowerCycleSubState`

## class `DeviceOnboardingProvider extends ChangeNotifier`

### `startOnboarding()`

### `_resetOnboardingState()`

### `advanceStep()`

### `goToStep(int step)`

### `returnToSummary()`

### `selectVoiceResponseMode(int mode)`

### `completeOnboarding()`

### `onTranscriptSegments(List<TranscriptSegment> segments)`

### `onButtonEvent(int buttonState)`

### `_handleStep1Button(int buttonState)`

### `onVoiceQuestionStarted()`

Capture calls this only after it admits the physical press.

### `onVoiceQuestionFinished(VoiceQuestionResult result, int attempt)`

### `onQuestionAutoSubmitted()`

Capture's 15 s voice-command timeout sent the question without the second press this step
counts, so move on to "Processing" exactly as the second press would (#20786).

### `onVoiceQuestionFailed([VoiceQuestionFailure failure = VoiceQuestionFailure.noSpeech])`

The question was dropped before sending (no audio captured) or the
server reported no speech detected. Reset back to the pre-press state
so the step can show a retry hint instead of processing forever.

### `onDeviceDisconnected()`

### `onDeviceReconnected()`

### `startPowerCycleHintTimer(VoidCallback onHint)`

### `selectDoubleTapAction(int action)`

### `_handleStep3Button(int buttonState)`

### `dispose()`
