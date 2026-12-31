# `phone_transcription_choice.dart`

<small>`services/capture/phone_transcription_choice.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/phone_transcription_choice.dart)</small>

## Functions

### `isPinned(SharedPreferencesUtil p)`

True when the persisted STT config is the pinned free-plan phone choice.

### `adopt(CustomSttConfig config, SharedPreferencesUtil p)`

Persists [config] as the phone choice and pins it. Raw audio stays on the phone.

### `release(SharedPreferencesUtil p)`

Returns to Omi's cloud transcription when the pinned choice is still the persisted config.
Returns true when the persisted config changed.
