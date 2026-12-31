# `conversation_v3.dart`

<small>`backend/schema/conversation_v3.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/conversation_v3.dart)</small>

## enum `ConversationTileState`

Where a conversation is in the pipeline; drives the Home tile.

### `parse(Object? value) => switch (value)`

## class `RecordingPiece`

One piece of a conversation's audio: a span of one recording's audio file.

### `fromJson(Object? json)`

Null for a malformed piece (or one that ends before it starts): one bad piece never fails the row.

## class `ConversationV3Fields`

### `fromJson(Map<String, dynamic> json)`

Null when the JSON carries none of the v3 fields.
