# `chat_session.dart`

<small>`backend/schema/chat_session.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/chat_session.dart)</small>

## class `ChatSessionSummary`

A server-owned chat thread. This is a list projection, not a second transcript store.

### `legacyTolerantRow(Map<String, dynamic> json)`

[json] with the contract's required fields filled the way this client always read them.
Throws [FormatException] for a row that has no id or no parseable timestamp.
