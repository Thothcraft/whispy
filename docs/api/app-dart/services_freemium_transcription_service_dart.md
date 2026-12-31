# `freemium_transcription_service.dart`

<small>`services/freemium_transcription_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/freemium_transcription_service.dart)</small>

## enum `FreemiumTranscriptionState`

Enum representing the current freemium transcription state

## enum `FreemiumReadiness`

Enum for freemium readiness status

## class `FreemiumTranscriptionService extends ChangeNotifier`

Service to manage freemium transcription state
Handles checking on-device readiness and config generation

### `markDialogShown()`

Mark paywall as shown for this session

### `resetDialogShownFlag()`

Reset paywall shown flag (e.g., for new recording session)

### `reportLocalFailure(String status)`

### `_findDownloadedModelPath()`

Find any downloaded Whisper model in the models directory
Returns the path to the first found model, preferring smaller models

### `getFreemiumConfig()`

Get the CustomSttConfig to use for freemium mode
Returns null if not ready

### `switchToFree()`

Switch to free (on-device) STT

### `switchToPremium()`

Switch back to premium STT

### `reset()`

Reset state
