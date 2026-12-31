# `screen_frames.dart`

<small>`backend/http/api/screen_frames.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/screen_frames.dart)</small>

## class `ConversationScreenshot`

One approved meeting screenshot, as the conversation note shows it.

Both URLs are signed and die at [urlExpiresAt] (60 minutes after the fetch that minted them).
A holder that outlives that must re-fetch the set rather than retry a URL.

## class `ConversationScreenshots`

A conversation's persisted screenshot set, flattened for a strip: the banner first, then the
strip in the server's rank order. Mobile has no header banner, so the banner frame is simply
the first tile — the same picture the Mac shows in its note header.

## Functions

### `_decodeSet(String body)`
