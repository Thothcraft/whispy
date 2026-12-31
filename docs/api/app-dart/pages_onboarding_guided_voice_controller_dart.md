# `guided_voice_controller.dart`

<small>`pages/onboarding/guided_voice_controller.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/guided_voice_controller.dart)</small>

## class `VoiceEnrollmentUnavailable implements Exception`

## class `GuidedVoiceFailure implements Exception`

## class `GuidedVoiceExperienceIO`

Optional experience boundary keeps existing recorder-only callers independent.

## enum `IntroductionStage`

## class `GuidedVoiceIO`

The boundary is deliberately transcription-only. Drafts must not enter the
conversation/memory pipeline before the user reviews and keeps them.

## class `IntroductionAnswer`

## class `GuidedVoiceController extends ChangeNotifier`

### `markStarted()`

### `_recordPromptViewed()`

### `_emit()`

### `start()`

### `_updatePreview(int generation)`

### `pause()`

### `next()`

### `confirmAnswer()`

### `typeInstead()`

### `submitTyped(String text)`

### `_acceptAnswer(String text, Uint8List audio)`

### `skipPrompt()`

### `_advance()`

### `changePrompt()`

### `setKeep(int index, bool value)`

### `edit(int index, String text)`

### `useOriginalGoal(int index)`

### `saveAll()`

### `saveVoice()`

Voice enrollment and memory writes have independent receipts. Keep the
same audio across failed uploads and confirmed content across memory retries.

### `_saveVoice()`

### `addSample()`

### `saveMemories()`

### `_saveMemories()`

### `showPayoff(String question)`

### `_recordPayoffShown()`

### `continuePayoff()`

### `markSkipped()`

### `dispose()`
