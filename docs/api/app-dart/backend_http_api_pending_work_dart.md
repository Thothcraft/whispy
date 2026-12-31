# `pending_work.dart`

<small>`backend/http/api/pending_work.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/pending_work.dart)</small>

## Functions

### `_object(String body)`

Pending work and Needs attention. Every call returns a typed [ApiResult]. While the backend gate
is off the reads answer `enabled: false`; an older backend answers 404, which callers treat the
same way.
