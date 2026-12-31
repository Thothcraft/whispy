# `episodes.dart`

<small>`backend/http/api/episodes.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/episodes.dart)</small>

## Functions

### `_object(String body)`

Episodes. Every call returns a typed [ApiResult]. With the server's kill switch off the reads
answer `enabled: false`; an older backend answers 404, which callers treat the same way.

### `_read(Map<String, dynamic> json)`
