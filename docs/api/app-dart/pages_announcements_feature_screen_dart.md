# `feature_screen.dart`

<small>`pages/announcements/feature_screen.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/announcements/feature_screen.dart)</small>

## class `FeatureScreen extends StatefulWidget`

### `show(BuildContext context, Announcement feature)`

Show the feature screen as a full-screen modal (it floats over the app, so it leaves by its
trailing close X). Resolves [AnnouncementOutcome.closed] when the reader closed or finished it,
[AnnouncementOutcome.none] on system back.

## class `_FeatureScreenState extends State<FeatureScreen>`

### `initState()`

### `dispose()`

### `_nextPage()`

### `_complete()`

### `build(BuildContext context)`

### `_buildContent()`

### `_buildListModeWithHeader()`

List mode with header - shows image at top, then all steps as a list below

### `_buildListMode()`

List mode - shows all steps vertically on one scrollable page (no images)

### `_buildListItem(FeatureStep step, int number)`

A single item in list mode (numbered step)

### `_buildListDescription(FeatureStep step)`

### `_buildHeader()`

### `_buildStepPage(FeatureStep step)`

### `_buildImage(String imageUrl, double height)`

### `_buildVideoPlaceholder(String videoUrl, double height)`

### `_buildDescription(FeatureStep step)`

### `_buildFooter()`

### `_buildActionButton(bool isLastStep)`

### `_buildPageDot(int index)`
