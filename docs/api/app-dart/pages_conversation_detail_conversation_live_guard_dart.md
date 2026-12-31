# `conversation_live_guard.dart`

<small>`pages/conversation_detail/conversation_live_guard.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/conversation_live_guard.dart)</small>

## Functions

### `refuseWhileLive(BuildContext context, ServerConversation conversation, String action)`

When [action] would change a live conversation, says why it waits and returns true; the caller
does nothing. A control never does nothing in silence (ux-contract §17).
