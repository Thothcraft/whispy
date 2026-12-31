# `clear_user_state.dart`

<small>`utils/auth/clear_user_state.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/auth/clear_user_state.dart)</small>

## Functions

### `clearAllUserState(BuildContext context)`

Wipes in-memory user-scoped state from every provider so a subsequent
login (different account) doesn't briefly render the previous user's
conversations, memories, messages, action items, etc.
