# `conversations_v3_provider.dart`

<small>`providers/conversations_v3_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/conversations_v3_provider.dart)</small>

## class `ConversationsV3Provider extends ChangeNotifier`

The server's per-user switch for recordings and conversations (v3), and the conversation in
progress.

[v3] true means the new Home: a flat list of conversations with the live one on top, and no episode
calls. False or a 404 means today's Home runs untouched. Until the first answer ([resolved] false)
the app makes neither episode nor feed calls, so a v3 account never makes one. The last answer is
kept per account, so after the first launch a cold start knows at once; a different account never
inherits it.

### `_readCached()`

### `_remember(bool on)`

### `_ensureOwner()`

### `refresh()`

One read of the switch and the live conversation; concurrent callers share it.

### `_read()`

### `_sameLive(ServerConversation? a, ServerConversation? b)`

### `tick()`

### `unawaited(refreshRows().catchError((Object _)`

### `anyMidPipeline(Iterable<ServerConversation> conversations) => conversations.any((c)`

Whether any of [conversations] is still transcribing or writing its summary.

### `unwatch()`

### `dispose()`
