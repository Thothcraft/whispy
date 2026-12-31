# `speech_profile_widget.dart`

<small>`pages/onboarding/speech_profile_widget.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/speech_profile_widget.dart)</small>

## class `SpeechProfileWidget extends StatefulWidget`

A bounded introduction: user-paced prompts, independent voice enrollment,
and explicit review before any personal statement becomes a memory.

## class `_SpeechProfileWidgetState extends State<SpeechProfileWidget> with WidgetsBindingObserver`

### `initState()`

### `_reportBusy()`

### `_checkMicrophone()`

A refused microphone gets the shared permission row: Allow while the system can still ask,
Open Settings once it cannot (docs/ux-contract.md §15).

### `_refreshMicrophoneStatus()`

Re-reads the microphone permission while the step shows the microphone error (on entering that
error, and on return from Settings).

### `unawaited(()`

### `_showCurrentPrompt()`

### `didChangeMetrics()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `dispose()`

### `_startRecording()`

### `_saveAndFinish()`

### `_finishWithPayoff()`

### `_continuePayoff()`

### `_skip()`

### `_button(String text, VoidCallback? onPressed, String key)`

### `_textAction(String text, VoidCallback? onPressed, String key)`

A low-emphasis text action ("Try another prompt", "Skip Question").

### `_recording()`

The prompt screen, before and while recording: a small "1 of 4", the sentence centred, then
either Try Another Prompt (before recording) or the live waveform (while recording).

### `_actions()`
