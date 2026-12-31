# `home_feed_provider.dart`

<small>`providers/home_feed_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/home_feed_provider.dart)</small>

## class `HomeFeedProvider extends ChangeNotifier`

One flight per account/query generation, bounded seven-day warming, cursor-only continuation.

### `setActive(bool active)`

### `observeConversations(ConversationProvider source)`

### `start()`

### `_start()`

### `refresh()`

### `_read(replace: true).then((_)`

### `loadMore()`

### `warm()`

### `reconcileLoadedWindow()`

Revalidate the entire loaded window after a known source mutation. Keeping redacted
episode shells until this commit preserves the scrolled reader's row geometry.

### `continuePreparation()`

### `_schedulePreparation(int generation, String uid)`

### `Timer(Duration(seconds: _prepareCalls > 0 && _prepareCalls % 3 == 0 ? 30 : (1 << _prepareFailures)), ()`

### `dispose()`
