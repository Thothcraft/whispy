# `chat_route.dart`

<small>`pages/chat/chat_route.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/chat_route.dart)</small>

## class `ChatSheetRoute <T> extends PageRoute<T> with OmiEdgeSwipeRoute<T>`

The chat sheet's route: not opaque, so the page underneath stays painted behind the blur.

### `buildPage(BuildContext context, Animation<double> animation, Animation<double> secondaryAnimation)`

### `updateDismissDrag(double delta)`

### `_finishGesture()`

### `dispose()`

## class `ChatSheetTransition extends StatelessWidget`

The rise itself, separate from the route so tests and the visual audit can pump one frame of it.

### `build(BuildContext context)`
