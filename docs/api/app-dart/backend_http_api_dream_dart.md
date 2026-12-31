# `dream.dart`

<small>`backend/http/api/dream.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/dream.dart)</small>

## Functions

### `_object(String body)`

The caller's own dream-agent report and a run-now trigger. Both answer 404 unless the account
is in the dream cohort; the Review page hides the entry point on any failure.

### `dreamRunNowRefusal(ApiProblem problem) => switch (problem)`

Maps a run-now failure to the two refusals the screen explains; anything else is a plain error.
