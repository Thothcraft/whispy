# `home_widgets_publisher.dart`

<small>`pages/home/home_widgets_publisher.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/home/home_widgets_publisher.dart)</small>

## class `HomeWidgetsPublisher with WidgetsBindingObserver`

Keeps the iOS Home Screen widgets in step with the app: the wearables (Devices), the next open
tasks (Up next) and the latest conversation (Latest). Changes are gathered for a moment
and written only when a document changed; leaving the app writes at once.

### `start()`

### `dispose()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_schedule()`

### `publishNow()`
