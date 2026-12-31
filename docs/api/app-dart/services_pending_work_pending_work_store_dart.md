# `pending_work_store.dart`

<small>`services/pending_work/pending_work_store.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/pending_work/pending_work_store.dart)</small>

## class `PendingWorkStore extends ChangeNotifier`

The server's view of pending work and of work it gave up on, for the device catch-up card and the
bell. One shared instance; tests build their own with fakes.

A backend that predates the endpoints answers 404 (or `enabled: false`): the card then reads only
local state and the bell shows no attention items.

### `reset()`

Fence in-flight reads and forget the previous account on sign-out/switch.

### `_saveDismissedConversations()`

### `markFailedConversationsSeen(Iterable<String> ids)`

### `refresh()`

Re-reads both server views. A failed read keeps the last good rows: a flaky network must not
empty the bell or drop the card.

### `_setAttention(List<AttentionItem> items)`

### `retry(AttentionItem item)`

Retries one item. The server owns idempotency; the key only makes a replay recognizable.

### `retryAll()`

Retries every retryable item once. Reuses its key until the server answers, so a second tap
while the first is in flight, or after a lost response, cannot start a second paid run.

### `markSeen()`

The bell was opened and these items were shown: dark on every device.

### `dismiss(AttentionItem item)`

Removes one item at once and tells the server. A failed request puts the row back with the
same quiet error line as a failed retry; a 404 means it is already gone.

### `_replace(String id, AttentionItem Function(AttentionItem) change)`
