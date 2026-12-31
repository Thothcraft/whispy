# `review.dart`

<small>`backend/http/api/review.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/review.dart)</small>

## Functions

### `_objectReviver(Object? key, Object? value)`

The Review queue, its recent-changes journal, and entity pages. Every call returns a typed
[ApiResult]. The queue uses the v2 routes, which add Dream's suggestions; changes, undo and
entity pages stay on v1. A 404 from `GET /v2/review/items` means the surface is off for this account; the
provider hides every entry point on it.
