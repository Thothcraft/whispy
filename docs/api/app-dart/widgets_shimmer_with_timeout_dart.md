# `shimmer_with_timeout.dart`

<small>`widgets/shimmer_with_timeout.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/shimmer_with_timeout.dart)</small>

## class `ShimmerWithTimeout extends StatefulWidget`

A shimmer widget that automatically falls back to a static skeleton after a timeout.

This prevents battery drain from continuous shimmer animations when loading takes
longer than expected or fails silently.

Usage:
```dart
ShimmerWithTimeout(
timeoutSeconds: 5,
baseColor: Colors.grey.shade800,
highlightColor: Colors.grey.shade700,
child: Container(...),
)
```

## class `_ShimmerWithTimeoutState extends State<ShimmerWithTimeout>`

### `initState()`

### `setState(()`

### `dispose()`

### `build(BuildContext context)`
