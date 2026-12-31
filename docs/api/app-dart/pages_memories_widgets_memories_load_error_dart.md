# `memories_load_error.dart`

<small>`pages/memories/widgets/memories_load_error.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/memories/widgets/memories_load_error.dart)</small>

## class `MemoriesLoadError extends StatelessWidget`

Retryable placeholder shown when GET /v3/memories failed rather than
returning a genuine empty list.

### `build(BuildContext context)`

## class `MemoriesEmptyOrError extends StatelessWidget`

Chooses the load-error placeholder over the empty-list placeholder.

### `build(BuildContext context)`

## class `MemoriesPartialLoadBanner extends StatelessWidget`

Compact retry notice shown above retained rows when a later page of a
progressive load failed: the visible list is honest-but-incomplete, not a
silent success.

### `build(BuildContext context)`
