# `speaker_tag_prompts.dart`

<small>`backend/http/api/speaker_tag_prompts.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/speaker_tag_prompts.dart)</small>

## Functions

### `_object(String body)`

Speaker tag prompts ("Is this you?" / "Who is this?") and voice-profile preferences.
Every call returns a typed [ApiResult]; callers decide what an outage means.

### `_shownRequestBody(List<String> promptIds, bool setShown)`
