# `share_links.dart`

<small>`utils/share_links.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/share_links.dart)</small>

## Functions

### `shareBaseUrl([String? raw])`

Return the configured share origin (no trailing slash).

[raw] is for tests; production callers omit it so the dart-define / default apply.

### `mobileShareSource() => switch (defaultTargetPlatform)`

### `newShareId()`

Random per-share attempt; never derived from the sender or content.

### `shareTargetApp(String raw)`

Share Plus reports a platform activity/package when available. Keep the event bounded.
