# `speaker_labels.dart`

<small>`backend/http/api/speaker_labels.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/speaker_labels.dart)</small>

## enum `SpeakerRejection`

Why the user rejected a label on a voice.

## Functions

### `_object(String body)`

What happens after a speaker label: rejecting a wrong one, reading whether a person's voice was
learned, and finding the same voice in earlier conversations. Every call returns a typed
[ApiResult]; callers decide what an outage means.
