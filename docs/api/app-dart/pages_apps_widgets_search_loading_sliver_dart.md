# `search_loading_sliver.dart`

<small>`pages/apps/widgets/search_loading_sliver.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/apps/widgets/search_loading_sliver.dart)</small>

## class `SearchLoadingSliver extends StatelessWidget`

Placeholder rows shown while an app search is running.

Extracted from `ExploreInstallPage` so the loading state can be pumped on its
own in a widget test — a search that outlives the shimmer animation is the
case that matters here, and it is not reachable through the full page without
a live backend.

### `build(BuildContext context)`

## class `_SearchProgressBar extends StatelessWidget`

The one thing on screen that keeps moving for as long as the search runs.

The shimmer placeholders below it stop animating after five seconds and go
static, so on a slow search they stop being evidence of anything. This does
not time out, which is the whole point: it separates "still working" from
"wedged" at the moment the user starts to wonder.

### `build(BuildContext context)`

## class `_ShimmerListItem extends StatelessWidget`

### `build(BuildContext context)`
