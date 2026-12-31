# `guided_voice_io.dart`

<small>`pages/onboarding/guided_voice_io.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/guided_voice_io.dart)</small>

## class `DeviceGuidedVoiceIO implements GuidedVoiceIO, GuidedVoiceExperienceIO`

### `preflight()`

### `ask(String question, List<String> savedAnswers)`

### `askGuidedPayoff(question, savedAnswers, onAccepted: ()`

### `prepare()`

### `start(void Function(Uint8List) onAudio, VoidCallback onInterrupted)`

### `stop()`

### `_file(Uint8List pcm)`

### `transcribe(Uint8List pcm)`

### `enroll(Uint8List pcm)`

### `remember(String text)`

### `saveGoal(String text, String idempotencyKey)`

### `close()`
