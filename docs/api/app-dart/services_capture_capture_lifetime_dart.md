# `capture_lifetime.dart`

<small>`services/capture/capture_lifetime.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_lifetime.dart)</small>

## class `CaptureOwned`

[release] untracks the callback and starts cancel once; [CaptureLifetime.close]
still joins that cancellation until it actually finishes.

## class `CaptureLifetime implements CaptureScheduling`

Every timer/subscription/listener created by the capture owner is registered
here immediately, including resources acquired after asynchronous work.

### `_watchCancel(FutureOr<void> work)`

### `_track(FutureOr<void> Function() release)`

### `_wrap(Timer inner, FutureOr<void> Function() release)`

### `once(Duration delay, void Function() callback)`

### `periodic(Duration interval, void Function(Timer) callback)`

### `drop()`

### `own(FutureOr<void> Function() cancel)`

### `listenTo(Listenable source, VoidCallback listener)`

### `guarded()`

### `takeSubscription(StreamSubscription? previous, StreamSubscription? next)`

Replace [previous] with [next]. A closed lifetime cancels [next] immediately.

### `close()`

### `_drain()`

## class `_LifetimeTimer implements Timer`

### `cancel()`

## class `_LifetimeSubscription <T> implements StreamSubscription<T>`

### `onData(void Function(T)? handleData)`

### `onError(Function? handleError)`

### `onDone(void Function()? handleDone) => _inner.onDone(()`

## Functions

### `_forwardError(Function? onError, Object error, StackTrace stack)`
