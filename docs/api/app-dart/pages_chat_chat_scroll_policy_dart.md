# `chat_scroll_policy.dart`

<small>`pages/chat/chat_scroll_policy.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/chat_scroll_policy.dart)</small>

## enum `ChatScrollMode`

## class `ChatScrollPolicy`

Scroll-follow policy for the chat transcript.

Rebuilds and list padding must stay stable during a drag. Changing
[ListView] padding or calling setState on every pointer-move corrupts
sliver child extents and scrunches markdown/citation text.

### `atLiveEdge(ScrollMetrics metrics)`
