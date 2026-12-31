# `conversation_cache_decode.dart`

<small>`utils/conversation_cache_decode.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/conversation_cache_decode.dart)</small>

## Functions

### `decodeConversationCacheSnapshot(List<String> encoded)`

Pure worker input/output: no preferences, plugins, logging or account state.
Preserve the sync getter's per-entry tolerance without sending raw errors
or cache contents back as diagnostics.
